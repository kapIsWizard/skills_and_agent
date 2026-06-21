# GitHub Copilot Configuration for Mailer

## Instrukcje

- [`copilot-instructions.md`](../copilot-instructions.md) — globalne standardy projektu, testowania i bezpieczeństwa.

## Skills

1. **email-validation** — walidacja i testowanie adresów email.
2. **mailer-complete-testing** — kompletne testowanie komponentów Mailera.
3. **email-templates** — tworzenie oraz testowanie wiadomości HTML/plain text.

Przykład użycia:

```text
@copilot use email-validation skill
Use mailer-complete-testing skill and test SubscriberManager.
```

Każdy katalog skillu zawiera `SKILL.md`, konfigurację `.promptyaml` oraz metadane interfejsu wygenerowane przez narzędzie inicjalizujące.

## Agenci

1. **docs-generator-agent** — analizuje kod i testy, a następnie generuje dokumentację Markdown.

Przykład użycia:

```text
Generate API documentation for mailer.subscribers module
```

Konfiguracja znajduje się w `.agents/docs-generator-agent.yaml`, a opis etapów w `.agents/docs-generator-workflow.md`.

## Workflow

1. Developer sprawdza `copilot-instructions.md` i pisze kod zgodnie ze standardami repozytorium.
2. Copilot stosuje skill pasujący do edytowanego obszaru.
3. Developer generuje i uruchamia izolowane testy.
4. Agent dokumentacyjny analizuje kod oraz rzeczywiste przykłady z testów.
5. PR przechodzi testy, kontrolę pokrycia i przegląd bezpieczeństwa.

## Best Practices

- Najpierw odczytaj instrukcje globalne, a potem najbardziej wyspecjalizowany skill.
- Traktuj przykłady jako wzorce do dopasowania, nie jako kod do bezrefleksyjnego kopiowania.
- Używaj agentów do zadań wieloetapowych, z jasno wskazanym modułem i oczekiwanym wynikiem.
- Nie pozwalaj testom ani generatorowi dokumentacji korzystać z produkcyjnego SMTP lub sekretów.
- Po zmianie konfiguracji zweryfikuj YAML, Markdown i cały zestaw testów.
