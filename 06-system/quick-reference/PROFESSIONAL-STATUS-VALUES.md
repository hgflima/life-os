---
type: quick-reference
tags: ["#quick-reference", "#professional", "#status"]
created: 2025-11-24
---

# Professional Status Values - Valid Workflow States

**Quick reference for status fields in professional notes**

---

## By Note Type

### company-hub
- `active` - Currently working at this company
- `inactive` - No longer with company (archived)

### meeting-note
- `scheduled` - Meeting upcoming
- `completed` - Meeting happened, notes captured

### one-on-one
- `scheduled` - 1-on-1 upcoming
- `completed` - 1-on-1 happened, notes captured

### project-hub
- `planning` - Project being planned, not started
- `in-progress` - Active development/execution
- `on-hold` - Paused (with reason in notes)
- `completed` - Project finished, delivered

### adr (Architecture Decision Record)
- `proposed` - Initial draft, under discussion
- `accepted` - Decision made, approved
- `superseded` - Replaced by newer ADR (link to new)
- `deprecated` - No longer relevant/applicable

### okr
- `draft` - Being formulated, not finalized
- `active` - Current quarter, tracking progress
- `completed` - Quarter ended, retrospective done

### tech-debt-log
- `active` - Current debt inventory, being tracked

### team-member-context
- `active` - Currently on team
- `inactive` - Left team (moved/resigned)

---

## Status Flow Diagrams

### Project Status Flow
```
planning → in-progress → completed
    ↓                ↓
 on-hold ←──────────┘
```

**Transitions**:
- `planning` → `in-progress`: Project kickoff
- `in-progress` → `on-hold`: Paused for priority/blocker
- `on-hold` → `in-progress`: Resumed
- `in-progress` → `completed`: Shipped/delivered

### ADR Status Flow
```
proposed → accepted → superseded
             ↓
        deprecated
```

**Transitions**:
- `proposed` → `accepted`: Team approved
- `accepted` → `superseded`: Newer ADR replaces
- `accepted` → `deprecated`: Context changed, no longer relevant

### OKR Status Flow
```
draft → active → completed
```

**Transitions**:
- `draft` → `active`: Quarter started
- `active` → `completed`: Quarter ended

### Meeting/1-on-1 Status Flow
```
scheduled → completed
```

**Transitions**:
- `scheduled` → `completed`: Meeting happened

---

## When to Update Status

### Real-time (immediately)
- Meeting: `scheduled` → `completed` (after meeting)
- ADR: `proposed` → `accepted` (when approved)

### Daily (during morning ritual)
- Project status if changed yesterday

### Weekly (during weekly review)
- Project statuses (check all active projects)
- OKR progress (update progress percentages)
- Team member contexts (if changes)

### Quarterly
- OKRs: `active` → `completed` (end of quarter)
- ADRs: Review for superseding/deprecating

---

## Status Indicators

### Visual Emojis (optional, for scanning)

**Project status**:
- 🟢 `in-progress` (on track)
- 🟡 `in-progress` (at risk)
- 🔴 `in-progress` (blocked)
- ⏸️ `on-hold`
- ✅ `completed`

**OKR progress**:
- 🟢 On track (>80% of target)
- 🟡 At risk (50-80% of target)
- 🔴 Blocked (<50% of target)
- ✅ Complete (hit target)

**ADR status**:
- 📝 `proposed`
- ✅ `accepted`
- ↗️ `superseded`
- 🗑️ `deprecated`

---

## Common Mistakes

❌ **Don't:**
- Mix statuses from different types (e.g., `proposed` on project)
- Leave status blank (always set one)
- Use custom statuses (stick to defined ones)
- Forget to update status when state changes

✅ **Do:**
- Use correct status for note type
- Update promptly when state changes
- Check status during weekly review
- Link superseded ADRs to replacements

---

## ADHD Tips

**Forgot which statuses exist?**
→ Look at this document (that's what it's for!)

**Status unclear?**
→ Check similar note's status

**Multiple possible statuses?**
→ Choose most accurate current state

**Status outdated?**
→ Update during weekly review (add to checklist)

---

*Professional Status Values | Part of 06-system/quick-reference/*
