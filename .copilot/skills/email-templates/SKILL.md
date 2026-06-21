---
name: email-templates
description: Projektuj, renderuj i testuj szablony email w wersji HTML oraz plain text dla Mailera. Użyj przy template inheritance, podstawianiu zmiennych, wiadomościach Welcome, Confirmation i Newsletter, ochronie przed injection oraz testach renderowania.
---

# Email Templates

## Cel

Twórz wiadomości, które są czytelne zarówno w nowoczesnym kliencie pocztowym, jak i w prostym kliencie tekstowym. Każdy typ wiadomości ma mieć wspólny, stabilny kontrakt danych, osobny temat oraz równoważne warianty HTML i plain text. Traktuj szablon jako warstwę prezentacji: nie pobieraj w nim danych, nie wykonuj logiki biznesowej i nie wysyłaj wiadomości podczas renderowania.

## Workflow

1. Zdefiniuj typ wiadomości oraz jawny zestaw wymaganych zmiennych. Używaj opisowych nazw, np. `recipient_name`, `confirmation_url`, `articles` i `unsubscribe_url`.
2. Przygotuj bazowy szablon HTML z układem, typografią, stopką i blokami Jinja. Szablony konkretnych wiadomości mają dziedziczyć bazę i nadpisywać tylko potrzebne bloki.
3. Dodaj niezależny wariant plain text. Nie generuj go przez mechaniczne usuwanie tagów HTML, ponieważ linki, nagłówki i kolejność treści zwykle wymagają innej redakcji.
4. Renderuj z włączonym autoescapingiem. Dane użytkownika pozostaw escapowane; `|safe` dopuszczaj wyłącznie dla zaufanej, wcześniej oczyszczonej treści systemowej.
5. Zwróć obiekt zawierający co najmniej `subject`, `text_body` i `html_body`. Wysyłkę pozostaw komponentowi `EmailSender`.
6. Przetestuj kontrakt danych, treść obu wariantów, escapowanie, brak nierozwiniętych placeholderów i zachowanie dla opcjonalnych wartości.

## Dziedziczenie i podstawianie zmiennych

W HTML używaj `base_email.html` z blokami `title`, `preheader` i `content`. Style krytyczne powinny być proste i zgodne z klientami pocztowymi; preferuj układ jednokolumnowy, czytelne linki i sensowny tekst alternatywny obrazów. Każdy link akcji musi mieć także pełny odpowiednik w plain text. Nie umieszczaj sekretów w kontekście renderowania i nie buduj adresów URL przez konkatenację niezweryfikowanych danych.

Przygotuj renderer z `StrictUndefined`, aby brak wymaganej zmiennej kończył się kontrolowanym błędem zamiast wysłaniem uszkodzonej wiadomości:

```python
from dataclasses import dataclass
from jinja2 import Environment, StrictUndefined, select_autoescape


@dataclass(frozen=True)
class RenderedEmail:
    subject: str
    text_body: str
    html_body: str


environment = Environment(
    autoescape=select_autoescape(["html", "xml"]),
    undefined=StrictUndefined,
)
```

## Wymagane przykłady

### Welcome

Użyj `recipient_name` i `getting_started_url`. Powitaj odbiorcę, krótko wyjaśnij wartość listy i pokaż jedno główne wezwanie do działania. Sprawdź, że nazwa zawierająca `<script>` jest widoczna jako tekst, nie jako HTML.

### Confirmation

Użyj `confirmation_url` i opcjonalnego czasu ważności. Przycisk HTML oraz jawny URL w plain text muszą prowadzić do tego samego adresu. Token przekazuj wyłącznie jako część wygenerowanego wcześniej URL; nie loguj go i nie zapisuj w szablonie.

### Newsletter

Użyj listy `articles`, daty wydania i `unsubscribe_url`. Obsłuż pustą listę świadomym komunikatem lub przerwij renderowanie zgodnie z wymaganiami produktu. Stopka z możliwością rezygnacji musi wystąpić w obu wariantach.

## Testowanie

- Testuj każdy przykład przez parametryzowane dane i asercje na wyniku, nie przez snapshot całego HTML bez potrzeby.
- Sprawdź obecność tematu, kluczowej treści, adresów URL i stopki rezygnacji.
- Zweryfikuj, że nie pozostały sekwencje `{{`, `{%` ani niezdefiniowane zmienne.
- Przetestuj znaki Unicode, puste wartości opcjonalne i złośliwe dane HTML.
- Nie wysyłaj prawdziwych wiadomości; test renderera ma być czysty, a test integracji z `EmailSender` ma używać mocka SMTP.
- Zachowaj semantyczną równoważność HTML i plain text, ale nie wymagaj identycznego formatowania.
