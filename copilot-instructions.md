# GitHub Copilot Instructions — Mailer

## 1. Python i zależności

- Używaj Python 3.9+ oraz utrzymuj zgodność z wersjami zapisanymi w `requirements.txt`.
- Aktualizuj `requirements.txt` przy każdej zmianie zależności; nie dodawaj biblioteki, jeśli standardowa biblioteka wystarcza.
- Formatuj kod zgodnie z PEP 8, stosuj type hints dla publicznych funkcji i Google-style docstrings dla publicznego API.
- Preferuj małe funkcje (do około 50 linii), moduły o jednej odpowiedzialności i jawne wstrzykiwanie zależności.

## 2. Struktura i nazewnictwo

- `mailer/`: logika biznesowa; nie łącz jej bezpośrednio z warstwą HTTP ani realnym SMTP.
- `templates/`: semantyczny, dostępny HTML Jinja; automatycznie escapuj dane użytkownika.
- `static/`: CSS i JavaScript bez sekretów oraz zależności od logiki serwerowej.
- `tests/`: testy `pytest`, nazwy `test_<zachowanie>`, układ Arrange–Act–Assert.
- Moduły, funkcje i zmienne nazywaj `snake_case`, klasy `PascalCase`, stałe `UPPER_SNAKE_CASE`.

## 3. Architektura

- Oddziel walidację, zarządzanie subskrybentami, wysyłanie wiadomości i interfejs Flask.
- Twórz aplikację Flask przez factory `create_app`; usługi zewnętrzne przekazuj jako zależności.
- Nie wysyłaj prawdziwych emaili w testach. SMTP, czas, system plików i pozostałe I/O mockuj na granicy systemu.
- Zachowuj kompatybilność publicznego API; zmianę łamiącą wyraźnie opisz i przetestuj.

## 4. Testowanie

Korzystaj ze skillu **Mailer Complete Testing** (`mailer-complete-testing`) dla szczegółowych wzorców.

- Każda funkcja produkcyjna: co najmniej dwa istotne scenariusze, w tym edge case lub obsługa błędu.
- Pokrycie minimalne: 80% łącznie; cele szczegółowe: 100% funkcji, 80% gałęzi, 85% linii.
- Testy mają być szybkie, deterministyczne i izolowane; używaj `pytest`, `pytest-cov` i `unittest.mock`.
- Dla formularzy Flask testuj poprawne dane, niepoprawne dane, redirect i treść odpowiedzi.
- Przed zakończeniem uruchom `pytest --cov=mailer --cov-branch`.

Polecenie aktywujące: `Use mailer-complete-testing skill`.

## 5. Bezpieczeństwo

- Nie commituj haseł, kluczy API, danych SMTP ani `SECRET_KEY`; pobieraj je ze zmiennych środowiskowych.
- Waliduj i normalizuj adresy email na granicy aplikacji; nie traktuj regexu jako dowodu istnienia skrzynki.
- Nie loguj pełnej treści wiadomości ani danych uwierzytelniających. Minimalizuj dane osobowe w logach.
- Pozostaw escapowanie Jinja włączone; nie używaj `|safe` dla treści pochodzącej od użytkownika.
- Obsługuj błędy SMTP bez ujawniania szczegółów infrastruktury w odpowiedzi HTTP.

## 6. Obsługa błędów

- Dla błędów domenowych używaj precyzyjnych wyjątków lub jawnych obiektów wyniku.
- Łap wyjątki na granicy, na której można je sensownie obsłużyć; nie używaj pustego `except` ani `except Exception` bez ponownego zgłoszenia.
- Komunikaty dla użytkownika mają być pomocne, ale nie mogą ujawniać sekretów ani stack trace.
- Dodaj test dla każdej obsługiwanej ścieżki błędu.

## 7. Git i przegląd zmian

- Stosuj Conventional Commits, np. `feat: add template renderer`, `fix: reject invalid recipient`.
- Używaj nazw gałęzi `feature/*`, `bugfix/*`, `docs/*` albo `test/*`.
- PR powinien zawierać opis celu, zakres zmian, sposób weryfikacji oraz informację o wpływie na bezpieczeństwo.
- Nie łącz zmian z czerwonymi testami ani bez aktualizacji dokumentacji publicznego API.
