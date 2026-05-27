---
type: quick-reference
tags: ["#quick-reference", "#professional", "#filing"]
created: 2025-11-24
---

# Professional Filing Patterns - Where Things Go

**Quick reference for organizing professional content**

---

## Decision Flowchart

```
Professional item captured in 01-inbox/
│
├─> Meeting happened?
│   ├─> General meeting → companies/{company}/meetings/team/yyyy-mm-dd-title.md
│   ├─> 1-on-1 → companies/{company}/meetings/1-on-1s/yyyy-mm-dd-person.md
│   ├─> Leadership → companies/{company}/meetings/leadership/yyyy-mm-dd-title.md
│   └─> External → companies/{company}/meetings/external/yyyy-mm-dd-title.md
│
├─> Architecture decision?
│   └─> companies/{company}/architecture/decisions/adr-nnn-title.md
│
├─> Project update/doc?
│   ├─> Project hub → companies/{company}/projects/{project}/{project}.md
│   ├─> Technical spec → companies/{company}/projects/{project}/technical-specs/spec-name.md
│   └─> Retrospective → companies/{company}/projects/{project}/retrospectives/yyyy-mm-dd.md
│
├─> Team/people related?
│   ├─> Team member context → companies/{company}/people/team-members/person-name.md
│   └─> Org chart → companies/{company}/people/org-chart.md
│
├─> Strategic document?
│   ├─> OKRs → companies/{company}/strategy/okrs/q-yyyy-okrs.md
│   ├─> Roadmap → companies/{company}/strategy/roadmaps/product-roadmap-yyyy.md
│   └─> Vendor → companies/{company}/strategy/vendor-relationships/vendor-name.md
│
├─> Tech stack/architecture?
│   ├─> Tech stack → companies/{company}/architecture/tech-stack.md
│   ├─> Diagram → companies/{company}/architecture/diagrams/diagram-name.png
│   └─> Debt log → companies/{company}/architecture/tech-debt-log.md
│
├─> Cross-company insight?
│   └─> cross-company/topic-name.md
│
└─> CTO role learning?
    └─> cto-resources/{category}/topic-name.md
```

---

## File Naming Patterns

### Meeting Notes
**Pattern**: `yyyy-mm-dd-meeting-title.md`

**Examples**:
```
2025-11-24-team-sync.md
2025-11-24-product-roadmap-review.md
2025-11-24-vendor-kickoff-aws.md
```

**Why**: Chronological sorting, descriptive title

### 1-on-1 Notes
**Pattern**: `yyyy-mm-dd-person-name.md`

**Examples**:
```
2025-11-24-john-smith.md
2025-11-24-maria-santos.md
```

**Why**: Easy to find all 1-on-1s with person, chronological

### Architecture Decision Records (ADRs)
**Pattern**: `adr-nnn-short-decision-title.md`

**Examples**:
```
adr-001-choose-react-framework.md
adr-015-migrate-to-microservices.md
adr-023-adopt-postgresql-database.md
```

**Why**: Sequential numbering, descriptive title, easy reference

### OKRs
**Pattern**: `q#-yyyy-okrs.md`

**Examples**:
```
q1-2025-okrs.md
q4-2024-okrs.md
```

**Why**: Quarter + year identification, consistent naming

### Project Hubs
**Pattern**: `{project-name}.md` (in project folder)

**Examples**:
```
companies/work/projects/project/{{project}}.md
companies/family/projects/project-2/{{project-2}}.md
```

**Why**: Hub file matches project folder name

### Team Member Context
**Pattern**: `person-name.md` (kebab-case)

**Examples**:
```
john-smith.md
maria-santos.md
alex-wong.md
```

**Why**: Alphabetical sorting, easy linking

### Technical Specs
**Pattern**: `descriptive-spec-name.md`

**Examples**:
```
api-authentication-design.md
database-schema-v2.md
llm-integration-architecture.md
```

**Why**: Content-based naming, evergreen

---

## Folder Structure at a Glance

