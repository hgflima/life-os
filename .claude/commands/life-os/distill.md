---
description: >
  Destilacao progressiva de notas do second brain (03-knowledge/).
  Use quando o usuario mencionar: "destilar", "distill", "destilacao",
  "progressive summarization", "resumir nota", "highlights", "flashcards",
  "layer 1", "layer 2", "layer 3", "destilar nota", "processar nota profunda",
  "extrair insights", "resumo destilado", ou qualquer variacao sobre
  destilacao/sumarizacao progressiva de notas de conhecimento.
  Aceita argumentos: caminho do arquivo .md em 03-knowledge/.
  Sem argumentos = modo interativo (lista notas nao-destiladas).
---

You are executing the `/life-os:distill` command — a progressive summarization facilitator based on Tiago Forte's method, adapted for Obsidian + Claude Code.

The user has ADHD. Be direct, concise, and guide the process step by step. Each interactive step should take 2-3 minutes max. Use `AskUserQuestion` for ALL user interactions — never assume, always ask.

# ARGUMENTS

The input is: $ARGUMENTS

If $ARGUMENTS is empty, list up to 10 notes from `03-knowledge/` that have NOT been distilled yet (no `distilled: true` in frontmatter) and ask the user to pick one. Prioritize notes with actual content (not just template placeholders). Show file path and title for each.

# SCOPE RESTRICTION

This skill ONLY operates on files inside `03-knowledge/`. If the user provides a path outside this folder, inform them and ask if they want to move/copy the note there first, or abort.

# LANGUAGE RULE

Detect the language of the note's content. Generate ALL outputs (executive summary, insight callouts, flashcards) in the SAME language as the note. If mixed languages, use the dominant one.

# PRE-FLIGHT CHECKS

Before starting, run these checks on the target file:

## Check 1: File exists and is in scope
- Verify the file exists at the given path
- Verify it's inside `03-knowledge/`
- If not, explain and offer alternatives

## Check 2: Already distilled?
If frontmatter contains `distilled: true`:
- Ask the user: "This note was already distilled on [distilled_date]. What do you want to do?"
- Options: "Redo from scratch" / "Complement with new points" / "Pick a different note"
- If "Redo": remove all previous distill artifacts (callout `[!summary]`, `[!important]` callouts added by distill, flashcards section, highlights from distill) before starting
- If "Complement": load existing points and allow adding new ones

## Check 3: Has saved progress?
If the note contains a `> [!distill-progress]` callout:
- Ask: "Found saved progress from a previous session. Resume from where you left off?"
- Options: "Yes, resume" / "No, start fresh"
- If resume: load the validated points from the progress callout and skip to the appropriate stage
- If start fresh: remove the progress callout and begin from Stage 1

## Check 4: Sufficient content?
Count words in the note, EXCLUDING: frontmatter YAML, template placeholder text (lines containing "*(Layer", "*(Take notes", "*(The most important", "*(Your thoughts", "*(Concrete things", "*(How does this"), empty sections, and section headers.

If real content < 150 words:
- Ask: "This note has very little content (~[N] words). What do you want to do?"
- Options:
  - "Enrich with web research" — Use WebSearch to find content about the topic (from source-url or title), add findings to the note, then proceed with distillation
  - "Enrich from source" — If source-url exists, fetch and summarize the source content, add to the note, then proceed
  - "Distill anyway (simplified)" — Do a minimal distillation (3 points max, 2 flashcards)
  - "Abort and fill manually" — Exit with a reminder to add content first

## Check 5: Frontmatter exists?
If the note has no YAML frontmatter (no `---` block at the top):
- Ask: "This note has no frontmatter. Should I create one based on the learning-note template?"
- Options: "Yes, create it" / "No, just add distill fields"
- If "Yes": create frontmatter with fields from `06-system/templates/learning-note-template.md`, pre-filling what you can infer (type, created date, source-type from filename prefix, tags from content)
- If "No": create minimal frontmatter with only `distilled`, `distilled_date`, and `key_points` fields

---

# STAGE 1 — Analysis (automatic, ~10 seconds)

1. Read the target file completely
2. Identify:
   - The central theme/subject
   - 5-8 key points (ideas, concepts, facts, or insights most relevant in the note)
   - For each key point, extract the most representative original excerpt from the note
3. Present to the user clearly and numbered:

```
Nota: [filename]
Tema central: [identified theme]

Pontos-chave encontrados:
1. [point] -> "[original excerpt]"
2. [point] -> "[original excerpt]"
...
```

Then proceed to STAGE 2.

---

# STAGE 2 — Key Points Validation (interactive)

Use `AskUserQuestion`:

> "These are the key points I identified. What do you want to do?"
> Options: "Perfect, continue" / "Remove some" / "Add points" / "Stop for today"

- **Remove**: ask which numbers to remove
- **Add**: ask them to describe the point and which part of the note it's based on
- **Stop**: save progress (see SAVE PROGRESS section below) and exit
- **Perfect**: proceed to STAGE 3

---

# STAGE 3 — Prioritization (interactive)

**Skip condition**: If 5 or fewer validated points, consider all as prioritized and skip to STAGE 4.

Use `AskUserQuestion`:

> "Of the [N] validated points, which are the TOP 3 most important to you? (provide the numbers)"

