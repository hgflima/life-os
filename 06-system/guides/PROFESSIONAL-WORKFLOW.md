---
type: guide
tags: ["#guide", "#professional", "#workflow"]
created: 2025-11-24
---

# Professional Workflow - Daily & Weekly Rituals

*ADHD-optimized workflows for managing dual-CTO responsibilities*

---

## Quick Reference

**Daily**: +5 min professional context (extends 10-min morning ritual → 15 min total)
**Weekly**: +15 min professional review (extends 30-min weekly review → 45 min total)
**As-needed**: Meeting notes (3 min post-meeting)

---

## Morning Professional Context (5 minutes)

**When**: After your existing 10-min morning ritual (brain dump, Top 3, inbox processing)
**Time**: 5 minutes strict time-box
**Goal**: Load professional context for the day

### The 5-Minute Process

**1. Check which company(ies) today** (30 sec)
- Look at calendar
- Identify: {{company}} day | {{company-2}} day | Mixed day
- Set browser profile accordingly

**2. Load primary company context** (2 min)
- Open company hub: [[{{company}}]] or [[{{company-2}}]]
- Scan "Quick Context" section (30 sec read)
- Review "Top 3 priorities this quarter"
- Check "Active Projects" status

**3. Review today's meetings** (1.5 min)
- Scan calendar for today
- For each meeting:
  - Do I have previous notes? (search meeting title)
  - What was decided last time?
  - What do I need to prepare?

**4. Add professional section to daily note** (1 min)
- Open today's daily note
- Fill in professional context section (see template below)
- Note any morning thoughts/concerns

### Daily Note Professional Section Template

```markdown
## 🏢 Professional Context

### [Company 1]
**Focus today**: [What's the main thing?]
**Meetings**:
- [ ] Meeting 1 @ Time - [[create-note-link]]
- [ ] Meeting 2 @ Time - [[create-note-link]]

### [Company 2]
**Focus today**: [What's the main thing?]
**Meetings**:
- [ ] Meeting 1 @ Time - [[create-note-link]]
```

**ADHD Tip**: Set 5-min timer. When it goes off, STOP. This is context loading, not deep planning.

---

## Throughout the Day

### Before Each Meeting (2 minutes)

**Don't skip this.** 2 minutes of prep = 30 minutes of productive meeting.

**Process**:
1. **Find previous meeting note** (30 sec)
   - Search meeting title in vault
   - If recurring: What was discussed last time?
   - If first meeting: Check attendees' context files

2. **Review agenda or set one** (1 min)
   - What's this meeting about?
   - What do I need to get out of it?
   - Any decisions needed?

3. **Create meeting note from template** (30 sec)
   - Copy template
   - Fill in basics (attendees, date, agenda)
   - Have it ready to capture notes

### During Meeting (Real-time capture)

**Use meeting note template.** Capture in three sections:

