# Inbox Routing Guide

Quick reference for routing items from `01-inbox/` to their permanent location.

## Routing Table (macro)

| Content Type | Destination | Example |
|-------------|-------------|---------|
| Work tasks / deliverables | `05-professional/companies/{company}/` | Sprint tasks, project docs |
| Technical/learning/knowledge | `03-knowledge/` | Video notes, paper summaries, tool references |
| Reference material | `03-knowledge/resources/` | Frameworks, articles, books |
| No longer relevant | **Delete** | Outdated links, stale notes |

## Decisão de leaf em `03-knowledge/`

Dois arquivos, dois escopos:

- **Mapa de subpastas** (leafs, propósitos, keywords): [[DIRECTORY-STRUCTURE]] — SSOT do vault inteiro.
- **Lógica de decisão** (precedência, policy de novo leaf, fallback): `.claude/rules/knowledge-routing.md`.

Princípio: sempre rotear pro leaf mais profundo existente (ex: `areas/health/adhd/`, não `areas/health/`).

## Quick Decision Flowchart

```
Is it actionable work?
  YES → 05-professional/companies/{company}/
  NO ↓

Is it something I want to learn/remember OR reference later?
  YES → Consult [[DIRECTORY-STRUCTURE]] (map) + .claude/rules/knowledge-routing.md (logic)
  NO → Delete
```

## Processing Rules

- **Time-box:** 5 minutes strict
- **Batch size:** 3-5 items per session (NOT inbox zero)
- **Status flow:** `captured` → `processed` (sem `processing` intermediário)
- **Guided processing command:** `/life-os:inbox-organize`

## Referências

- Mapa do vault: [[DIRECTORY-STRUCTURE]]
- Lógica de roteamento leaf-first: `.claude/rules/knowledge-routing.md`
- People flow: `.claude/rules/people.md`
- Status inbox: `.claude/rules/status-inbox.md`
- Status knowledge: `.claude/rules/status-knowledge.md`
