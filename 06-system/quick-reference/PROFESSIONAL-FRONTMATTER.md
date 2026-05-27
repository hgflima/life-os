---
type: quick-reference
tags: ["#quick-reference", "#professional", "#frontmatter"]
created: 2025-11-24
---

# Professional Frontmatter - Metadata Standards

**Quick reference for frontmatter fields in professional notes**

---

## Note Types

### company-hub
```yaml
---
type: company-hub
company: [work | family]
cto-start-date: YYYY-MM-DD
tags: ["#professional", "#company", "#cto"]
status: active
updated: YYYY-MM-DD
---
```

### meeting-note
```yaml
---
type: meeting-note
company: [work | family]
meeting-type: [1-on-1 | team | leadership | external]
attendees: [names]
date: YYYY-MM-DD
tags: ["#meeting", "#company"]
status: completed
duration-min: XX
---
```

### one-on-one
```yaml
---
type: one-on-one
company: [work | family]
person: [name]
date: YYYY-MM-DD
tags: ["#1-on-1", "#company", "#person"]
status: completed
---
```

### project-hub
```yaml
---
type: project-hub
company: [work | family]
project: [project-name]
start-date: YYYY-MM-DD
status: [planning | in-progress | on-hold | completed]
tags: ["#project", "#company"]
updated: YYYY-MM-DD
priority: [P0 | P1 | P2]
---
```

### adr (Architecture Decision Record)
```yaml
---
type: adr
company: [work | family]
project: [project-name]
adr-number: NNN
date: YYYY-MM-DD
status: [proposed | accepted | superseded | deprecated]
tags: ["#adr", "#company", "#architecture"]
superseded-by: [adr-number if applicable]
---
```

### okr
```yaml
---
type: okr
company: [work | family]
quarter: [Q1 | Q2 | Q3 | Q4]
year: YYYY
date: YYYY-MM-DD
status: [draft | active | completed]
tags: ["#okr", "#company", "#quarter"]
---
```

### tech-debt-log
```yaml
---
type: tech-debt-log
company: [work | family]
created: YYYY-MM-DD
status: active
tags: ["#tech-debt", "#company", "#engineering"]
---
```

### team-member-context
```yaml
---
type: team-member-context
company: [work | family]
person: [name]
role: [title]
start-date: YYYY-MM-DD
tags: ["#team", "#company", "#person"]
status: active
updated: YYYY-MM-DD
---
```

### tech-stack
```yaml
---
type: tech-stack
company: [work | family]
project: [optional: if project-specific]
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: ["#tech-stack", "#company", "#architecture"]
---
```

---

## Field Definitions

### Required Fields

**type**: Note classification (see types above)
**company**: Which company (work | family)
**date** or **created**: When note was created (YYYY-MM-DD)
**tags**: Array of tags for searchability

### Common Optional Fields

**status**: Current state (see STATUS-VALUES.md)
**updated**: Last modification date
**priority**: Urgency level (P0, P1, P2, P3)
**project**: Related project name
**person**: Related team member
**meeting-type**: Type of meeting
**attendees**: Meeting participants
**quarter**: OKR quarter (Q1-Q4)
**year**: Year for time-based docs
**adr-number**: Sequential ADR identifier
**superseded-by**: Links to newer ADR

---

## Company Values

**Always use lowercase**:
- `work` (not {{company}})
- `family` (not {{company-2}})

**Why**: Consistency in searches, links, queries

---

## Tag Patterns

### Company Tags
- `#professional` - All work notes
- `#work` or `#family` - Company-specific
- `#company` - General company tag

### Content Tags
- `#meeting` - Meeting notes
- `#1-on-1` - One-on-one meetings
- `#project` - Project documentation
- `#adr` - Architecture decisions
- `#okr` - Objectives and key results
- `#architecture` - Architecture docs
- `#engineering` - Engineering content
- `#team` - Team-related
- `#tech-debt` - Technical debt
- `#tech-stack` - Technology documentation
- `#cto` - CTO-specific content

### Person/Project Tags
- `#person-name` - Individual (e.g., #john-smith)
- `#project-name` - Project (e.g., #my-project)

**Pattern**: Lowercase, hyphenated, descriptive

---

## Quick Examples

**Meeting note**:
```yaml
---
type: meeting-note
company: work
meeting-type: team
attendees: ["John", "Mary", "Bob"]
date: 2025-11-24
tags: ["#meeting", "#work", "#team"]
status: completed
duration-min: 60
---
```

**ADR**:
```yaml
---
type: adr
company: family
project: project-2
adr-number: 015
date: 2025-11-24
status: accepted
tags: ["#adr", "#family", "#architecture", "#project-2"]
---
```

**1-on-1**:
```yaml
---
type: one-on-one
company: work
person: john-smith
date: 2025-11-24
tags: ["#1-on-1", "#work", "#john-smith"]
status: completed
---
```

---

## ADHD Tips

**Can't remember fields?**
→ Copy from template (templates/professional/)

**Overthinking metadata?**
→ Required fields only. Add optional later.

**Wrong company value?**
→ Search/replace: company: Work → company: work

---

*Professional Frontmatter | Part of 06-system/quick-reference/*
