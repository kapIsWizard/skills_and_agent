# Workflow: Documentation Generation Agent

## Trigger

```text
Użytkownik: "Generate API documentation for mailer.subscribers module"
```

## Execution Flow

### Phase 1: Analysis (10–15 s)

1. Przeczytaj wskazany moduł, np. `mailer/subscribers.py`.
2. Przeanalizuj strukturę klas, funkcji i eksportów.
3. Wyciągnij docstrings oraz type hints.
4. Oddziel API publiczne od szczegółów implementacyjnych.

### Phase 2: Context Gathering (5–10 s)

1. Przeczytaj odpowiadające testy, np. `tests/test_subscribers.py`.
2. Zbierz rzeczywiste wzorce użycia i zachowania brzegowe.
3. Sprawdź zależności oraz instrukcje repozytorium.
4. Użyj historii Git wyłącznie jako kontekstu; kod pozostaje źródłem prawdy.

### Phase 3: Generation (10–20 s)

1. Utwórz strukturę dokumentacji.
2. Przekształć docstrings w czytelny Markdown bez kopiowania zbędnych szczegółów.
3. Zachowaj sygnatury i type hints dokładnie zgodne z kodem.
4. Dodaj tabelę publicznego API, opis zwracanych wartości i kontrolowanych błędów.

### Phase 4: Examples (15–30 s)

1. Utwórz przykład Basic Usage.
2. Dodaj Advanced Usage wykorzystujący wstrzykiwanie zależności.
3. Dołącz przykład Error Handling.
4. Przygotuj kompletny przykład możliwy do uruchomienia.
5. Oprzyj przykłady na zachowaniach potwierdzonych testami.

### Phase 5: Validation (5–10 s)

1. Zweryfikuj składnię Markdown i odnośniki.
2. Porównaj wszystkie sygnatury z kodem źródłowym.
3. Uruchom lub statycznie sprawdź przykłady kodu.
4. Potwierdź udokumentowanie każdej publicznej funkcji i klasy.
5. Zakończ krótkim podsumowaniem wygenerowanych plików.

## Output

```text
docs/api/subscribers.md
docs/examples/subscribers_usage.md
docs/CHANGELOG.md (updated only when requested)
```

## Success Criteria

- Wszystkie publiczne funkcje i klasy są udokumentowane.
- Wszystkie parametry, typy zwracane i kontrolowane błędy są opisane.
- Sygnatury zawierają type hints zgodne z kodem.
- Dokumentacja zawiera co najmniej pięć użytecznych przykładów.
- Markdown jest poprawny, a przykłady nie używają realnego SMTP.
- Agent nie wymyśla API ani zachowań niepotwierdzonych przez kod i testy.