```
05-professional/
├── companies/
│   ├── {company}/
│   │   ├── {Company}.md               # Hub file
│   │   ├── architecture/
│   │   │   ├── decisions/             # ADRs
│   │   │   ├── diagrams/              # Visual docs
│   │   │   └── tech-stack.md          # Tech inventory
│   │   ├── meetings/
│   │   │   ├── 1-on-1s/               # One-on-ones
│   │   │   ├── team/                  # Team meetings
│   │   │   ├── leadership/            # Leadership
│   │   │   └── external/              # External
│   │   ├── people/
│   │   │   ├── team-members/          # Individual contexts
│   │   │   └── org-chart.md           # Team structure
│   │   ├── projects/
│   │   │   └── {project}/
│   │   │       ├── {Project}.md       # Project hub
│   │   │       ├── technical-specs/   # Specs
│   │   │       ├── decisions/         # Project ADRs
│   │   │       └── retrospectives/    # Retros
│   │   └── strategy/
│   │       ├── okrs/                  # Quarterly goals
│   │       ├── roadmaps/              # Product plans
│   │       └── vendor-relationships/  # Vendors
│   │
├── cross-company/                      # Dual-CTO coordination
├── cto-resources/                      # Role knowledge
│   ├── leadership/
│   ├── architecture-patterns/
│   ├── hiring/
│   ├── performance/
│   └── vendor-evaluation/
└── archives/                           # Completed work
    ├── 2024/
    └── 2025/
```

---

## Quick Location Guide

### "Where do I put this?"

**Meeting notes** → `companies/{company}/meetings/{type}/`
**1-on-1 notes** → `companies/{company}/meetings/1-on-1s/`
**Architecture decisions** → `companies/{company}/architecture/decisions/`
**Project docs** → `companies/{company}/projects/{project}/`
**Team context** → `companies/{company}/people/team-members/`
**OKRs** → `companies/{company}/strategy/okrs/`
**Tech stack** → `companies/{company}/architecture/tech-stack.md`
**Diagrams** → `companies/{company}/architecture/diagrams/`
**Retrospectives** → `companies/{company}/projects/{project}/retrospectives/`
**Cross-company** → `cross-company/`
**CTO learning** → `cto-resources/{category}/`
**Old/completed** → `archives/{year}/`

---

## Common Patterns

### Company Hub Location
```
companies/work/{{company}}.md
companies/family/{{company-2}}.md
```

### Project Hub Location
```
companies/{company}/projects/{project}/{Project Name}.md
```

**Example**:
```
companies/work/projects/project/{{project}}.md
```

### Meeting Series
**Recurring meetings use same title**:
```
2025-11-24-weekly-team-sync.md
2025-11-17-weekly-team-sync.md
2025-11-10-weekly-team-sync.md
```

**Why**: Easy to find series, clear pattern

---

## Archiving Pattern

### When to Archive

**Projects**: When `status: completed`
**OKRs**: After retrospective done
**Old meetings**: After 1 year (optional)
**Team members**: When they leave

### Archive Location

```
archives/{year}/{company}/{category}/
```

**Example**:
```
archives/2024/work/projects/old-project/
archives/2024/family/okrs/q1-2024-okrs.md
```

---

## Linking Patterns

### From Daily Note
```markdown
## 🏢 Professional Context

### {{company}}
**Meetings**:
- [ ] [[2025-11-24-team-sync]]
- [ ] [[2025-11-24-john-smith]]
```

### From Company Hub
```markdown
## Active Projects
- [[{{project}}]] - Status
- [[Other Project]] - Status
```

### From Project Hub
```markdown
## Technical Specs
- [[api-authentication-design]]
- [[database-schema-v2]]
```

### From Meeting Note
```markdown
## Related
- [[Previous meeting: 2025-11-17-team-sync]]
- [[Project Hub: {{project}}]]
- [[Team member: john-smith]]
```

---

## ADHD Tips

**Can't remember where to file?**
→ Check this flowchart (top of this doc)

**Too many subfolders?**
→ Use search instead of browsing

**Forgot file naming pattern?**
→ Look at existing files in that folder

**Unsure if cross-company or company-specific?**
→ If affects both companies → cross-company/
→ If affects one company → companies/{company}/

---

*Professional Filing Patterns | Part of 06-system/quick-reference/*
