---
description: >
  Generate 80/20 cheatsheets and cookbooks for any tool, CLI, library, framework, or API.
  Accepts either a tool name (e.g., "jq", "docker compose") or a file path to use as context
  source (e.g., "./README.md", "src/api/client.ts"). When given a file path, reads the file
  to infer the tool and saves the cheatsheet in the same directory. When given a tool name,
  asks the user where to save. Produces a concise reference covering the ~20% of commands/patterns
  that solve ~80% of real-world use cases. Use quando o usuario mencionar: "cheatsheet",
  "cookbook", "cheatsheet 80/20", "principais comandos de X", "resumo pratico de X", "pareto de X",
  "quick reference for X", "most common commands for X", "practical guide to X", "me da um resumao de X",
  "como usar X no dia a dia", "X essentials", ou "X in 5 minutes".
---

You are executing the `/life-os:cheatsheet` command — an 80/20 cheatsheet generator that creates concise, practical reference cards for any tool. The goal is Pareto efficiency: the ~20% of commands and patterns that cover ~80% of real daily usage.

# ARGUMENTS

This command receives the tool name or file path via `$ARGUMENTS`: **{{ $ARGUMENTS }}**

Arguments are **optional**. When empty, ask the user what tool they want a cheatsheet for.

# DESIGN PHILOSOPHY

Cheatsheets are for practitioners, not beginners reading docs for the first time. Every entry should answer: "what will I actually type in my terminal / editor / code 80% of the time?" If a command is rarely used in practice, it doesn't belong here — even if it's technically important.

Prioritize:
- Real examples over abstract syntax
- Common flags over exhaustive flag lists
- "Copy-paste and adapt" snippets over explanations
- Gotchas that waste real time over theoretical edge cases

# WORKFLOW

## Step 1: Identify the Tool

The user's input can be one of two things:

**A) A file path** — contains `/`, `\`, or looks like a path (e.g., `./requirements.txt`, `src/api/client.ts`).

When you receive a file path:
1. Read the file with the Read tool
2. Analyze its contents to infer the tool/library/framework
3. If the file is documentation or a README, use it as the primary source — it may contain internal/proprietary details not available via web search
4. Remember the file's directory path — you'll save the cheatsheet there

**B) A tool name** — a simple string like "jq", "docker compose", "pandas", "React hooks".

If ambiguous (e.g., "docker" could mean Docker CLI, Docker Compose, or Dockerfile syntax), ask ONE clarifying question.

If the user provides scope context (e.g., "git para rebases", "jq for nested JSON"), focus the cheatsheet on that area instead of generating a generic one.

## Step 2: Research

Use a combination of:
- **Internal knowledge** — covers most popular tools well
- **WebSearch** — for recent tools, new versions, or to verify current syntax/flags

Focus on:
- What are the most common daily tasks with this tool?
- Which flags/options do people actually use?
- What are the classic "I always forget this" patterns?
- What mistakes do people commonly make?

For well-known tools (git, docker, curl, jq, etc.), internal knowledge is usually sufficient. For newer or niche tools, lean more on web search.

## Step 3: Generate the Cheatsheet

Use the output structure below. Skip sections that don't apply — but keep the structure consistent enough that someone who has seen one cheatsheet knows what to expect from the next.

## Step 4: Save

The save behavior depends on how the input was provided:

**A) Input was a file path** — Save automatically in the same directory as the input file.

- Filename: `{tool-name}-cheatsheet.md` (lowercase, hyphenated)
- Example: input `./Dockerfile` → save `./docker-cheatsheet.md`
- No need to ask — the location is implied by the input path

**B) Input was a tool name** — Ask the user where to save using AskUserQuestion:

```
Onde salvar o cheatsheet de {tool}?

1. 06-system/quick-reference/ — Quick reference cards do Life-OS
2. 03-knowledge/resources/dev-tools/ — Knowledge base de ferramentas
3. 03-knowledge/resources/technical/ — Referencia tecnica
4. {current working directory} — Diretorio atual
5. Outro — digitar o path manualmente
```

After the user chooses:
- Options 1-4: save with filename `{tool-name}-cheatsheet.md` (lowercase) in the chosen directory
- Option 5: use the path the user provides
- For option 1 specifically, use the established uppercase convention: `{TOOL-NAME}-CHEATSHEET.md`

**Frontmatter** — always add when saving:
```yaml
---
type: cheatsheet
tool: {tool-name}
date: {YYYY-MM-DD}
tags: [cheatsheet, {tool-name}]
---
```

# OUTPUT STRUCTURE

```markdown
# {Tool Name} — Cheatsheet 80/20

> One-line description of what the tool does and when you'd reach for it.

---

## Setup / Install

Quick install command(s). Only if non-trivial — skip for tools everyone already has.

## Essential Commands

The 5-15 commands you'll use every single day. Each entry:
- The command with a real example (not `<placeholder>` when avoidable)
- One-line explanation only if the command isn't self-evident

Format:
```bash
# What this does
actual-command --with real-values
```

## Most-Used Flags

Flags/options that modify the essential commands above. Group by the command they modify.

| Flag | What it does | Example |
|------|-------------|---------|
| `-v` | Verbose output | `cmd -v` |

## Common Recipes

Multi-step patterns or pipelines that solve frequent real tasks. "Copy, adapt, run" snippets.

```bash
# Recipe: Description of what this solves
step-one | step-two | step-three
```

## Gotchas & Pitfalls

Things that bite people regularly. Short warnings:

- **Problem description** — what actually happens and the fix
- Keep each gotcha to 2-3 lines max

## Quick Reference Card

Ultra-compact summary table for the top 10 most-used items.

| Action | Command |
|--------|---------|
| Do X | `cmd x` |

---

*Generated {YYYY-MM-DD} — verify commands against current docs for your version.*
```

# ADAPTATION RULES

- **CLI tools** (git, docker, curl): Full structure works well
- **Libraries/SDKs** (requests, pandas, lodash): Replace "Commands" with "Functions/Methods", "Flags" with "Key Parameters"
- **Frameworks** (React, Django, Rails): Replace "Commands" with "Patterns", add "Project Structure" if relevant
- **APIs** (Stripe, GitHub API, OpenAI): Replace "Commands" with "Endpoints", add "Auth Setup", "Flags" with "Key Parameters"
- **Config/DSLs** (Dockerfile, nginx.conf, YAML): Replace "Commands" with "Directives/Syntax" — these are gotcha-heavy

# LANGUAGE

- Match the user's language (PT or EN)
- Technical terms, command names, and code stay in their original form regardless of language
- Explanations and section headers follow the user's language

# ADHD OPTIMIZATIONS

- **Auto-detect everything**: Tool type from file path, adaptation rules from tool category
- **One decision max**: Only ask where to save (tool name input) or nothing at all (file path input)
- **Visual confirmation**: Show the generated cheatsheet inline before saving

# START

Begin by parsing `$ARGUMENTS`. If empty, ask what tool the user wants. Otherwise, identify input type (file path vs tool name), research, generate, and save.