**Notes**: Chronological capture (don't organize yet)
- Topic discussed
- Key points
- Decisions made
- Questions raised

**Don't**:
- Write full sentences (bullet points only)
- Organize while capturing (do post-meeting)
- Try to be perfect (good enough > complete)

### After Meeting (3 minutes - CRITICAL)

**This is where meetings become valuable.** Time-box to 3 minutes.

**Process**:
1. **Extract action items** (1 min)
   - My actions → Task manager + daily note
   - Their actions → Document in meeting note
   - Add @due-dates to all actions

2. **Update related docs** (1 min)
   - Project affected? Update [[Project Hub]]
   - Team member context? Update [[Team Member]]
   - Company strategy? Update [[Company Hub]]

3. **Schedule follow-up** (1 min)
   - Next meeting when?
   - Topics to cover next time?
   - Who needs to be informed?

**ADHD Tip**: Do this IMMEDIATELY after meeting. If you wait 1 hour, it takes 30 minutes. If you wait 1 day, the context is gone.

---

## Context Switching Between Companies

**See**: [[CONTEXT-SWITCHING-PROTOCOL]] for detailed process

**Quick version** (5 min):
1. Close current company loops (2 min)
   - Save WIP
   - Capture open thoughts to company hub
   - Move actions to task manager

2. Load new company context (3 min)
   - Open company hub
   - Scan "Quick Context"
   - Review today's priorities
   - Switch browser profile
   - Load relevant projects

**Physical triggers help**:
- Different browser profiles ({{company}} | {{company-2}})
- Different workspace if possible
- Calendar color-coding (Blue | Green)

---

## Weekly Professional Review (15 minutes)

**When**: Part of your weekly review (Friday afternoon or Sunday evening)
**Time**: 15 minutes added to existing 30-min review = 45 min total
**Goal**: Week-in-review + plan next week

### The 15-Minute Process

**For each company (7 min each)**:

**1. Review week's meetings** (3 min)
- Scan meeting notes from past week
- What patterns emerged?
- Any follow-ups missed?
- Capture insights

**2. Update company hub** (2 min)
- Add to "Recent Updates" section
- Update project statuses
- Note wins and blockers

**3. Check OKR progress** (1 min)
- Are we on track?
- Any KRs at risk?
- Adjustments needed?

**4. Plan next week** (1 min)
- Top 3 professional priorities
- Key meetings to prepare
- Decisions to make

**Dual-CTO balance check** (1 min):
- Time allocation: Was it balanced?
- Context switching: How many times? How did it feel?
- Adjustments needed for next week?

### Weekly Review Template Addition

Add to your weekly review template:

```markdown
## 🏢 Professional Review (15 min)

### [Company 1] (7 min)
**This week's wins**:
-
-

**Challenges/blockers**:
-

**Next week's focus**:
-
-

**OKR progress**: [[Q-YYYY-OKRs]]
- Objective 1: 🟢 🟡 🔴
- Objective 2: 🟢 🟡 🔴

### [Company 2] (7 min)
**This week's wins**:
-

**Challenges/blockers**:
-

**Next week's focus**:
-

**OKR progress**: [[Q-YYYY-OKRs]]
- Objective 1: 🟢 🟡 🔴
- Objective 2: 🟢 🟡 🔴

### Dual-CTO Balance (1 min)
**Time allocation this week**:
- [Company 1]: ~XX hours
- [Company 2]: ~XX hours

**Context switching quality**: 🟢 Good | 🟡 Challenging | 🔴 Struggled

**Adjustments for next week**:
-
```

---

## Decision Flowchart: Where Does This Professional Item Go?

```
Professional item captured
│
├─> Meeting happened?
│   └─> Create meeting note: companies/{company}/meetings/{type}/yyyy-mm-dd-title.md
│       └─> Link from daily note
│
├─> Architecture decision?
│   └─> Create ADR: companies/{company}/architecture/decisions/adr-nnn-title.md
│       └─> Update company hub and project hub
│
├─> Project update?
│   └─> Update project hub: companies/{company}/projects/{project}/{project}.md
│       └─> Add to "Recent Updates" section
│
├─> 1-on-1 happened?
│   └─> Create 1-on-1 note: companies/{company}/meetings/1-on-1s/yyyy-mm-dd-person.md
│       └─> Update team member context
│
├─> Strategic document?
│   └─> File in: companies/{company}/strategy/{okrs|roadmaps|vendor-relationships}/
│       └─> Link from company hub
│
├─> Cross-company insight?
│   └─> File in: cross-company/
│       └─> Link from both company hubs
│
└─> CTO role learning?
    └─> File in: cto-resources/{category}/
        └─> Add to knowledge base
```

---

## Common Workflows

### Creating a New Project

1. Create project hub from template
2. Link from company hub "Active Projects"
3. Create project folders (technical-specs, decisions, retrospectives)
4. Add project to relevant team members' contexts
5. Create initial project plan/spec
6. Set up recurring project meetings

### Documenting an Architecture Decision

1. Create ADR from template (use next number in sequence)
2. Fill in: Context, Options, Decision, Consequences
3. Get decision maker sign-off (update Deciders field)
4. Update ADR status: Proposed → Accepted
5. Link from company hub "Recent decisions"
6. Link from project hub if project-specific
7. Update tech stack doc if relevant

### Onboarding a New Team Member

1. Create team member context file from template
2. Add to org chart
3. Schedule initial 1-on-1
4. Add to relevant project hubs
5. Document communication preferences
6. Set recurring 1-on-1 calendar event
7. Link from company hub "Team Structure"

### Starting a New Quarter

1. Create OKR document for new quarter
2. Review previous quarter OKRs (retrospective section)
3. Draft new objectives with team
4. Set measurable key results
5. Link from company hub
6. Set weekly OKR review reminder
7. Add to weekly review template

---

## Integration with Personal Life-OS

**Your professional system extends (not replaces) your personal system:**

**Daily notes bridge both**:
- Personal sections (morning intention, brain dump, wins, reflection)
- Professional sections (company context, meetings, work focus)
- Both tracked in same daily rhythm

**Weekly reviews bridge both**:
- Personal review (30 min) - existing
- Professional review (15 min) - new addition
- Total: 45 minutes of strategic reflection

**Inbox processing integrates**:
- Work items still go through 01-inbox/
- Decision flowchart adds professional branch
- Still 5-min time-box, just different destination

**Calendar is unified**:
- Personal and professional on same calendar
- Color-coded by company
- Calendar reminders work for both

---

## Time Management Tips

### Daily Time Allocation

**Recommended splits**:
- {{company}}: 50% (20 hours/week)
- {{company-2}}: 50% (20 hours/week)
- Adjust based on needs, track in weekly review

**Batching strategies**:
- Full days per company (minimize daily switching)
- Deep work mornings, meetings afternoons
- One company AM, other company PM (if must split days)

### Protecting Deep Work

**Time-blocking patterns**:
- Monday AM: {{company}} deep work
- Tuesday AM: {{company-2}} deep work
- Afternoons: Flexible for meetings
- Friday AM: Architecture/strategic work

**Calendar defense**:
- Block deep work time as "Focus Time"
- Decline meetings during blocked time
- Propose alternative times
- Batch similar meetings

---

## Troubleshooting

### "Professional workflow taking too long"
**Solution**: You're over-engineering. Stick to time-boxes:
- Morning context: 5 min (not 15 min)
- Post-meeting: 3 min (not 15 min)
- Weekly review: 15 min (not 1 hour)

### "Can't remember which company context"
**Solution**: Physical and visual triggers:
- Browser profiles with company colors
- Calendar color-coding
- Company hub always open in tab
- Different physical workspace if possible

### "Meeting notes piling up unprocessed"
**Solution**: 3-min post-meeting rule:
- Set 3-min timer after every meeting
- Extract actions immediately
- Update hubs while context fresh
- Skip this = context lost forever

### "Context switching is exhausting"
**Solution**: Minimize switches:
- Batch full days per company
- Close all loops before switching
- Use 5-min switching ritual (see [[CONTEXT-SWITCHING-PROTOCOL]])
- Track switching quality in weekly review

### "Professional system feels separate from Life-OS"
**Solution**: Integration points:
- Daily notes include both personal + professional
- Weekly review covers both domains
- Same inbox processing workflow
- Calendar unified with color-coding
- Professional wins count in daily wins section

---

## Success Metrics

**You know it's working when**:
- ✅ Morning context loading takes 5 min (no more)
- ✅ Can answer "What's happening at [company]?" in 30 seconds
- ✅ Meeting notes capture all actions in 3 min
- ✅ Weekly review professional section takes 15 min
- ✅ Professional system feels integrated (not separate burden)
- ✅ Context switching takes 5 min (not 20 min)
- ✅ No meetings leave without documented actions
- ✅ Company hubs stay updated (not outdated by weeks)

**It's NOT working if**:
- ❌ Professional workflow takes >20 min daily
- ❌ Can't remember company context
- ❌ Meeting notes pile up unprocessed
- ❌ Weekly review takes >1 hour
- ❌ Feels like maintaining two separate systems
- ❌ Context switching causes anxiety/confusion
- ❌ Actions fall through cracks
- ❌ Company hubs outdated/unused

**Fix**: Simplify. Return to time-boxes. Cut what doesn't serve you.

---

## Related

- [[CONTEXT-SWITCHING-PROTOCOL]] - Detailed company switching process
- [[MEETING-WORKFLOWS]] - Meeting efficiency patterns
- [[DAILY-RITUAL]] - Your existing morning/evening rituals
- [[PROCESSING-RULES]] - Inbox processing decision flowchart

---

*Professional Workflow Guide | Part of Life-OS Professional Domain | ADHD-Optimized*
