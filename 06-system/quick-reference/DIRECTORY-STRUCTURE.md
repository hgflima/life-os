---
type: quick-reference
topic: directory-structure
created: 2026-04-20
status: canonical
tags:
  - "#quick-reference"
  - "#system"
  - "#organization"
---

# Directory Structure — Life-OS Vault

Last updated: 2026-04-20

Single source of truth pra estrutura de diretórios do vault. Toda dúvida sobre "onde fica X" ou "onde filar Y" resolve aqui.

## Como referenciar em outros arquivos

- **Arquivos do vault** (READMEs, quick-refs, notas): wikilink → `[[DIRECTORY-STRUCTURE]]`
- **Config do Claude Code** (`.claude/**`, `CLAUDE.md`): backtick path → `` `06-system/quick-reference/DIRECTORY-STRUCTURE.md` `` (ou `@06-system/...` quando dentro de CLAUDE.md)

## Princípios

- **Prefixos numerados** (`00-` a `07-`) impõem ordem visual e sinalizam grupos ortogonais. Mover pasta = mudar prefixo.
- **PARA escopo**: `03-knowledge/` implementa PARA (Projects/Areas/Resources/Archives) pra aprendizado pessoal.
- **`05-professional/` NÃO faz parte de PARA** — é work content (projetos, deliverables), organizado por empresa/projeto. Separação estrita de `03-knowledge/`.
- **Leaf-first em `03-knowledge/`**: sempre preferir a subpasta mais profunda existente. Lógica de decisão (precedência, policy de novo leaf) vive em `.claude/rules/knowledge-routing.md`.
- **Raiz das pastas top-level contém só subpastas + README**. Arquivos soltos (incluindo MOCs) vão pra subpasta dedicada.

## Árvore de alto nível

```
life-os/
├── 00-index/          # User config (WHO)
├── 01-inbox/          # Capture bucket (WHAT)
├── 02-cadence/        # Rhythm/tempo (WHEN)
├── 03-knowledge/      # PARA second brain (WHY)
├── 04-personal/       # Personal domain (life outside work)
├── 05-professional/   # Work content (NOT PARA)
├── 06-system/         # Life-OS config (templates, guides, quick-reference)
└── 07-bin/            # Scripts/executáveis (reservado)
```

---

## `00-index/` — Metadados pessoais (WHO)

Perfil, interesses, pessoas/assuntos monitorados, hábitos ativos.

| Arquivo | Propósito |
|---|---|
| `PROFILE.md` | Background, goals, identidade |
| `INTERESTS.md` | Tópicos de interesse ativo |
| `WATCHLIST.md` | Pessoas/assuntos sob observação |
| `HABITS.md` | Rastreamento de hábitos praticados |

Estrutura flat (sem subpastas).

---

## `01-inbox/` — Capture bucket (WHAT)

Zona de captura rápida. Todos os itens entram aqui com `status: captured` e são roteados depois.

- **Organização**: flat (sem subpastas), arquivos com prefixo por tipo.
- **Naming**: `{type}-{slug}-{date}.md` (ex: `blog-post-claude-code-security-2026-04-08.md`).
- **Lifecycle**: `captured` → `processed` (após roteamento, deletar/arquivar em até 7 dias).
- **Macro de roteamento**: `[[INBOX-ROUTING]]`
- **Status values**: `.claude/rules/status-inbox.md`

---

## `02-cadence/` — Ritmo (WHEN)

Notas ligadas a intervalos de tempo: daily, weekly.

```
02-cadence/
├── daily/
│   ├── notes/         # Daily journal (YYYY-MM-DD.md)
│   ├── briefs/        # AI news briefs (YYYY-MM-DD.md)
│   └── tasks/         # Kanban + cards individuais
│       └── cards/
└── weekly/
    ├── reviews/       # Weekly retrospective
    └── checkins/      # AI weekly check-in
```

- **Naming**: `YYYY-MM-DD.md` pra daily notes/briefs; `YYYY-MM-DD Event Title.md` pra eventos Full Calendar (espaços, não hífens).
- **Status values**: `.claude/rules/status-cadence.md`

---

## `03-knowledge/` — Second brain (WHY)

PARA second brain. Knowledge pessoal pra aprendizado e retrieval.

```
03-knowledge/
├── areas/             # Responsabilidades contínuas
├── resources/         # Material de referência (não-ativo)
├── people/            # Fichas de pessoas (auto-criadas)
├── mocs/              # Maps of Content (hubs temáticos)
└── README.md
```

