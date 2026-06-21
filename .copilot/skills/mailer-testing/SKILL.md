---
name: mailer-testing
description: Twórz kompletne, izolowane testy pytest wszystkich komponentów Mailera. Użyj dla walidacji emaili, zarządzania subskrybentami, wysyłki SMTP, tras Flask, regresji, mockowania usług zewnętrznych i kontroli pokrycia.
---

# Mailer Complete Testing

## Workflow

1. Zidentyfikuj publiczne zachowania i granice I/O zmienianego komponentu.
2. Zapisz test happy path, wartości granicznych i kontrolowanego błędu.
3. Wstrzyknij zależności; mockuj SMTP i inne zewnętrzne usługi wyłącznie na granicy.
4. Dla wielu równoważnych danych zastosuj `pytest.mark.parametrize`.
5. Uruchom testy komponentu, a następnie cały zestaw z pokryciem gałęzi.

## Macierz komponentów

### Email Validation

- Poprawny format, subdomeny i `+tag`.
- Puste wartości, zły typ, brak domeny i limity długości.
- Normalizacja białych znaków bez sieciowego I/O.

### Email Sending

- Jeden i wielu odbiorców, treść plain text oraz załączniki, jeśli są wspierane.
- Błędny odbiorca i pusty temat bez wywołania SMTP.
- `SMTPException` i `OSError` zamienione na kontrolowany wynik.

### Subscribers Management

- Dodanie, usunięcie i listowanie subskrybentów.
- Normalizacja oraz zapobieganie duplikatom.
- Niepoprawny email nie zmienia stanu.

### Web Interface

- Statusy tras, redirect i renderowanie HTML.
- Poprawne i niepoprawne formularze oraz komunikaty użytkownika.
- Escapowanie danych wejściowych i brak realnej wysyłki.

## Szablon

```python
import pytest
from unittest.mock import Mock


class TestMailerComponent:
    @pytest.fixture
    def dependency(self) -> Mock:
        return Mock()

    def test_happy_path(self, dependency: Mock) -> None:
        ...

    def test_edge_case(self, dependency: Mock) -> None:
        ...

    def test_error_handling(self, dependency: Mock) -> None:
        ...
```

## Kryteria

- Cel: 100% funkcji, co najmniej 80% gałęzi i 85% linii.
- Każda funkcja produkcyjna ma minimum dwa istotne scenariusze.
- Testy są deterministyczne, niezależne od kolejności i nie korzystają z realnych usług.
- Uruchom: `pytest --cov=mailer --cov-branch --cov-report=term-missing`.
