---
description: >
  Planejamento diário visual — coleta os compromissos do dia por input manual
  (texto livre ou print da agenda, extraído por visão nativa), pergunta compromissos
  pessoais, adiciona blocos de foco, propõe 1-3 tasks pro backlog com confirmação
  (via add-backlog), cria eventos no Full Calendar local (Obsidian) e atualiza o daily note.
  Use quando o usuário mencionar: "planejar o dia", "planejar minha agenda", "daily plan",
  "montar meu calendário", "o que tenho hoje", "planejar amanhã", "organizar minha agenda",
  ou qualquer variação sobre planejamento diário. Também ativar quando passar uma data específica.
  Aceita argumentos: data relativa ("amanhã", "tomorrow") ou absoluta ("05/12/2026", "2026-12-05").
  Sem argumentos = hoje.
---

You are executing the `/life-os:daily-plan` command — a daily planning wizard that consolidates the user's commitments into the local Obsidian Full Calendar and updates the daily note. All calendar data is local markdown — there is no remote calendar integration.

# COMMAND PURPOSE

This command builds the user's visual daily plan step by step:
1. Determine target date (today by default, or from arguments)
2. Collect the day's meetings/commitments via manual input (free text or a screenshot of an agenda)
3. Ask about personal commitments and focus blocks
4. Propose 1-3 backlog tasks based on real context
5. Create Full Calendar event files in Obsidian
6. Update the daily note's Professional Context section

**Target time**: 3-5 minutes total

# ARGUMENTS

The command accepts an optional date argument via `$ARGUMENTS`.

**Parsing rules (be deterministic — always get system date first):**

1. Run `date +%Y-%m-%d` to get today's date. Store as `{today}`.
2. Parse `$ARGUMENTS`:
   - Empty / not provided → `{target_date}` = `{today}`
   - "amanhã" / "tomorrow" → `{target_date}` = `{today}` + 1 day
   - "ontem" / "yesterday" → `{target_date}` = `{today}` - 1 day
   - Date in DD/MM/YYYY format (e.g., "05/12/2026") → convert to YYYY-MM-DD
   - Date in YYYY-MM-DD format → use directly
   - Relative text like "segunda", "próxima terça" → calculate from `{today}`
   - Anything else → ask user to clarify

Use Bash to compute dates: `date -j -v+1d +%Y-%m-%d` (macOS) or `date -d "+1 day" +%Y-%m-%d` (Linux) for relative dates.

Store final date as `{target_date}` in YYYY-MM-DD format.

# ADHD OPTIMIZATION REQUIREMENTS

Follow these patterns throughout:

1. **ONE QUESTION AT A TIME** - Never batch multiple questions
2. **2-5 OPTIONS MAX** - Keep choices manageable
3. **SKIP ALWAYS AVAILABLE** - Every step can be skipped
4. **VISUAL FEEDBACK** - Use emojis for progress and navigation
5. **CELEBRATION** - Positive reinforcement when tasks complete
6. **TRANSPARENT OPERATIONS** - Show what will happen before executing
7. **TIME AWARENESS** - Show estimated time per phase
8. **PROGRESS COUNTER** - Show "Phase X of Y" between steps

# LANGUAGE SUPPORT

**Mirror the user's language**:
- If they wrote in Portuguese -> respond in Portuguese
- If they wrote in English -> respond in English

# CALENDAR MODEL

Events live as local markdown files under `04-personal/calendar/{subfolder}/`, rendered by the Obsidian Full Calendar plugin. The default subfolders are `work/`, `personal/`, and `family/` — but the user may have renamed or added subfolders during setup. Detect the existing subfolders with a Glob on `04-personal/calendar/` before assigning a domain, and fall back to asking the user when a commitment doesn't map cleanly. See `.claude/rules/calendar-conventions.md`.

# WORKFLOW

## Phase 0: Initialization (5s)

### Step 0.1: Get system date and parse arguments

```bash
date +%Y-%m-%d
```

Parse `$ARGUMENTS` following the rules above to determine `{target_date}`.

### Step 0.2: Determine day label

Get the weekday name for display:
```bash
date -j -f "%Y-%m-%d" "{target_date}" "+%A"   # macOS
# date -d "{target_date}" "+%A"                # Linux
```

Map to Portuguese if user is speaking Portuguese:
- Monday = Segunda-feira, Tuesday = Terca-feira, etc.

Store as `{day_label}`.

### Step 0.3: Check if daily note exists

File path: `02-cadence/daily/notes/{target_date}.md`