Raiz só contém subpastas + README + MOCs (em `mocs/`). Nunca deixar arquivos soltos na raiz.

### `areas/` — Responsabilidades contínuas

| Leaf | Purpose | Keywords |
|---|---|---|
| `areas/health/adhd/` | TDAH: neurociência, estratégias, pesquisa | adhd, tdah, dopamina, dopamine, focus, hyperactivity, ritalina, neurodivergent |
| `areas/health/breathing/` | Respiração e regulação fisiológica | breathing, respiração, wim hof, co2, coherent breathing |
| `areas/growth/mindfulness/` | Meditação, atenção plena, zen | mindfulness, meditation, meditação, zen, presence, awareness |
| `areas/growth/mindset/` | Clear thinking, método, produtividade | clear thinking, mindset, productivity sem adhd |
| `areas/hobbies/music/` | Música, guitarra, ferramentas musicais | guitar, música, chord, tab, backing track, audio plugin |

### `resources/technical/` — Conhecimento técnico (SWE, IA)

| Leaf | Purpose | Keywords |
|---|---|---|
| `resources/technical/ai-ml/` | AI/ML geral (fora de harness-engineering) | LLM, training, inference, model, AI coding workflow |
| `resources/technical/ai-ml/harness-engineering/` | Harness, context engineering, agent orchestration | harness, context engineering, agent teams, orchestrator |
| `resources/technical/ai-ml/videos/` | Vídeos técnicos de AI/ML | video + ai-ml sem match mais específico |
| `resources/technical/marketing/storytelling/` | Storytelling framework | storytelling, narrative framework, PAST |

### `resources/ai-tools/` — Ferramentas de IA

Cada tool vive na sua própria subpasta.

| Leaf | Purpose |
|---|---|
| `resources/ai-tools/claude-code/` | Claude Code CLI |
| `resources/ai-tools/claude-mem/` | Claude Memory |
| `resources/ai-tools/continual-learning/` | Patterns de continual learning |
| `resources/ai-tools/fireworks/` | Fireworks AI |
| `resources/ai-tools/flowdeck/` | Flowdeck |
| `resources/ai-tools/free-code/` | Free Code (Claude fork) |
| `resources/ai-tools/onecli/` | OneCLI |
| `resources/ai-tools/rowboat/` | Rowboat |
| `resources/ai-tools/rtk/` | RTK (Rust Token Killer) |
| `resources/ai-tools/{new-tool}/` | Novas ferramentas: criar sob demanda (policy de novo leaf) |

`claude-code/` tem subdivisões fixas: `articles/`, `docs/`, `features/`, `frameworks/`, `plugins/`, `skills/`. Manter esse padrão ao adicionar.

### `resources/dev-tools/` — Ferramentas de desenvolvimento (não-AI)

| Leaf | Purpose | Keywords |
|---|---|---|
| `resources/dev-tools/CLI/{tool}/` | CLI standalone (fzf, mole, ripgrep) | CLI, terminal tool, shell |
| `resources/dev-tools/libs/{lang}/{lib}/` | Bibliotecas por linguagem | python/textual, typescript/zod, rust/tokio |
| `resources/dev-tools/standalone-apps/{app}/` | Apps desktop/GUI | obsidian, raycast, linear |

### `resources/misc-tools/` — Ferramentas que não são AI nem dev

| Leaf | Purpose |
|---|---|
| `resources/misc-tools/figma/` | Figma-related |
| `resources/misc-tools/{tool}/` | Outras ferramentas (screen recorder, video gen) |

### `resources/career/` — Carreira, entrevistas

Conteúdo sobre carreira, preparo pra interviews. Flat.

### `people/` — Fichas de pessoa

**Auto-criada** pelo `/life-os:capture` quando `source_author` é detectado. Nunca criar manualmente. Regra completa em `.claude/rules/people.md`.

### `mocs/` — Maps of Content

Hubs temáticos que linkam pra conjuntos de notas (essential reads, reference, people, related MOCs). Nomenclatura: `moc-{topic-slug}.md` (kebab-case, sem acentos, sem espaços).

MOCs atuais: `moc-adhd`, `moc-claude-code`, `moc-harness-engineering`, `moc-musica`.

Novos MOCs sempre entram em `mocs/` (nunca na raiz de `03-knowledge/`).

---

## `04-personal/` — Vida pessoal

Domínios da vida fora do trabalho.

