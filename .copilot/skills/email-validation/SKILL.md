---
name: email-validation
description: Waliduj adresy email w projekcie Mailer i twórz testy walidatora. Użyj przy zmianach w walidacji subskrybentów, normalizacji adresów, ograniczeniach długości oraz testach przypadków poprawnych i błędnych.
---

# Email Validation

## Procedura

1. Zlokalizuj granicę przyjmującą email i istniejący walidator.
2. Normalizuj adres przez usunięcie białych znaków na brzegach; decyzję o zmianie wielkości liter pozostaw warstwie przechowującej.
3. Odrzuć wartości inne niż `str`, pusty tekst, adresy powyżej 254 znaków i część lokalną powyżej 64 znaków.
4. Zastosuj uproszczony, jawnie opisany wzorzec RFC 5322. Nie próbuj potwierdzać istnienia skrzynki przez regex.
5. Dodaj parametryzowane testy poprawnych adresów, błędów składni i wartości granicznych.

## Wzorzec implementacji

```python
import re


class EmailValidator:
    PATTERN = re.compile(
        r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    )

    @classmethod
    def validate(cls, email: object) -> bool:
        """Sprawdź obsługiwany format adresu email."""
        if not isinstance(email, str):
            return False
        candidate = email.strip()
        if not candidate or len(candidate) > 254:
            return False
        return cls.PATTERN.fullmatch(candidate) is not None
```

## Wzorzec testów

```python
import pytest


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("user@example.com", True),
        ("user+tag@domain.co.uk", True),
        ("invalid@", False),
        ("@domain.com", False),
        ("user", False),
        ("", False),
        (None, False),
    ],
)
def test_email_validation(email: object, expected: bool) -> None:
    assert EmailValidator.validate(email) is expected
```

## Reguły

- Traktuj walidację składni, potwierdzenie własności skrzynki i dostarczalność jako trzy osobne problemy.
- Nie wykonuj sieciowego I/O ani wysyłki podczas walidacji.
- Testuj co najmniej: subdomeny, `+tag`, białe znaki, brak części lokalnej, brak domeny, podwójne kropki i limity długości.
- Nie akceptuj wzorca tylko dlatego, że przechodzi happy path; sprawdź wartości graniczne.
