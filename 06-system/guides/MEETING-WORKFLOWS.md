---
type: guide
tags: ["#guide", "#professional", "#meetings"]
created: 2025-11-24
---

# Meeting Workflows - Efficiency Patterns

*ADHD-optimized meeting capture and follow-up*

---

## The 2-3-2 Pattern

**2 min before** → Prep
**During** → Capture
**3 min after** → Process
**2 hours later** → Follow-up check

Total overhead: 7 minutes per meeting (worth it!)

---

## Before Meeting (2 minutes)

### For Recurring Meetings
1. Find previous meeting note (search title)
2. Review action items from last time
3. Check what was discussed
4. Prepare 2-3 agenda items

### For New Meetings
1. Check attendees (do I have context files?)
2. Understand meeting purpose
3. What do I need from this meeting?
4. Prepare 2-3 questions

### Create Meeting Note
- Copy template to: `companies/{company}/meetings/{type}/yyyy-mm-dd-title.md`
- Fill in: date, attendees, agenda
- Have ready for live capture

---

## During Meeting (Live Capture)

### What to Capture
**DO capture**:
- Key points discussed
- Decisions made
- Action items (who/what/when)
- Questions raised
- Important context

**DON'T capture**:
- Full transcripts
- Obvious things everyone knows
- Off-topic side conversations

### Capture Pattern
```markdown
## Notes

### Topic 1: Project Status
- Current state: X
- Blocker: Y
- **Decision**: Move forward with Z
- **Action**: @john will do X by Friday

### Topic 2: Budget Review
- Q4 spend: $XXk
- Concern: Running over on infra
- **Action**: @me review and present options next week
```

### ADHD Tips
- Bullet points only (no sentences)
- Bold decisions and actions (easy to scan)
- Use @mentions for people
- Add @dates for deadlines
- Don't organize while capturing (do after)

---

## After Meeting (3 minutes - CRITICAL)

**Set 3-min timer. Do this immediately.**

### Extract Actions (1 min)
**My actions**:
- Move to task manager with @due-date
- Add to today's daily note
- Set calendar reminder if time-sensitive

**Their actions**:
- Document in meeting note
- Add to their team-member context file (if relevant)
- Set follow-up reminder for due date

### Update Related Docs (1 min)
**Ask**: What other docs need this info?
- Project hub status update?
- Company hub recent updates?
- Team member context?
- Architecture decision initiated?

**Update those 1-2 docs now** (not later!)

### Schedule Follow-up (1 min)
- Next meeting when? (add to note)
- Topics to cover? (add to note)
- Who needs summary? (send quick message)

**ADHD Critical**: Do this NOW. Waiting 1 hour = takes 30 min. Waiting 1 day = context lost forever.

---

## Meeting Types & Patterns

### 1-on-1s (Use dedicated template)
**Before**: Review previous 1-on-1, check their context file
**During**: Their updates → My feedback → Actions
**After**: Update team-member context, note career development

**Cadence tracking**: Last meeting date → Next meeting date

### Team Meetings
**Before**: Review team status, check project hubs
**During**: Round-robin updates, blockers, decisions
**After**: Distribute actions, update project hubs

### Leadership/Strategy
**Before**: Review company OKRs, recent decisions
**During**: Strategic discussions, prioritization, alignment
**After**: Document decisions, update roadmaps, communicate

### External/Vendor
**Before**: Review vendor relationship context
**During**: Business discussion, requirements, agreements
**After**: Update vendor relationship doc, log commitments

---

## Calendar Management

### Time-Blocking Strategy
**Deep work blocks**: Mornings (no meetings)
- 9am-12pm: Protected for architecture/coding/strategy
- Mark as "Focus Time" on calendar

**Meeting blocks**: Afternoons
- 1pm-5pm: Available for meetings
- Batch similar meetings together

**Cross-company coordination**:
- {{company}} meetings: Blue on calendar
- {{company-2}} meetings: Green on calendar
- Quick visual: which company day is this?

### Declining Meetings
**When to decline**:
- During deep work time
- Agenda unclear
- Can be email/async
- Not relevant to my role

**How to decline**:
```
Thanks for the invite! To help me prioritize:
- What's the goal of this meeting?
- Is there a decision I need to make?
- Can this be handled async?

If sync is needed, I have availability [times].
```

### Meeting Preparation Time
**Block 30 min before important meetings**:
- Review context
- Prepare materials
- Get into right headspace
- Load relevant docs

---

## Templates Quick Reference

**Meeting note**: `templates/professional/meeting-note-template.md`
**1-on-1**: `templates/professional/one-on-one-template.md`

**File naming**:
- General: `yyyy-mm-dd-meeting-title.md`
- 1-on-1: `yyyy-mm-dd-person-name.md`
- Recurring: Same title each time (easier to find series)

---

## Common Pitfalls

❌ **"I'll process meeting notes later"**
→ Later never comes. 3-min post-meeting ritual non-negotiable.

❌ **"Meeting notes are walls of text"**
→ Bullet points only. Bold decisions/actions. Scan in 30 seconds.

❌ **"I forget to review previous meeting"**
→ Add to calendar: 2 min before meeting block

❌ **"Too many meetings, can't keep up"**
→ Audit meetings. Decline low-value. Batch by company.

❌ **"Actions fall through cracks"**
→ Task manager integration. Move actions immediately.

---

## Success Metrics

**Working**:
- ✅ Every meeting has documented actions
- ✅ Previous meeting notes reviewed before recurring
- ✅ Actions moved to task system within 3 min
- ✅ Can find meeting context in 30 seconds
- ✅ Team knows what was decided

**Not working**:
- ❌ Meeting notes pile up unprocessed
- ❌ Repeating same discussions
- ❌ Forgotten actions
- ❌ "What did we decide last time?"
- ❌ No one knows next steps

**Fix**: Return to 2-3-2 pattern. Set timers.

---

*Meeting Workflows | Part of Professional System | ADHD-Optimized*