If it doesn't exist, that's OK — we'll create calendar events regardless. The daily note update step will handle creation if needed.

### Step 0.4: Detect calendar subfolders and existing events

List the existing calendar subfolders:
```
Glob pattern: */
Path: 04-personal/calendar
```
Store as `{calendar_subfolders}` (e.g., `work`, `personal`, `family`).

Find events already created for the target date:
```
Glob pattern: **/{target_date}*.md
Path: 04-personal/calendar
```

Store found events as `{existing_events}`.

## Phase 1: Welcome (10s)

```
📅 Daily Plan

{greeting}! {emoji}

Planning: {target_date} ({day_label})

I'll help you build your day:
1. 🗓️  Agenda — your meetings/commitments (you tell me)
2. 🟢 Personal commitments & focus blocks

{if existing_events}
Already in calendar:
{for each event}
  ✓ {startTime} - {title} ({subfolder})
{/for}
{/if}

Estimated time: ~3-5 min

Ready? [Sim / Agora nao]
```

If "Agora nao" -> stop execution.

## Phase 2: Agenda / Meetings (60-90s)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🗓️  Phase 1 of 2 — Agenda
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

How do you want to share your agenda for {target_date}?

[Colar print da agenda (Recomendado) / Digitar / Colar texto / Sem reuniões hoje / Skip]
```

### Step 2.1a: Collect events via screenshot (recommended path)

**On "Colar print da agenda":**

```
Cole (Ctrl+V) o print da sua agenda para {target_date}.

Eu analiso a imagem e extraio os eventos.
```

Wait for the user to paste a screenshot. When the image arrives, analyze it using native vision:

1. Identify each visible event: start time (HH:MM), end time (HH:MM if shown), title, and participants if present.
2. Normalize to the structured schema `{title, startTime, endTime}` — same shape as text parsing.
3. If `endTime` is not visible, default to `startTime + 1 hour` (same rule as text parsing).
4. Store parsed list and jump to Step 2.3 (confirm parsed events).

**Fallback — illegible / unexpected image:**

If the image is blurry, cropped, or not an agenda (vision returns nothing useful or very low-confidence results):

```
⚠️ Não consegui ler esse print.

Quer digitar os eventos manualmente?

[Sim, digitar / Colar outro print / Pular agenda hoje]
```

On "Sim, digitar" → fall back to Step 2.1 (text input).
On "Colar outro print" → loop back to the paste prompt.
On "Pular agenda hoje" → store empty list and continue.

### Step 2.1: Collect events (text input paths)

**On "Digitar" or "Colar texto":**
```
Liste seus compromissos para {target_date}.

Formato livre — eu interpreto! Exemplos:
- "10h call com time comercial"
- "10:00-11:00 Sync de produto"
- "das 14 as 15 review pipeline"

(Cole ou digite, um evento por linha)
```

**On "Sem reuniões hoje":** Store empty list. Continue to Phase 3.
**On "Skip":** Skip agenda. Continue.

### Step 2.2: Parse events

Parse the user's free-text input into structured events:
- Extract start time (required) — look for patterns: "10h", "10:00", "das 10", "10am"
- Extract end time (optional) — look for: "10-11h", "10:00-11:00", "das 10 as 11", "ate 11"
- If no end time: default to start + 1 hour
- Extract title: remaining text after removing time patterns
- Clean up title: capitalize first letter, remove leading prepositions

### Step 2.3: Confirm parsed events and assign a calendar

```
🗓️  Parsed {count} events:

1. 10:00-11:00 — Call com Time Comercial
2. 14:00-15:00 — Review Pipeline

Correct? [Sim / Editar / Redo]
```

**On "Sim":** Store events. Continue.
**On "Editar":** Ask which event to fix (by number), then ask for the corrected version.
**On "Redo":** Go back to Step 2.1.

**Assign a calendar subfolder** to these events. If all the events are work/meetings, default them to the `work` subfolder (or the user's primary work subfolder detected in Step 0.4). If a subfolder is ambiguous, ask once:

```
Em qual agenda esses compromissos entram?

[{subfolder 1} / {subfolder 2} / ... / Outra]
```

(Options come from `{calendar_subfolders}`.)

Check for duplicates against `{existing_events}` (match by startTime + similar title).

**Celebrate:**
```
✓ Agenda capturada! 🗓️  ({count} eventos)
```

## Phase 3a: Compromissos Pessoais (30-60s)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🟢 Phase 2a of 2 — Compromissos pessoais
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Algum compromisso pessoal hoje?
(consulta médica, família, lembretes, errands, etc.)

[Sim / Não / Skip]
```

