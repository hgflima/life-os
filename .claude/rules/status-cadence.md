# Status — `02-cadence/`

Last updated: 2026-04-19

Convenção para o campo `status` em notas de cadência (daily, weekly). Simplifica removendo `draft` redundante.

## Valores válidos por tipo

### Daily notes (`02-cadence/daily/notes/`)

| Valor | Significado |
|---|---|
| `in-progress` | Nota do dia ativa, seções ainda pendentes. |
| `completed` | Manhã e noite preenchidas. |

### Weekly reviews (`02-cadence/weekly/reviews/`)

| Valor | Significado |
|---|---|
| `in-progress` | Review em andamento, seções pendentes. |
| `completed` | Todas as seções preenchidas. |

### Daily briefs (`02-cadence/daily/briefs/`)

Gerados pela skill `daily-brief`, sempre com `status: completed`. Sem estado intermediário — skill gera tudo de uma vez.

### Weekly check-ins (`02-cadence/weekly/checkins/`)

Gerados pela skill `weekly-checkin`, sempre com `status: completed`.

## Removido do lifecycle

- ~~`draft`~~ (de weekly reviews antigos) — template copiado já conta como `in-progress`. Estado `draft` era redundante.

## Transições

- **`in-progress` → `completed`** ao fechar a nota (evening reflection / fim do weekly review).
- Sem reversão automática.

## Referências

- Comando start-day: `/life-os:start-day`
- Status knowledge: `.claude/rules/status-knowledge.md`
- Status inbox: `.claude/rules/status-inbox.md`
