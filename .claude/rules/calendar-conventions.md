# Convenções de Calendário — Life-OS

Eventos de calendário vivem como arquivos markdown locais, renderizados pelo plugin **Full Calendar** do Obsidian. O Life-OS OSS não integra calendários remotos (Google Calendar, Outlook etc.) — tudo é local e versionável.

## Agenda Local (Full Calendar)

Arquivos markdown com frontmatter em `04-personal/calendar/`, renderizados pelo plugin Full Calendar do Obsidian.

A subpasta é definida pela **natureza** do evento. Os nomes abaixo são um ponto de partida sugerido — você pode renomear/adicionar subpastas no setup (ex: usar o nome da sua empresa em vez de `work/`):

| Subfolder | Uso |
|---|---|
| `personal/` | Consultas médicas, saúde, compromissos pessoais |
| `work/` | Reuniões e eventos de trabalho |
| `family/` | Compromissos de família |

Formato de arquivo: `YYYY-MM-DD Event Title.md` (espaços, não hífens — requerido pelo Full Calendar).

## Defaults de roteamento

Quando o usuário pedir para adicionar evento, aplicar sem perguntar:

| Pedido | Subfolder | Confirmar? |
|---|---|---|
| "agenda pessoal" / consulta / saúde | `personal/` | não |
| "evento de família" | `family/` | não |
| "reunião de trabalho" / compromisso da empresa | `work/` | não |

Se você criou subpastas adicionais com nomes próprios (ex: o nome de uma empresa), mapeie o pedido para a subpasta correspondente seguindo a mesma lógica de "natureza do evento".

## Quando perguntar (ambiguidade real)

Usar `AskUserQuestion` nos casos:
- Pedido não mapeia claramente para uma subpasta existente.
- Natureza pessoal + contexto de trabalho ao mesmo tempo (ex: consulta durante o expediente — pode ir em `personal/` mesmo sendo durante o trabalho).
- Qualificador não bate com os defaults acima.

## Princípio

A subpasta reflete a **natureza** do evento, não o horário em que ele acontece. Uma consulta médica durante o expediente continua sendo um evento `personal/`. Mantenha a taxonomia de subpastas estável para que o Full Calendar e o git permaneçam previsíveis.
