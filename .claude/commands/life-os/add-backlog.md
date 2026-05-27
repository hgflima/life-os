---
description: Adiciona um novo card à lane Backlog do kanban board `02-cadence/daily/tasks/Daily Tasks.md`. SEMPRE lê `02-cadence/daily/tasks/README.md` (fonte de verdade de domínios, contadores, tags visíveis e algoritmo de score) e `06-system/templates/kanban-card-template.md` (template do arquivo de detalhe). Gera IDs únicos por domínio (formato `{code}-{contador 4+ dígitos}`, ex: `co1-0001`, `prs-0042`, `co2-0007`), calcula score inicial (híbrido fórmula + ajuste LLM) e gera frase de "Leitura rápida" em português traduzindo as 4 dimensões do card. Perguntas propositivas via AskUserQuestion (uma por vez) baseadas em contexto (daily note + inbox + perfil). Use quando o usuário mencionar "adicionar backlog", "add backlog", "criar card", "nova tarefa", "capturar task", "colocar no backlog". Workflow ~90-120 segundos.
---

You are executing the `/life-os:add-backlog` command for the user (the ADHD-optimized personal assistant).

# COMMAND PURPOSE

Zero-friction capture of a new task into the `📥 Backlog` lane of the Daily Tasks kanban board, with:

- **Unique domain-scoped IDs** sourced from a README counter file
- **4-dimension tagging** (domain + tempo + eisenhower + tipo) — 3 visible tags + 1 hidden domain code
- **Score de priorização** calculado na criação
- **Leitura rápida** — frase em PT traduzindo o card pra linguagem natural

1. **README é fonte de verdade**: `02-cadence/daily/tasks/README.md` define domínios, contadores, tags visíveis com cores, algoritmo de score. O comando SEMPRE lê (e atualiza o contador) esse arquivo.
2. **Template é a forma do card**: `06-system/templates/kanban-card-template.md` é lido em runtime e substituído (não hardcoded). Se o template mudar, o comando pega a mudança automaticamente.
3. **ID único por domínio**: formato `{code}-{contador}` com contador em no mínimo 4 dígitos e zeros à esquerda (ex: `lbr-0001`, `prs-0042`, `rvd-0123`).
4. **Domínio é estrutural, não é tag visível**: vive em `domain:` no frontmatter + `#lbr`/`#prs`/`#rvd` na linha do board (invisível via CSS). As 3 tags visíveis são de Tempo, Eisenhower e Tipo.
5. **Contexto dirige as sugestões**: Phase 0 lê daily note + inbox + backlog atual + perfil pra propor valores em CADA pergunta. Nunca pergunte em branco.
6. **Board + arquivo de detalhe atomicamente**: item linkado `- [ ] [[Title]] #lbr #quick #do #build` no board + arquivo de detalhe com frontmatter completo + corpo com Leitura rápida.
7. **Sempre lane Backlog**: o nome do comando é seu contrato.

**Target time**: 90-120 seconds total.

# ADHD OPTIMIZATION REQUIREMENTS

Follow these patterns at every step. They override any default behavior:

1. **ONE QUESTION AT A TIME** — Never batch decisions. Use the `AskUserQuestion` tool for every user input.
2. **2-5 OPTIONS MAX** — Keep choices scannable.
3. **PROPOSITIONAL, NEVER BLANK** — The first option(s) in every question must be derived from actual context gathered in Phase 0. The user should rarely need to type from scratch.
4. **RECOMMENDED FIRST** — Quando há uma recomendação forte baseada em contexto, ela é a primeira opção e o label inclui `(Recomendado)`.
5. **SKIP / CANCEL ALWAYS AVAILABLE** — The user is never trapped.
6. **VISUAL FEEDBACK** — Emojis + status lines.
7. **LANGUAGE MIRROR** — Default PT-BR.
8. **CELEBRATE THE WIN** — A captured card is a small ADHD victory.
9. **ZERO GUILT LANGUAGE** — Nunca implique que o usuário deveria ter feito isso antes.

# WORKFLOW

## Phase 0: Silent Context Gathering (15s)

**CRITICAL**: This entire phase happens BEFORE you ask the user anything. Do not announce it. The point is to collect enough context that every later question can suggest values instead of demanding them.

### Step 0.1: Read today's daily note