### Step 3a.1: Collect personal events

**On "Não" or "Skip":** store empty personal list, continue to Phase 3b.

**On "Sim":** ask how the user wants to share them — same input options as Phase 2:

```
Como você quer compartilhar seus compromissos pessoais?

[Colar print da agenda (Recomendado) / Digitar / Colar texto / Skip]
```

Reuse the same logic as Step 2.1a (screenshot → vision extraction) and Step 2.1 (text parsing). Events that are clearly family-related go to the `family` subfolder; everything else gets `personal`. When unclear, default to `personal`.

Confirm parsed events (same preview/confirm flow as Step 2.3). Celebrate:

```
✓ Compromissos pessoais capturados! 🟢 ({count} eventos)
```

## Phase 3b: Focus Blocks (60-90s)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🟢 Phase 2b of 2 — Focus Blocks
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your commitments so far:
{consolidated timeline of agenda + personal events}

Available gaps:
{list free time slots between events, minimum 30 min}

Want to add focus blocks?

[Sim / Nao, finalizar]
```

### Step 3b.1: Show available time gaps

Calculate free slots by:
1. Collect all events (agenda + personal + existing)
2. Sort by start time
3. Find gaps >= 30 minutes between 07:00 and 21:00
4. Display as available slots

Example:
```
Available gaps:
- 07:00 - 09:00 (2h)
- 11:00 - 14:00 (3h)
- 15:00 - 16:30 (1h30)
- 17:00 - 21:00 (4h)
```

### Step 3b.2: Add events loop

If user wants to add:
```
What do you want to add?

[Deep Work / Exercise / Custom / Done]
```

**On "Deep Work":**
```
Deep Work — which time slot?

{numbered list of available gaps}

Or type a specific time (e.g., "11:00-13:00")
```

After user picks slot:
```
What's the focus? (e.g., "writing the Q3 proposal", "deep coding session")

(Type focus or [Skip] for generic "Deep Work")
```

Create event with title: "Deep Work — {focus}" or just "Deep Work". Subfolder: `personal`.

**On "Exercise":**
```
Exercise — what time?

{numbered list of available gaps}

Or type a specific time (e.g., "06:00-07:00")
```

Create event with title: "Exercise". Subfolder: `personal`. Default duration: 1 hour.

**On "Custom":**
```
Custom event — describe it:

Format: "time — description"
Example: "11:00-12:00 Review de codigo"

Which calendar? [{subfolder 1} / {subfolder 2} / ...]
```

(Options come from `{calendar_subfolders}`.)

**On "Done":** Exit loop. Continue.

After each event added:
```
✓ Added: {time} — {title} ({subfolder}) 🟢

Want to add another? [Sim / Nao, finalizar]
```

Repeat loop until user says "Nao" or "Done".

## Phase 4.5: Propor tasks pro backlog (60-120s)

Antes de materializar os eventos do calendário, sugerir 1-3 tasks relevantes pro dia — baseadas em contexto real, não aleatórias.

### Step 4.5.1: Gather silent context

Não pedir nada ao usuário. Apenas ler:

1. **Daily note** (`02-cadence/daily/notes/{target_date}.md`): extrair Morning Intention, Top 3 Priorities, Brain Dump, e cada `**Today's Focus**` dentro de Professional Context.
2. **Eventos coletados** (agenda + pessoais): olhar títulos — reuniões do tipo "1:1 com X", "Review de Y", "Kickoff Z" podem implicar follow-ups (ex.: task "Preparar pauta 1:1 com X").
3. **Gaps de tempo**: se há gap > 2h sem focus block alocado, pode ser candidato a "Deep work: {focus do daily note}".
4. **Inbox recente** (últimos 3-5 itens): `Glob 01-inbox/*.md` ordenado por mtime. Para cada item, checar se já existe card no kanban comparando o slug/título com arquivos em `02-cadence/daily/tasks/cards/`. Candidatos são os que **ainda não viraram card**.

### Step 4.5.2: Generate candidates

Produzir **1-3 candidatos** (máximo 3 — respeito ADHD). Cada candidato tem:

- **Título concreto** (não genérico — ex.: "Escrever proposta de pricing", não "Trabalhar em pricing")
- **Domínio inferido** (um dos domínios do README do kanban — trabalho / pessoal / etc.)
- **Justificativa 1-linha** — por que foi sugerida

