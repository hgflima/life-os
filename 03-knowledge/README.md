# 03-knowledge — Second brain (PARA)

Base de conhecimento pessoal organizada pelo método PARA (Areas / Resources). Conteúdo é per-user e gitignored — só os READMEs e a estrutura ficam versionados.

## Estrutura

- `areas/` — domínios de responsabilidade contínua (ex: `health/adhd/`, `programming/typescript/`).
- `resources/` — referências por tópico não-acionável (ex: `recipes/`, `book-summaries/`).
- `mocs/` — Maps of Content (hubs temáticos bidirecionais). Convenção em `.claude/rules/mocs.md`.
- `people/` — fichas de pessoas (autores, entrevistados, mencionados). Convenção em `.claude/rules/people.md`.

## Routing

Lógica de roteamento de itens do inbox pra cá: `.claude/rules/knowledge-routing.md`.

## Status lifecycle

Convenções (`raw` / `distilled` para notas; `stub` / `enriched` para pessoas) em `.claude/rules/status-knowledge.md`.

## Progressive summarization (BASB)

Skill `/life-os:distill` aplica destilação progressiva (L0 → L4) sobre notas `raw`.