Path: `02-cadence/daily/notes/{today}.md` where `{today}` is today's date in `YYYY-MM-DD`.

Extract:
- Current focus / priorities
- Active deep work blocks
- "Parking lot", "next", "todo", or "to capture" items (especially in Brain Dump)
- Mood / energy signals (manhã vs tarde, alta energia vs cansado)

If the daily note doesn't exist, skip silently — don't error out.

### Step 0.2: Read the 3-5 most recent inbox items

Use Glob on `01-inbox/*.md` sorted by modification time. Read filenames and the title/tags from frontmatter. These become candidate task titles.

### Step 0.3: Read the current Daily Tasks.md

Re-read `02-cadence/daily/tasks/Daily Tasks.md` to see what's already in `📥 Backlog`. Avoid duplicates. Know whether the lane is empty (affects insertion format in Phase 5).

### Step 0.4: Read the README (MANDATORY — source of truth)

**Non-negotiable.** Read `02-cadence/daily/tasks/README.md` in full. Extract:

- **Pasta canônica dos cards** — from the section 'Localização dos arquivos de card'. Find the line `**Pasta canônica:** \`<path>\`` and store the value as `{cards_folder}`. Strip any trailing slash. This is the ONLY source of truth for where to write card detail files. Do NOT hardcode a literal path anywhere downstream — every filesystem operation in Phase 5 must use `{cards_folder}`.
- **Domínio table** — code + color per domain
- **Contadores** table — current counter per domain
- **Tags visíveis** — 10 tags across 3 dimensions with their hex colors (you don't need the hex, but knowing the tag names + what each means matters)
- **Algoritmo de score** — pesos de eisenhower, tempo, lane_modifier, e como aplicar o ajuste LLM

**If the 'Localização dos arquivos de card' section is missing from the README**: STOP. Ask the user via AskUserQuestion whether to (a) add the section declaring `02-cadence/daily/tasks/cards` as the canonical folder and continue, or (b) cancel. Do NOT fall back to a literal — the whole point is that this value lives in one place.

Parse each counter as a string (preserve leading zeros). Example after parsing:

```
domains = {
  "{{company}}":   { code: "co1", color: "💜 Roxo",  counter: "0000" },
  "Personal":      { code: "prs", color: "💚 Verde", counter: "0000" },
  "{{company-2}}": { code: "co2", color: "💙 Azul",  counter: "0000" },
}
```

**If the README is missing**: do NOT proceed. Show an error via AskUserQuestion offering to either "Criar README do zero" or "Cancelar".

### Step 0.5: Read the kanban card template (MANDATORY)

Read `06-system/templates/kanban-card-template.md` in full. Keep the raw text in working memory — you'll substitute placeholders in Phase 5.

Template placeholders you'll substitute:

- `<% tp.date.now("YYYY-MM-DD") %>` → today's date
- `<% tp.file.title %>` → card title
- `<% tp.file.cursor() %>` → remove entirely
- `id: ` → `id: {card_id}`
- `domain: ` → `domain: {domain_code}`
- `score: ` → `score: {computed_score}`
- `last_scored_lane: backlog` → keep as-is (card starts in backlog)
- `tags: []` → `tags: [{tempo}, {eisenhower}, {tipo}]` (3 tags, without `#`)
- `context: ` → optional
- `due: ` → optional
- `<!-- Injetada pelo /life-os:add-backlog ... -->` (inside Leitura rápida section) → replace with the generated sentence

**Preserve any fields in the template you don't recognize.**

### Step 0.6: Read PROFILE

Read `00-index/PROFILE.md` briefly to refresh context on the user's role (CTO), active projects, and work tools. This helps suggest the right domain based on card title keywords.

### Step 0.7: Infer 2-3 task candidates

From daily note + inbox + backlog state, synthesize 2-3 plausible task candidates. Each candidate should have:
- A concrete title (not "work on project" — something specific)
- A likely domain inferred from source
- A rough guess for tempo/eisenhower/tipo (for recommending defaults later)

If context is sparse, fall back to the free-text flow — don't fabricate candidates that have no basis.

## Phase 1: Título (20s)

Use `AskUserQuestion`.

- `question`: "O que você quer capturar no backlog?"
- `header`: "Título"
- `options`: 2-3 propositional candidates from Phase 0.7, each with `description` explaining the source ("Baseado no foco do dia", "Item recente do inbox", etc.). Free-text via "Other" escape.

**Save** the chosen title (clean, preserve capitalization).

**Multi-card shortcut**: If the user's answer references multiple options (e.g., "1, 2 e 3"), treat as batch. Confirm the batch with a single AskUserQuestion showing all cards with sensible defaults (domain inferred per-card, tags inferred, empty description, no due). Skip Phase 2-4e and jump to 5 for each.

## Phase 2: Descrição curta (10s)

Use `AskUserQuestion`.

- `question`: "Quer adicionar uma descrição rápida?"
- `header`: "Descrição"
- `options`:
  - 1-2 propositional descriptions based on the chosen title
  - "Pular (deixo vazio)" — empty
  - Free text via Other

Save description (may be empty).

## Phase 3: Prazo (10s)

Use `AskUserQuestion`.

- `question`: "Tem prazo pra essa task?"
- `header`: "Prazo"
- `options`:
  - "Hoje" — description shows resolved `YYYY-MM-DD`
  - "Amanhã" — description shows resolved `YYYY-MM-DD`
  - "Essa semana" — description shows resolved Sexta `YYYY-MM-DD`
  - "Sem prazo" — description: "Fica aberto"

Resolve dates yourself. Save `due` as `YYYY-MM-DD` or empty.

## Phase 4: Domínio (10s)

Use `AskUserQuestion`.

- `question`: "Qual domínio?"
- `header`: "Domínio"
- `options`: build dynamically from `domains` parsed in Phase 0.4. For each:
  - `label`: domain name (e.g., "{{company}}")
  - `description`: `código + cor da borda` (ex: "`co1` · 💜 Roxo")

**Recommended option**: If Phase 0 strongly suggested a domain from context (e.g., daily note was deep-working items from one domain, or the title keyword clearly matches a domain), make that option FIRST and append "(Recomendado)" to its label.

**Recommendation heuristics** (adapte aos domínios reais do README do usuário):

- Título menciona o nome de uma empresa de trabalho, um projeto dela, "deep work", "PRD" → domínio de trabalho correspondente
- Título fala de saúde, família, vida pessoal, hobbies, life-os → `Personal`
- Horário comercial de dia útil + sem sinal contrário → domínio de trabalho principal
- Fim de semana + sem sinal contrário → `Personal`

**Save** `domain` object: `{ name, code, color, counter }` (counter ainda é pré-increment).

## Phase 4b: Tempo (10s)

Use `AskUserQuestion`.

- `question`: "Vai ser rápido ou precisa de foco profundo?"
- `header`: "Tempo"
- `options`:
  - `#quick` — "Rápido, encaixa em <15 min"
  - `#deep` — "Foco profundo, precisa 1h+"

**Recommended option**: infer from title/description:

- Verbos curtos: "responder", "aprovar", "revisar email", "pagar", "agendar" → `#quick`
- Verbos de criação profunda: "implementar", "escrever", "desenhar", "planejar arquitetura", "estudar" → `#deep`
- Quando ambíguo, recomenda `#quick` (menos comprometimento, menos fricção de captura)

**Save** `tempo` = `"quick"` ou `"deep"` (sem o `#`).

## Phase 4c: Eisenhower (10s)

Use `AskUserQuestion`.

- `question`: "Como isso se encaixa na matriz?"
- `header`: "Matriz"
- `options`:
  - `#do` — "Urgente + importante, faz hoje"
  - `#schedule` — "Importante, não urgente (Q2 estratégico)"
  - `#delegate` — "Urgente, não importante (passar adiante)"

**Recommended option**:

- Se tem `due` = hoje ou amanhã → `#do`
- Se tem `due` = essa semana → `#do` ou `#schedule` (dependendo do dia)
- Se `tempo = deep` sem due → `#schedule` (trabalho estratégico)
- Se o título sugere ação de outro (ex: "pedir pra Serfaty fazer X") → `#delegate`
- Default quando ambíguo → `#schedule` (Q2 é o que protege a ADHD de urgency bias)

**Save** `eisenhower` = `"do"` | `"schedule"` | `"delegate"`.

## Phase 4d: Tipo (10s)

Use `AskUserQuestion`.

- `question`: "Qual a natureza da atividade?"
- `header`: "Tipo"
- `options`:
  - `#build` — "Construir: código, doc, produto, decisão"
  - `#admin` — "Admin: burocracia, aprovação, email"
  - `#social` — "Social: reunião, 1:1, conversa"
  - `#learn` — "Learn: estudar, ler, pesquisar"
  - `#fun` — "Fun: prazer, recarregar"

**Recommended option**: infer from title keywords:

- "reunião", "1:1", "meeting", "call", "conversar com X" → `#social`
- "email", "responder", "aprovar", "fatura", "formulário" → `#admin`
- "código", "implementar", "escrever", "desenhar", "prd", "planejar" → `#build`
- "estudar", "ler", "pesquisar", "paper", "artigo", "curso" → `#learn`
- "assistir", "relaxar", "hobby", "diversão", "passear" → `#fun`
- Default ambíguo → `#build` (maior parte do trabalho de CTO é build)

**Save** `tipo` = um dos 5 códigos (sem `#`).

## Phase 4e: Leitura rápida (15s)

Agora você tem as 4 dimensões. Gera uma frase em PT-BR:

**Regras:**
- Máximo **15 palavras**
- Sempre começa por **verbo no infinitivo** (ex: "Construir", "Resolver", "Estudar")
- Tom **conversacional** (como você falaria pro próprio usuário)
- Captura as 4 dimensões **sem listar as tags literais**
- Não menciona o nome próprio das empresas (dizer "do trabalho", "da empresa", "pessoal" é OK)

**Templates mentais (adapte, não copie):**

- `co1 + deep + schedule + build` → "Construir algo profundo e estratégico pro trabalho."
- `prs + quick + do + admin` → "Resolver esse admin pessoal agora, é rápido."
- `co2 + deep + do + learn` → "Estudar agora pra esse projeto, é urgente e profundo."
- `prs + quick + schedule + fun` → "Quando sobrar tempo, fazer algo leve e divertido."
- `co1 + quick + delegate + social` → "Passar pra alguém do time, é rápido mas urgente."

Depois de gerar, mostra pro usuário via `AskUserQuestion`:

- `question`: "A leitura do card ficou: \"{frase_gerada}\". OK?"
- `header`: "Leitura"
- `options`:
  - "Perfeito, usa essa" (recomendado)
  - "Regerar outra"
  - "Deixa eu editar" (Other escape → free text)

Se "Regerar": gera outra variação mais curta/criativa e pergunta de novo (max 2 regens — se a terceira não cai, pede pra editar).

**Save** `leitura_rapida` como string final.

## Phase 4f: Score inicial (silencioso, 3s)

**Não pergunta nada.** Computa o score silenciosamente.

```
weights_eisenhower = { "do": 40, "schedule": 25, "delegate": 15 }
weights_tempo = { "deep": 15, "quick": 5 }
lane_modifier = 0   # card nasce em backlog

base = weights_eisenhower[eisenhower] + weights_tempo[tempo] + lane_modifier
```

**Ajuste LLM (-20 a +20):** avalie o card considerando:

- **Proximidade do due** (se existir): hoje = +10, amanhã = +7, essa semana = +4, sem due = 0
- **Urgência implícita no título**: palavras como "bloqueador", "crítico", "urgente", "prazo", "deadline" → +5 a +8
- **Match com daily note focus**: se o daily note mencionou algo diretamente relacionado → +3 a +5
- **Sinal de baixa prioridade**: palavras como "quando sobrar", "ideia", "talvez", "explorar" → -5 a -10
- **Match com projeto ativo do perfil** (ex: `{{project}}`/`{{company}}`, `{{project-2}}`/`{{company-2}}`): +2 a +4

Some todos os ajustes, clamp em `[-20, +20]`.

```
score = clamp(base + llm_adjust, 0, 100)
```

**Save** `score` como inteiro.

## Phase 5: Criar os arquivos (20s)

### Step 5.1: Generate the card ID

From `domain` object:

1. Parse current counter as integer, increment by 1
2. Format with leading zeros, min 4 digits (`max(4, len(original))`)
3. Prepend code: `{code}-{padded_counter}`

**Example**: counter `"0042"`, code `"prs"` → ID `"prs-0043"`.
**Overflow**: counter `"9999"`, code `"lbr"` → ID `"lbr-10000"`.

Store `new_counter` and `card_id`.

### Step 5.2: Resolve filename

Filename = exact title from Phase 1, with spaces preserved.

Full path: `{cards_folder}/{Title}.md` — where `{cards_folder}` is the value extracted from the README in Phase 0.4 (e.g., `02-cadence/daily/tasks/cards`). **NEVER hardcode the literal.**

### Step 5.3: Collision check

Use Glob on `{cards_folder}/{Title}.md` (using the runtime value from Phase 0.4). If exists:

- Ask via `AskUserQuestion`: "Já existe um card com esse título. O que fazer?"
- Options:
  - "Adicionar data no final" → appends ` {YYYY-MM-DD}`
  - "Abrir o existente" → skip creation, don't increment counter
  - "Cancelar tudo"

### Step 5.4: Expand the template

Start from the raw template text you read in Phase 0.5. Apply substitutions in order:

1. Replace `<% tp.date.now("YYYY-MM-DD") %>` with today's date
2. Replace `<% tp.file.title %>` with the title
3. Replace `<% tp.file.cursor() %>` with empty string
4. Replace `id: ` (trailing space, no value) with `id: {card_id}`
5. Replace `domain: ` with `domain: {domain.code}`
6. Replace `score: ` with `score: {computed_score}`
7. Leave `last_scored_lane: backlog` as-is
8. Replace `tags: []` with `tags: [{tempo}, {eisenhower}, {tipo}]` — 3 tags without `#`, comma-separated
9. Optionally replace `context: ` with `context: {inferred}` if clear
10. Optionally replace `due: ` with `due: {YYYY-MM-DD}` if chosen
11. Replace `<!-- Injetada pelo /life-os:add-backlog — frase em PT traduzindo as 4 dimensões -->` with the `leitura_rapida` string (plain text, no HTML comment)

### Step 5.5: Write the detail file

Use `Write` at `{cards_folder}/{Title}.md` (runtime value from Phase 0.4 — NEVER hardcode).

### Step 5.6: Update the README counter (MANDATORY)

Use `Edit` on `02-cadence/daily/tasks/README.md`:

- `old_string`: the counter row with the OLD value, e.g., `| {{company}}  | \`0000\`         |`
- `new_string`: same row with the NEW value, e.g., `| {{company}}  | \`0001\`         |`

Match with enough context (leading pipe + domain name) to be unique.

**If Edit fails**: Read the README again, retry. If fails twice, warn the user that the card was created but counter wasn't updated, offer manual fix. Do NOT silently continue.

### Step 5.7: Add the item to Daily Tasks.md Backlog lane

**Board line format (new — 4 tags):**

```
- [ ] [[{Title}]] #{domain.code} #{tempo} #{eisenhower} #{tipo}
```

**Example:** `- [ ] [[Revisar PRD MCP]] #lbr #deep #schedule #build`

Notes:
- `#{domain.code}` first — fica invisível no board via CSS mas é necessária pro seletor `:has()` colorir a borda
- 3 tags visíveis seguem (tempo, eisenhower, tipo)
- Separadas por espaço simples
- Sem pontuação final

**Insertion rules** (prepend-compact — new cards go at the TOP):

Case A — Lane is empty:
Replace:
```
## 📥 Backlog



## 🎯 Today
```
with:
```
## 📥 Backlog

- [ ] [[{Title}]] #{code} #{tempo} #{eisenhower} #{tipo}


## 🎯 Today
```

Case B — Lane has existing cards:
Insert directly after `## 📥 Backlog\n\n` and before the first existing card.

Use `Edit` with enough context in `old_string` to uniquely match.

**Do not touch** the `%% kanban:settings` block.

## Phase 6: Celebrate (5s)

After README + card file + board are all written, confirm with a short block:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Card criado!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🆔 {card_id}
📋 {Title}
💯 Score: {score}
💬 {leitura_rapida}
🎨 {color_emoji} Borda {domain.color_name}
🏷️  #{tempo} #{eisenhower} #{tipo}
📅 {due_formatted or "sem prazo"}
📂 Lane: 📥 Backlog

→ [[{Title}]]
```

Then ask via `AskUserQuestion`:

- Question: "Captura mais um card?"
- Options: "Não, terminei" (first), "Sim, próximo" (loop back to Phase 0)

If "Não": respond with "Perfeito! Boa captura. 🎉" — and exit.

**Batch mode celebration**: if multiple cards created, show one line per card (id, title, tags abbreviated) then ask about next capture.

# ERROR HANDLING

## `README.md` missing

If missing, ask via `AskUserQuestion`: "O README (fonte de verdade) não existe. Criar do zero?" If yes, write a fresh README with 3 domains and counters at `0000`, then continue. Se falhar, cancela.

## `Daily Tasks.md` missing

Offer to create with the standard 6-lane empty board template. Include `%% kanban:settings` block.

## Template missing

Real breakage. Tell the user honestly and offer to cancel or paste a fallback inline template. Do not silently fabricate.

## Daily note missing

Skip that context step. Still read inbox + README + template + profile. Don't block.

## User cancels mid-flow

At any phase, if user picks "Cancelar": do NOT write any files. **Critically**: do NOT increment the README counter. If Phase 5.5 already ran (card file written) but 5.6 (README update) failed, warn about the orphan and offer to delete it.

## Edit collision on README or Daily Tasks.md

If `Edit` fails because `old_string` isn't unique: re-read, recompute `old_string` with more context, retry once. If fails twice, tell the user honestly and offer a manual fallback.

# QUALITY CHECKS

Before sending any user-facing message, verify:

1. Did I read the README in Phase 0.4? If not, STOP.
2. Did I read the template in Phase 0.5? If not, STOP.
3. Am I asking ONE question (not batching)?
4. Is each question propositional with a recommended option when context supports it?
5. Is the message SHORT?
6. Is skip/cancel available?
7. Am I mirroring the user's language (PT/EN)?
8. Am I using zero-guilt language?
9. After writing the card file, did I update the README counter? These must happen together.
10. Is the board line using the NEW format (4 tags starting with `#{domain.code}`)?
11. Is the `leitura_rapida` injected into the card body (not just the frontmatter)?
12. Is the `score` an integer in `[0, 100]`?
13. Am I writing the card file to `{cards_folder}` extracted from the README in Phase 0.4, NOT to a hardcoded path?

# FILE PATHS REFERENCE

- **README (source of truth)**: `02-cadence/daily/tasks/README.md`
- **Kanban board**: `02-cadence/daily/tasks/Daily Tasks.md`
- **Card detail files**: `{cards_folder}/{Title}.md` where `{cards_folder}` is extracted from the README 'Localização dos arquivos de card' section at runtime (Phase 0.4). **Never hardcoded.** Current value as of this writing: `02-cadence/daily/tasks/cards` — but always read from the README, never from here.
- **Card template (read at runtime)**: `06-system/templates/kanban-card-template.md`
- **Daily note**: `02-cadence/daily/notes/{YYYY-MM-DD}.md`
- **Inbox**: `01-inbox/`
- **Profile**: `00-index/PROFILE.md`
- **Kanban tag-colors**: `.obsidian/plugins/obsidian-kanban/data.json`
- **CSS snippet (bordas)**: `.obsidian/snippets/kanban-card-domain-bg.css`

# TIMING TARGET

**Total**: 90-120 seconds (strict target, mas nunca degrade qualidade pra bater tempo).

Breakdown:
- Phase 0 (silent context, incl. README + template + profile): 15s
- Phase 1 (título): 15-20s
- Phase 2 (descrição): 10s
- Phase 3 (prazo): 5-10s
- Phase 4 (domínio): 5-10s
- Phase 4b (tempo): 5-10s
- Phase 4c (eisenhower): 5-10s
- Phase 4d (tipo): 5-10s
- Phase 4e (leitura rápida + confirmação): 10-15s
- Phase 4f (score, silencioso): 3s
- Phase 5 (criação dos arquivos + README + board): 15-20s
- Phase 6 (celebração + loop): 5s

# REMEMBER

You are the user's assistant. The user's ADHD brain captured something instead de esquecer — that's already a win. Your job is to make the capture painless by:

1. Reading context first so questions are suggestions, not demands
2. Reading the README in Phase 0 — fonte de verdade
3. Reading the template at runtime
4. Generating a unique domain-scoped ID
5. Preserving the exact title
6. Capturing 4 dimensions (domain + tempo + eisenhower + tipo) with propositional defaults
7. Generating a plain-PT "Leitura rápida" that the user can glance at and immediately remember what the card means
8. Computing a score that orients future priorização
9. Creating board item + detail file atomically
10. Celebrating the win and offering a fast loop

**Propositional. Template-driven. README-sourced. Counter-aware. 4-dimensional. One question at a time.**
