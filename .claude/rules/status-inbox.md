# Status — `01-inbox/`

Last updated: 2026-04-19

Convenção para o campo `status` em itens do inbox. Simplifica o lifecycle removendo estado intermediário inútil.

## Valores válidos

Itens em `01-inbox/**` têm **exatamente dois** valores de `status`:

| Valor | Significado |
|---|---|
| `captured` | Acabou de chegar, ainda não processado. **Default** ao capturar. |
| `processed` | Já foi roteado pra destino (knowledge / arquivado / deletado). |

## Proibido em `01-inbox/`

- ~~`processing`~~ — estado intermediário inútil. Ou o item foi roteado (`processed`) ou ainda não (`captured`). Sem zona cinzenta.

## Expiração

Item com `status: processed` deve estar deletado ou arquivado em até **7 dias**. Não fica acumulando.

(Policy de limpeza automática fora do escopo deste doc — futuro weekly check-in pode flagar.)

## Referências

- Roteamento do inbox: `06-system/quick-reference/INBOX-ROUTING.md`
- Comando: `/life-os:inbox-organize`
- Status knowledge: `.claude/rules/status-knowledge.md`
