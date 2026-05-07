# People — Fichas de pessoas

Hubs bidirecionais de pessoas (autores, entrevistados, mencionados). Auto-managed por `/life-os:capture` e `/life-os:people-backfill`.

## Convenção

- Filename: `firstname-lastname.md` (ASCII lowercase, hífens, sem títulos).
- Status: `stub` (sem enriquecimento) ou `enriched` (≥2 fatos sólidos).
- Estrutura híbrida papel + mídia: `## Autor de > ### {tipo}`, `## Entrevistado em`, `## Mencionado em`, `## Perfil de`.

## Como criar

Não criar manualmente — `/life-os:capture` cria automaticamente quando `source_author` é detectado. Template em `06-system/templates/person-template.md`. Regras completas em `.claude/rules/people.md`.
