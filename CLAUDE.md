# CLAUDE.md

Life-OS is an ADHD-optimized personal knowledge management system built on plain markdown, Obsidian, and Claude Code. Implements BASB, PARA, and GTD with AI-powered workflows and micro-habit design.

**Stack:** Markdown files, Obsidian (Daily Notes, Templater, Dataview, Full Calendar), Claude Code (agents/skills/commands), Git, iCloud Drive sync.

**Design Principles:**
- Zero-friction capture (seconds to capture a thought)
- Micro-habits (5-10 min time boxes)
- External triggers (calendar replaces willpower)
- No guilt (system tolerates skipped days -- weekly review catches gaps)

## User Context

User's information: `00-index/PROFILE.md`

## Folder Structure

Single source of truth da árvore completa, leafs de `03-knowledge/` e convenções por pasta: `06-system/quick-reference/DIRECTORY-STRUCTURE.md`.

Resumo de alto nível:
- `00-index/` — user config (PROFILE, INTERESTS, WATCHLIST, HABITS)
- `01-inbox/` — capture zone
- `02-cadence/` — daily/weekly rhythms
- `03-knowledge/` — PARA second brain (`areas/`, `resources/`, `people/`, `mocs/`)
- `04-personal/` — personal domain (calendar, diary, family, finance, growth, health)
- `05-professional/` — work content (**NOT part of PARA**)
- `06-system/` — templates, guides, quick-reference
- `07-bin/` — scripts (reservado)

## Critical Distinctions

**05-professional/ vs 03-knowledge/:**
- `05-professional/` = Work content (projects, deliverables), organized by company/project
- `03-knowledge/` = Personal knowledge base (PARA), organized for learning and retrieval
- Rule: work tasks → 05-professional/, personal learning → 03-knowledge/

**Inbox workflow (01-inbox/):**
- All captures start with `status: captured`
- Morning processing: 5 min time-box, 3-5 items max (NOT inbox zero)
- Routing guide and decision flowchart: `06-system/quick-reference/INBOX-ROUTING.md`

**Progressive Summarization (BASB):**
- L0: Raw capture → L1: Bold key 10-20% → L2: Highlight 10-20% of bold → L3: Executive summary → L4: Creative remix

## Claude Code Integration

Commands, skills, and agents reference: `06-system/quick-reference/CLAUDE-CODE-INTEGRATION.md`

## Obsidian Configuration

Plugins, Full Calendar format, and frontmatter standards: `06-system/quick-reference/OBSIDIAN-CONFIGURATION.md`

## File Naming Conventions

- **Daily notes/briefs:** `YYYY-MM-DD.md`
- **Calendar events:** `YYYY-MM-DD Event Title.md` (SPACES not hyphens -- critical for Full Calendar!)
- **Inbox items:** `[type]-[slug]-[date].md`
- **Learning notes:** `[source-type]-[slug].md` in `03-knowledge/areas/{domain}/{topic}/`
- **Permanent notes:** Descriptive title (e.g., `ADHD thrives with external triggers not motivation.md`)
- Full reference: `06-system/quick-reference/FILING-TAXONOMY.md`

## Rules

1. **Respect folder hierarchy** -- each folder has a specific PARA/cadence purpose
2. **Preserve frontmatter** -- all notes require YAML with required fields
3. **Follow file naming conventions** -- critical for Obsidian and git
4. **Never fabricate news** -- daily brief has strict 7-day freshness and source verification
5. **05-professional/ is NOT part of PARA** -- separate work content from knowledge base
6. **Check quick-reference before guessing** -- `06-system/quick-reference/` has standards
7. **Calendar events** -- routing rules at @.claude/rules/calendar-conventions.md
8. **Status — `03-knowledge/`** -- notas usam apenas `raw` (capturada/roteada, default) ou `distilled` (revisada, bolded, conectada). Pessoas em `03-knowledge/people/` usam `stub` ou `enriched`. Detalhes em @.claude/rules/status-knowledge.md
9. **Status — `01-inbox/`** -- itens usam `captured` (acabou de chegar) ou `processed` (já roteado; deletar/arquivar em até 7 dias). Sem estados intermediários tipo `processing`. Detalhes em @.claude/rules/status-inbox.md
10. **Status — `02-cadence/`** -- daily notes e weekly reviews usam `in-progress` enquanto ativos e `completed` ao fechar. Daily briefs e weekly check-ins são gerados já `completed`. Detalhes em @.claude/rules/status-cadence.md
11. **Campo `layer` foi removido** -- não existe mais em nenhuma nota. `status` sozinho carrega o estado. Lifecycles antigos (`draft → active → archived`, `draft → published`, `layer: 0-4`) estão deprecados.
12. **Knowledge routing** -- antes de rotear pra `03-knowledge/`, consultar o **mapa de subpastas** em `06-system/quick-reference/DIRECTORY-STRUCTURE.md` (leafs, propósitos, keywords) e a **lógica de decisão** em @.claude/rules/knowledge-routing.md (precedência leaf-first, policy de novo leaf via UMA pergunta).
13. **People** -- `/life-os:capture` mantém `03-knowledge/people/{slug}.md` bidirecionalmente quando `source_author` é detectado. Regra: @.claude/rules/people.md.
