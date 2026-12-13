from main import app
import asyncio
import time
import httpx

async def test(client, endpoint, count):
    start = time.perf_counter()
    responses = await asyncio.gather(*(client.get('/' + endpoint) for _ in range(count)))
    for response in responses:
        response.raise_for_status()
    print(f'{endpoint:10} | {count:3} requests | {time.perf_counter()-start:.2f} s')

async def main():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url='http://testserver', timeout=120, limits=httpx.Limits(max_connections=100)) as client:
        for endpoint in ['sync', 'async', 'blocking']:
            await test(client, endpoint, 6)
        for endpoint in ['sync', 'async']:
            await test(client, endpoint, 80)

if __name__ == '__main__':
    asyncio.run(main())