```
04-personal/
├── calendar/
│   ├── personal/      # Consultas médicas, saúde, compromissos pessoais
│   ├── work/          # Reuniões/eventos {{company}} (local mirror do remoto)
│   └── family/        # Compromissos sua família
├── diary/             # Diário pessoal
├── family/            # Família (2026/, parenting-projects/)
├── finance/           # Finanças (budget/, goals/, investments/, side-income/)
├── growth/            # Desenvolvimento (communication/, creative-pursuits/, leadership/, technical-skills/)
├── health/            # Saúde pessoal
└── README.md
```

### Calendar — local vs remoto

A pasta `calendar/` é a **agenda local** (Full Calendar plugin do Obsidian). Arquivos markdown com frontmatter, naming `YYYY-MM-DD Event Title.md` (**espaços, não hífens**).

Coexiste com **agenda remota** (Google Calendar via skill `google-calendar`, conta `work`). Um evento pode viver nas duas camadas simultaneamente (ex: consulta durante expediente = `personal/` local + `work` remota).

Convenção completa: `.claude/rules/calendar-conventions.md`

---

## `05-professional/` — Work (NOT PARA)

Work content, organizado por empresa/projeto. **Separado de `03-knowledge/`** — nunca misturar.

```
05-professional/
├── archives/          # Anos antigos
├── companies/
│   ├── gohorse/       # Learnings próprios, projetos experimentais
│   ├── work/          # Empresa atual (Fintech)
│   └── family/        # Outra empresa
├── cross-company/     # Multi-empresa
├── cto-resources/     # Recursos pra função CTO (architecture-patterns/, hiring/, leadership/, performance/, vendor-evaluation/)
└── README.md
```

Estrutura profunda interna de `companies/{company}/`: `architecture/`, `events/`, `interviews/`, `meetings/`, `people/`, `projects/`, `strategy/`.

Detalhe completo (decision flowchart, naming de ADRs, meetings, projetos): `[[PROFESSIONAL-FILING-PATTERNS]]`

---

## `06-system/` — Config do Life-OS

```
06-system/
├── templates/         # Templates reutilizáveis (daily, weekly, inbox, learning, permanent, moc, person, + professional/)
├── guides/            # Workflow & setup guides (DAILY-RITUAL, PROCESSING-RULES, CALENDAR-SETUP, ...)
├── quick-reference/   # Cheatsheets & quick lookup
└── README.md
```

### Quick-references chave

| Arquivo | Propósito |
|---|---|
| `[[DIRECTORY-STRUCTURE]]` | Este arquivo — mapa do vault |
| `[[FILING-TAXONOMY]]` | Naming conventions (kebab-case, prefixos, slugs) |
| `[[FRONTMATTER-CHEATSHEET]]` | Campos YAML por tipo de nota |
| `[[INBOX-ROUTING]]` | Macro de roteamento + flowchart |
| `[[STATUS-VALUES]]` | Valid status por tipo |
| `[[PROFESSIONAL-FILING-PATTERNS]]` | Detalhe de `05-professional/` |
| `[[OBSIDIAN-CONFIGURATION]]` | Plugins e config do Obsidian |
| `[[CLAUDE-CODE-INTEGRATION]]` | Comandos `/life-os:*` disponíveis |

---

## `07-bin/` — Scripts/executáveis (reservado)

Pasta vazia reservada pra scripts e executáveis futuros. Scripts ativos hoje vivem em `scripts/` (raiz do repo, operacional).

---

## Pastas operacionais (fora do vault conceitual)

Existem no raiz do repo mas não fazem parte do sistema de knowledge:

- `scripts/` — Scripts Python de automação (auto-linking, migrations)
- `backup/` — Snapshots pré-migração
- `graphify-out/` — Output do skill `graphify`
- `.claude/`, `.obsidian/`, `.serena/`, `.github/` — Config de ferramentas

Não são destinos de captura nem roteamento.

---

## Referências cruzadas

- Naming conventions: `[[FILING-TAXONOMY]]`
- Frontmatter YAML: `[[FRONTMATTER-CHEATSHEET]]`
- Lógica de roteamento leaf-first: `.claude/rules/knowledge-routing.md`
- Status values: `.claude/rules/status-knowledge.md`, `.claude/rules/status-inbox.md`, `.claude/rules/status-cadence.md`
- People flow: `.claude/rules/people.md`
- Calendar: `.claude/rules/calendar-conventions.md`
