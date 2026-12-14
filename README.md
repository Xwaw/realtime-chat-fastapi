# RealTime Chat – FastAPI

Projekt demonstracyjny przedstawiający wykorzystanie
programowania asynchronicznego oraz komunikacji
w czasie rzeczywistym w aplikacjach internetowych.

## Działająca aplikacja

https://Xwaw.pythonanywhere.com

## Wykorzystane technologie

- Python
- FastAPI
- Uvicorn
- Asyncio
- HTTPX
- WebSocket
- Server-Sent Events (SSE)
- HTML, CSS, JavaScript
- PythonAnywhere

## Funkcjonalności

- Czat w czasie rzeczywistym z wykorzystaniem WebSocket.
- Wyświetlanie czasu serwera i liczby aktywnych połączeń przez SSE.
- Porównanie operacji synchronicznych i asynchronicznych.
- Benchmark wydajności z wykresem wyników.
- Wykonywanie zadań w tle przez BackgroundTasks.
- Zapisywanie i odczytywanie historii zadań.
- Automatyczna dokumentacja API (Swagger).

## Endpointy

| Endpoint | Metoda | Opis |
|---|---|---|
| / | GET | Interfejs aplikacji |
| /sync | GET | Operacja synchroniczna |
| /async | GET | Operacja asynchroniczna |
| /blocking | GET | Blokowanie pętli zdarzeń |
| /benchmark | GET | Porównanie wydajności |
| /log | POST | Uruchomienie zadania w tle |
| /history | GET | Odczyt historii zadań |
| /events | GET | Server-Sent Events |
| /ws | WebSocket | Komunikacja w czasie rzeczywistym |
| /docs | GET | Dokumentacja Swagger |

## Wyniki benchmarku

| Liczba żądań | Sync | Async | Blocking |
|---|---|---|---|
| 6 | 1.01 s | 1.01 s | 6.02 s |
| 80 | 2.05 s | 1.03 s | Nie testowano |

Benchmark wykorzystuje HTTPX ASGITransport, dzięki czemu
mierzy obsługę żądań wewnątrz aplikacji bez opóźnień sieciowych.

Wyniki pokazują, że operacje asynchroniczne pozwalają
obsługiwać wiele oczekujących zadań bez blokowania
pętli zdarzeń.

## Uruchomienie lokalne

    python -m venv .venv

Linux:

    source .venv/bin/activate

Windows:

    .venv\Scripts\activate

Instalacja zależności:

    pip install -r requirements.txt

Uruchomienie serwera:

    uvicorn main:app --reload

Aplikacja będzie dostępna pod adresem:

http://127.0.0.1:8000

## Dokumentacja API

https://Xwaw.pythonanywhere.com/docs

## Ograniczenia

Projekt ma charakter edukacyjny.
Nie posiada systemu autoryzacji użytkowników.
Aktywne połączenia WebSocket są przechowywane w pamięci procesu.
Strumień SSE jest okresowo zamykany i ponownie nawiązywany
przez przeglądarkę.

## Autor

Patryk Szuba

Projekt akademicki.

## Środowisko wykonawcze

Python 3.13.1

## Wykorzystanie sztucznej inteligencji

Podczas realizacji projektu wykorzystano ChatGPT
do wspomagania implementacji, debugowania,
przygotowania dokumentacji i prezentacji.
Aplikację uruchomiono i przetestowano na PythonAnywhere.