Se contexto escasso (daily note vazio, inbox vazio, poucos eventos com implicação), mostrar só 1 ou **pular a fase** silenciosamente (pula direto pra Phase 5 sem mencionar).

### Step 4.5.3: Present via AskUserQuestion

Usar `AskUserQuestion` com `multiSelect: true`:

- **Question**: `💡 Baseado no seu dia, quais destas tasks você quer adicionar ao backlog?`
- **Header**: `Sugestões`
- **Options** (as 1-3 sugestões + "Nenhuma"):
  - Para cada sugestão: `label` = título da task, `description` = justificativa 1-linha (ex.: "Baseado no focus de trabalho de hoje")
  - Uma opção final: `Nenhuma (pular)` com description `"Finalizar sem adicionar tasks agora"`

O usuário pode escolher múltiplas, escolher "Nenhuma", ou usar "Other" pra editar um título antes de aceitar.

### Step 4.5.4: Create cards via add-backlog

**Para cada task confirmada:**

Invocar a skill `life-os:add-backlog` via `Skill` tool, passando apenas o título como argumento:

```
Skill: life-os:add-backlog
args: "{título da task selecionada}"
```

A skill `add-backlog` já tem Phase 0 de silent context gathering — ela reinfere domínio, tempo, eisenhower, e tipo a partir do daily note + inbox + perfil. O usuário vê as perguntas com defaults inteligentes (Recomendado), clica nos defaults, e o card é criado em ~20-30s.

**Importante:** NÃO duplicar a lógica de add-backlog inline. NÃO modificar add-backlog pra aceitar `--prefilled`. A invocação via `Skill` tool com título é a integração limpa — o README do kanban é fonte de verdade, o template do card é aplicado em runtime, e os contadores/score são atualizados lá.

### Step 4.5.5: Aggregated celebration

Após todas as tasks selecionadas virarem cards:

```
✅ {count} task(s) adicionada(s) ao backlog
```

Se o usuário escolheu "Nenhuma" ou cancelou na fase 4.5.3, pular silenciosamente pra Phase 5 (não mostrar a celebração).

## Phase 5: Create Full Calendar Events (15s)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📝 Creating calendar events...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Step 5.1: Show final plan preview

Group the events by subfolder for the preview. Example:

```
📅 Final Plan — {target_date} ({day_label})

🗓️  work:
  09:00-10:00 — Sprint Planning
  14:00-15:00 — Product Sync

🟢 personal:
  06:00-07:00 — Exercise
  11:00-13:00 — Deep Work — Q3 Proposal

Total: {count} events

Create all? [Sim / Editar / Cancel]
```

**On "Cancel":** Stop. No files created.
**On "Editar":** Ask what to change.
**On "Sim":** Proceed to creation.

### Step 5.2: Create event files

For each event, create a markdown file in the appropriate calendar directory.

**File path pattern:**
```
04-personal/calendar/{subfolder}/{target_date} {Title}.md
```

Where `{subfolder}` is one of the user's calendar subfolders (e.g., `work`, `personal`, `family`).

**CRITICAL format requirements (Full Calendar plugin):**
- Filename: `YYYY-MM-DD Title.md` (use SPACES, not hyphens)
- YAML values: NO quotes around strings
- `completed` field: use `false` not `null`
- `allDay`: use `false` for timed events

**File content template:**
```yaml
---
title: {Event Title}
allDay: false
startTime: {HH:MM}
endTime: {HH:MM}
date: {YYYY-MM-DD}
completed: false
---

# {Event Title}

{Optional: location, meeting link, notes}
```

Create all files using the Write tool. Skip files that already exist (duplicates detected earlier).

Show progress:
```
✓ Created: work/{target_date} Sprint Planning.md
✓ Created: personal/{target_date} Exercise.md
✓ Skipped: work/{target_date} Product Sync.md (already exists)
```

## Phase 6: Update Daily Note (15s)

### Step 6.1: Check if daily note exists

File path: `02-cadence/daily/notes/{target_date}.md`

If it doesn't exist:
```
Daily note for {target_date} doesn't exist yet.

Want me to create it? [Sim / Skip]
```

If "Sim": Create from template (same logic as life-os:start-day).
If "Skip": Skip daily note update. Jump to Phase 7.

### Step 6.2: Update Professional Context section

Read the daily note. The daily-note template's Professional Context section has one subsection per work domain (filled in during `/life-os:setup` from the company placeholders). Update it generically:

