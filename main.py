import httpx
import asyncio
import time
from pathlib import Path
from fastapi import FastAPI, BackgroundTasks, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel

app = FastAPI(title='RealTime Chat – FastAPI demo')
ROOT = Path(__file__).parent
clients = set()

@app.get('/')
async def home():
    return FileResponse(ROOT / 'index.html')

@app.get('/sync')
def sync():
    time.sleep(1)
    return {'mode': 'sync'}

@app.get('/async')
async def async_io():
    await asyncio.sleep(1)
    return {'mode': 'async'}

@app.get('/blocking')
async def blocking():
    time.sleep(1)  # intentionally wrong: blocks the event loop
    return {'mode': 'blocking'}

class Message(BaseModel):
    text: str

def save_log(text: str):
    time.sleep(3)
    with (ROOT / 'history.txt').open('a', encoding='utf-8') as file:
        file.write(text.replace('\n', ' ') + '\n')

@app.post('/log', status_code=202)
async def log(message: Message, tasks: BackgroundTasks):
    tasks.add_task(save_log, message.text)
    return {'status': 'accepted'}

@app.get('/history')
async def history():
    path = ROOT / 'history.txt'
    return {'history': await asyncio.to_thread(path.read_text, encoding='utf-8') if path.exists() else ''}

@app.websocket('/ws')
async def chat(ws: WebSocket):
    await ws.accept()
    clients.add(ws)
    try:
        while True:
            message = await ws.receive_text()
            for client in list(clients):
                try:
                    await client.send_text(message)
                except (RuntimeError, WebSocketDisconnect):
                    clients.discard(client)
    except WebSocketDisconnect:
        pass
    finally:
        clients.discard(ws)


@app.get('/events')
async def events():
    async def stream():
        for _ in range(5):
            yield f'data: Czas serwera: {time.strftime("%H:%M:%S")} | Online: {len(clients)}\n\n'
            await asyncio.sleep(1)

    return StreamingResponse(
        stream(),
        media_type='text/event-stream',
        headers={
            'Cache-Control': 'no-cache, no-transform',
            'X-Accel-Buffering': 'no'
        }
    )

benchmark_lock = asyncio.Lock()

@app.get('/benchmark')
async def benchmark(count: int = 6):
    if count not in [6, 20, 40, 80]:
        return {'error': 'Nieprawidlowa liczba zadan'}

    if benchmark_lock.locked():
        return {'error': 'Test jest juz uruchomiony'}

    async with benchmark_lock:
        results = {}

        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app),
            base_url='http://testserver'
        ) as client:

            for mode in ['sync', 'async', 'blocking']:
                if mode == 'blocking' and count > 6:
                    continue

                start = time.perf_counter()

                responses = await asyncio.gather(
                    *(client.get('/' + mode)
                      for _ in range(count))
                )

                for response in responses:
                    response.raise_for_status()

                results[mode] = round(
                    time.perf_counter() - start, 2
                )

        return {'count': count, 'results': results}