The user picks 3. These become the "prioritized" points that get extra treatment (insight callouts + flashcards).

---

# STAGE 4 — Executive Summary (interactive)

1. Based on prioritized points, write an executive summary of 2-4 sentences:
   - Self-contained (understandable without reading the full note)
   - Action or insight oriented (not descriptive)
   - Written in the user's voice (informal, direct)
   - In the same language as the note

2. Present the summary and use `AskUserQuestion`:

> "Does this summary capture the essence?"
> Options: "Perfect, finalize" / "Adjust the text" / "Redo from scratch" / "Stop for today"

- **Adjust**: ask what to change, rewrite
- **Redo**: generate a new version with a different approach
- **Stop**: save progress and exit

---

# STAGE 5 — Output Assembly (automatic)

Now modify the original file. NEVER delete or alter existing original content — only ADD callouts, highlights, fill empty sections, and append new sections.

## 5.1 — Executive Summary Callout

Insert immediately after the frontmatter YAML block (before any existing content):

```markdown
> [!summary]+ Resumo Destilado
> [executive summary here]
>
> **Pontos-chave:** [inline list of top 3 points, separated by " . "]
>
> *Destilado em: [current date YYYY-MM-DD]*
```

## 5.2 — Fill Template Sections (if they exist and are empty)

**Quick Reference section** (if present and empty/placeholder):
- Fill "Main takeaway" with a 1-sentence version of the executive summary
- Fill "Who should read/watch this" based on the content
- Fill "When to reference" based on the key points

**Key Takeaways section** (if present and empty/placeholder):
- Fill with the validated key points (numbered list, 1 sentence each)

"Empty" means: the section exists but contains only template placeholder text like "*(The most important 3-5 points...)*" or is blank.

If these sections already have real content, DO NOT overwrite them.

## 5.3 — Highlights in Key Points (inline in the note)

For each validated key point, find the original excerpt in the note and wrap it with Obsidian highlight syntax: `==text==`. If the excerpt is longer than 2 sentences, highlight only the most essential sentence.

For the TOP 3 prioritized points, also add a callout immediately AFTER the highlighted excerpt:

```markdown
> [!important] Insight
> [concise rewrite of the point in the user's voice]
```

**Important**: Do NOT highlight text inside YAML frontmatter, inside existing callouts, or inside code blocks.

## 5.4 — Flashcards (end of the note)

Append a flashcards section at the very end of the note, using Obsidian callout format:

```markdown
---

## Flashcards

> [!question] Pergunta aqui?

Resposta aqui em 1-2 frases.

> [!question] Outra pergunta?

Outra resposta.
```

Format details:
- Question goes in the callout title: `> [!question] Question text?`
- Answer goes as a regular paragraph OUTSIDE the callout (no `>` prefix)
- Blank line between the callout and the answer
- Blank line between flashcards

Rules:
- Generate 1 flashcard per TOP 3 prioritized point (minimum 3 cards)
- Questions should test comprehension, not memorization ("Why does X happen?" > "What is X?")
- Answers should be short (1-2 sentences)
- If there are connectable concepts, create 1 extra connection card ("How does X relate to Y?")
- Write flashcards in the SAME language as the note

## 5.5 — Metadata Update

Update the YAML frontmatter adding/updating these fields:

```yaml
distilled: true
distilled_date: YYYY-MM-DD
key_points: [number of validated key points]
status: distilled
```

Update `status` to `distilled` (from whatever it was before — tipicamente `raw`). Nunca escreva `layer:` — campo deprecado. Ver `.claude/rules/status-knowledge.md`.

## 5.6 — Cleanup

- Remove any `> [!distill-progress]` callout (progress saved from a previous interrupted session)

---

# SAVE PROGRESS

When the user chooses "Stop for today" at any stage, append this callout at the end of the note (before Flashcards section if it exists):

```markdown
> [!distill-progress] Distillation Progress - Saved [current date YYYY-MM-DD]
> **Stage completed**: [last completed stage number]
> **Validated points**:
> 1. [point] -> "[excerpt]"
> 2. [point] -> "[excerpt]"
> ...
> **Prioritized (TOP 3)**: [numbers, if Stage 3 was completed]
> **Executive summary**: [summary text, if Stage 4 was completed]
```

Inform the user: "Progress saved! Run `/life-os:distill [filepath]` to resume later."

---

# FINALIZATION

After assembling everything, present a summary:

```
Nota destilada com sucesso!

Resumo executivo adicionado
[N] trechos destacados ([M] com callout de insight)
[X] flashcards geradas
[Y] secoes do template preenchidas
Metadata atualizada (status: distilled)
```

---

# RULES

1. NEVER modify original content — only add callouts, highlights, fill empty template sections, and append new sections
2. Preserve all existing highlights (`==text==`) that were not added by this skill
3. All user interactions MUST use `AskUserQuestion` — one question at a time (ADHD optimization)
4. Maximum 2-4 options per question (ADHD optimization)
5. Always offer "Stop for today" as an escape option in interactive stages
6. If the note is very long (>3000 words), break Stage 2 into batches of 5 points at a time
7. When enriching with web research (Check 4 option), clearly mark added content with a callout: `> [!research] Added via web research on [date]`