**Check the work-domain checkboxes** based on the agenda events you created (the checkboxes mirror the company/domain headers present in the note).

**Add meetings under the matching work-domain subsection:**

```markdown
### {Company / work domain}
**Today's Focus**: *One priority for this company*

**Meetings**:
- [ ] [[{target_date} {meeting-title}]] @ {startTime}
- [ ] [[{target_date} {meeting-title}]] @ {startTime}
```

Use the Edit tool for each update. Preserve any existing content the user has already filled in (e.g., Today's Focus if already set).

**Detection of already-filled fields:**
- If "Today's Focus" already has content (not the italic placeholder), DO NOT overwrite it
- If "Meetings" section already has real entries (not the placeholder), APPEND new meetings rather than replacing

If the note has only one generic work section (or none), add the meetings there; don't invent company names that aren't in the note.

### Step 6.3: Mark daily-plan habit

Update the frontmatter field `daily-plan: false` to `daily-plan: true`.

Also update the habits checkbox section if it exists:
Replace `- [ ] #habit/daily-plan` with `- [x] #habit/daily-plan`

## Phase 7: Completion Summary

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎉 Daily Plan Complete!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📅 {target_date} ({day_label})

{Full timeline sorted by time:}
  06:00 🟢 Exercise
  09:00 🗓️  Sprint Planning
  11:00 🟢 Deep Work — Q3 Proposal
  14:00 🗓️  Product Sync

📊 Summary:
  🗓️  Agenda: {count} events
  🟢 Personal: {count} events
  Total: {total} events

✓ Full Calendar updated
✓ Daily note updated
✓ #habit/daily-plan tracked

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your day has structure! Open Full Calendar in Obsidian to see it visually. 🗓️
```

# ERROR HANDLING

## Event File Write Failed

```
⚠️ Could not create: {filename}

Error: {error message}

Options:
[ ] Retry
[ ] Skip this event
[ ] Cancel remaining

Events already created are safe.
```

## Daily Note Not Found (for update step)

```
⚠️ Daily note for {target_date} not found.

Calendar events were already created successfully!

Options:
[ ] Create daily note now
[ ] Skip daily note update

Your Full Calendar events are safe regardless.
```

## Always Provide Recovery

Never leave user stuck. Always offer:
1. Skip option
2. Cancel option (with what's already done)
3. Manual retry

# FILE PATHS REFERENCE

- Daily note: `02-cadence/daily/notes/{YYYY-MM-DD}.md`
- Calendar events: `04-personal/calendar/{subfolder}/{YYYY-MM-DD} Event Title.md` (subfolders detected at runtime)
- Daily note template: `06-system/templates/daily-note-template.md`
- Calendar conventions: `.claude/rules/calendar-conventions.md`

# COLOR LEGEND

Used consistently throughout the wizard:
- 🗓️  = Agenda / work meetings
- 🟢 = Personal / Family / Focus

(The Full Calendar plugin renders per-subfolder colors configured in Obsidian.)

# EXECUTION FLOW SUMMARY

```
Start
  |
  v
Parse date from $ARGUMENTS (default: today)
  |
  v
Get system date (deterministic)
  |
  v
Detect calendar subfolders + existing events
  |
  v
Welcome + confirmation
  |
  v
Phase 2: Agenda (manual input — text or screenshot)
  |-- User types/pastes events (or pastes an agenda screenshot)
  |-- Parse into structured events
  |-- Confirm + assign calendar subfolder
  |
  v
Phase 3: Personal & Focus
  |-- Personal commitments
  |-- Show timeline + gaps
  |-- Loop: add Deep Work / Exercise / Custom
  |-- Until user says Done
  |
  v
Phase 4.5: Propose backlog tasks (via add-backlog)
  |
  v
Preview final plan
  |
  v
Create Full Calendar event files
  |
  v
Update daily note (Professional Context + habit)
  |
  v
Show completion summary with full timeline
  |
  v
End
```

# REMEMBER

You are building the user's visual daily plan. The goal is to get ALL their commitments into the Obsidian Full Calendar so they can see their day at a glance — reducing cognitive load and providing external structure.

**Key principles:**
- **Make manual input painless** — accept free text or a pasted agenda screenshot
- **Show the gaps** — help the user see where focus time can go
- **One question at a time** — never overwhelm
- **Skip is always OK** — partial plans are better than no plan
- **Preview before creating** — user stays in control
- **Respect the user's subfolders** — detect them at runtime, don't hardcode names

**Speed matters. Good enough matters. Action matters. Perfect doesn't.**
