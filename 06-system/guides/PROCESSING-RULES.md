---
type: guide
tags:
  - "#guide"
  - "#knowledge"
  - "#processing"
  - "#basb"
created: 2025-11-21
---

# Processing Rules - Knowledge Consolidation Workflow

*Turn daily captures into structured knowledge using BASB/PARA + CODE method*

---

## System Structure: Work vs Knowledge

**Important distinction in Life-OS:**

**`05-professional/`** = Your work
- {{project}}, {{project-2}}, meetings, work documents
- Organize however works for your CTO roles
- **Not part of PARA system**

**`03-knowledge/`** = Your Second Brain (BASB/PARA)
- Personal learning, insights, ideas
- Strict PARA organization
- **This is where knowledge consolidation happens**

**When processing inbox:** Work stuff → 05-professional, Personal knowledge → 03-knowledge

---

## The BASB Philosophy

**Building a Second Brain (BASB)** is about creating an external system to:
- Capture what resonates with you
- Organize for actionability (not reference)
- Distill to essence
- Express your unique insights

**Key principle**: Your knowledge system should help you **create outputs**, not just store information.

---

## PARA Structure in 03-knowledge/

### **Areas** (03-knowledge/areas/)
- **Definition**: Long-term interests you maintain
- **Your areas**:
  - `learning/` - Books, videos, articles, courses
  - `personal-dev/` - ADHD strategies, productivity, self-improvement
  - `ideas/` - Product ideas, blog posts, creative thinking
- **Review**: Monthly

### **Resources** (03-knowledge/resources/)
- **Definition**: Reference material you might need someday
- **Your resources**:
  - `frameworks/` - BASB, GTD, Zettelkasten guides
  - `articles/` - Saved articles
  - `books/` - Book summaries
- **Review**: Rarely (only when needed)

### **Archives** (03-knowledge/archives/)
- **Definition**: Completed or inactive items
- **Examples**: Finished courses, old ideas, deprecated frameworks
- **Review**: Never (unless resurrecting)

---

## The CODE Method

### **C**apture
**Where**: `01-inbox/` folder (separate files for each item)
**What**: Anything that resonates - ideas, quotes, insights, tasks, links
**How**: Zero friction - create new item using template, don't organize yet

### **O**rganize
**When**: Morning ritual (5 min processing step)
**What**: Move captures from inbox to appropriate location
**How**: Use decision flowchart (below)

### **D**istill
**When**: During organization OR when reviewing notes
**What**: Extract essence - bold key points, highlight insights
**How**: Progressive summarization (layers 1-4)

### **E**xpress
**When**: Weekly or when inspiration hits
**What**: Create something with your knowledge - blog post, decision, presentation
**How**: Synthesis of multiple notes into output

---

## Morning Processing Workflow (5 Minutes)

**Context**: This extends your morning ritual from 5 min to 10 min.

**When**: After setting intention, brain dump, and Top 3 priorities

**Time**: 5 minutes (strict time-box)

**Goal**: Process 3-5 items from `01-inbox/` folder

### The 5-Minute Process:

**1. Open 01-inbox folder** (30 sec)
   - Navigate to `01-inbox/` in file explorer or Obsidian
   - Filter/sort by `status: captured` (unprocessed items)
   - Or just scan for files you haven't processed yet

**2. Pick 3-5 items to process** (30 sec)
   - Choose items that:
     - ✅ Still feel relevant
     - ✅ Have clear action/home
     - ✅ Are quick to categorize
   - Skip items that need deep thinking (save for weekly review)

**3. Process each item** (3 min - ~40 sec per item)
   - Open the item file
   - Use decision flowchart (below)
   - Move content to appropriate location OR delete entire file
   - If keeping file: Update `status: processed` in frontmatter

**4. Clean up** (1 min)
   - Mark processed items: Change `status: captured` → `status: processed`
   - Delete processed files (or archive if you want to keep record)
   - Items marked `status: processing` wait for weekly review

**ADHD Critical**: Set 5-minute timer. When it goes off, STOP. Unprocessed items will wait for tomorrow or weekly review.

---

## Decision Flowchart: Where Does This Go?

```
┌──────────────────────────┐
│ Item from 01-inbox/     │
└──────────────┬───────────┘
               │
               ▼
       ┌───────────────┐
       │ Is this       │
       │ WORK-RELATED? │
       └───┬───────┬───┘
           │       │
          YES      NO
           │       │
           ▼       ▼
    ┌──────────┐  ┌───────────────┐
    │ Work item │  │ Is this a     │
    │ → See     │  │ TASK?         │
    │ Professional│ │               │
    │ Items     │  └───┬───────┬───┘
    │ section   │      │       │
    │ below     │     YES      NO
    └───────────┘      │       │
                       ▼       ▼
               ┌──────────┐  ┌─────────────────┐
               │ Personal  │  │ Is this LEARNING│
               │ task?     │  │ from source?    │
               │ → tool    │  │ (book/video/    │
               └───────────┘  │ article)        │
                              │                 │
                              └────┬───────┬────┘
                                   │       │
                                  YES      NO
                        │       │
                        ▼       ▼
               ┌────────────┐ ┌──────────────┐
               │ Create/    │ │ Is this an   │
               │ Update     │ │ INSIGHT or   │
               │ learning   │ │ ORIGINAL IDEA│
               │ note       │ │              │
               │            │ └──┬───────┬───┘
               │ Location:  │    │       │
               │ 03-know/   │   YES      NO
               │ areas/     │    │       │
               │ learning/  │    ▼       ▼
               └────────────┘ ┌─────────────┐ ┌────────────┐
                              │ Does it fit │ │ Is this    │
                              │ these?      │ │ ADHD or    │
                              │             │ │ PRODUCTIVITY│
                              │ • Product   │ │            │
                              │   idea      │ └─┬─────┬────┘
                              │ • Blog      │   │     │
                              │   concept   │  YES    NO
                              │ • Creative  │   │     │
                              │   thinking  │   ▼     ▼
                              │             │ ┌──────────┐
                              └──┬───────┬──┘ │ Location:│
                                 │       │    │ 03-know/ │
                                YES      NO   │ areas/   │
                                 │       │    │ personal-│
                                 ▼       ▼    │ dev/     │
                         ┌────────────┐ ┌─────┴───────┐
                         │ Location:  │ │ Is it a     │
                         │ 03-know/   │ │ REFERENCE?  │
                         │ areas/     │ │             │
                         │ ideas/     │ └──┬───────┬──┘
                         └────────────┘    │       │
                                          YES      NO
                                           │       │
                                           ▼       ▼
                                   ┌────────────┐ ┌──────────┐
                                   │ 03-know/   │ │ DELETE   │
                                   │ resources/ │ │ (no      │
                                   │ frameworks/│ │ longer   │
                                   │ articles/  │ │ relevant)│
                                   │ books/     │ └──────────┘
                                   └────────────┘
```

### Quick Decision Guide:

**Work-related** → `05-professional/` - See "Professional Items" section below for detailed routing
**Personal tasks** → Project management tool
**Learning from source** → `03-knowledge/areas/learning/` (create/update learning note)
**Original insight/idea** → Check subcategories:
  - Product/blog/creative → `03-knowledge/areas/ideas/`
  - ADHD/productivity → `03-knowledge/areas/personal-dev/`
**Reference material** → `03-knowledge/resources/`
**No longer relevant** → Delete

---

## Professional Items: Detailed Routing

**When you have work-related items**, use this detailed guide to route them to the correct location in `05-professional/`.

**Quick principle**: Company-first organization. Ask "Which company?" then "What type of work item?"

### Work Item Decision Flowchart

```
┌─────────────────────────┐
│ Work/Professional Item  │
└──────────┬──────────────┘
           │
           ▼
   ┌───────────────┐
   │ Which company?│
   │ • {{company}} │
   │ • {{company-2}}│
   │ • Both        │
   └───────┬───────┘
           │
           ▼
   ┌───────────────────────────────────────┐
   │ What type of work item?               │
   │                                       │
   │ 1. Meeting notes/prep                 │
   │    → companies/{company}/meetings/    │
   │                                       │
   │ 2. Architecture decision              │
   │    → companies/{company}/architecture/│
   │                                       │
   │ 3. Project doc/update                 │
   │    → companies/{company}/projects/    │
   │                                       │
   │ 4. Team/people info                   │
   │    → companies/{company}/people/      │
   │                                       │
   │ 5. Strategic planning (OKRs/roadmap)  │
   │    → companies/{company}/strategy/    │
   │                                       │
   │ 6. CTO role learning (not company-    │
   │    specific)                          │
   │    → cto-resources/                   │
   │                                       │
   │ 7. Cross-company insight              │
   │    → cross-company/                   │
   └───────────────────────────────────────┘
```

### Specific Routing Examples

#### 1. Meeting-Related Items

**You captured**: "Prep questions for 1-on-1 with John tomorrow"

**Routing**:
- **Company**: {{company}} (John works at {{company}})
- **Type**: 1-on-1 meeting prep
- **Location**: `companies/work/meetings/1-on-1s/`
- **Action**:
  1. Create meeting note from template: `yyyy-mm-dd-john-smith.md`
  2. Add prep questions to "Agenda" section
  3. Move from inbox
- **Time**: ~1 minute

**You captured**: "Team sync notes - discussed new API design, John will handle auth, Maria will do frontend"

**Routing**:
- **Company**: {{company-2}} (team sync at {{company-2}})
- **Type**: Team meeting notes
- **Location**: `companies/family/meetings/team/`
- **Action**:
  1. Create meeting note: `yyyy-mm-dd-team-sync.md`
  2. Add notes to "Notes" section
  3. Extract action items (John: auth, Maria: frontend)
  4. Move from inbox
- **Time**: ~2 minutes

#### 2. Architecture Decisions

**You captured**: "We should migrate from PostgreSQL to DynamoDB for better scaling. Need to discuss tradeoffs."

**Routing**:
- **Company**: {{company}} ({{company}}'s architecture)
- **Type**: Architecture decision
- **Location**: `companies/work/architecture/decisions/`
- **Action**:
  1. Create ADR from template: `adr-NNN-migrate-to-dynamodb.md`
  2. Fill in context and options
  3. Mark status as "proposed" (needs discussion)
  4. Link from company hub
  5. Move from inbox
- **Time**: ~3 minutes (or flag for deeper thinking in weekly review)

#### 3. Project Documentation

**You captured**: "{{project}} project - need to document the RAG implementation approach before dev starts"

**Routing**:
- **Company**: {{company}} ({{project}} is {{company}} project)
- **Type**: Technical spec for project
- **Location**: `companies/work/projects/project/technical-specs/`
- **Action**:
  1. Create spec doc: `rag-implementation-approach.md`
  2. Add outline or full spec
  3. Link from project hub
  4. Move from inbox
- **Time**: ~2 minutes (outline), or flag for deep work

**You captured**: "Update {{project}} project status - Phase 1 completed, starting Phase 2 next week"

**Routing**:
- **Company**: {{company}}
- **Type**: Project hub update
- **Location**: `companies/work/projects/project/{{project}}.md`
- **Action**:
  1. Open project hub
  2. Update status, timeline, current phase
  3. Note completion of Phase 1 in updates
  4. Delete from inbox
- **Time**: ~1 minute

#### 4. Team/People Information

**You captured**: "John mentioned he wants to learn more about system design - add to development goals"

**Routing**:
- **Company**: {{company}} (John is at {{company}})
- **Type**: Team member development info
- **Location**: `companies/work/people/team-members/john-smith.md`
- **Action**:
  1. Open John's team member context file
  2. Add to "Development Goals" or "Growth Areas"
  3. Note for next 1-on-1
  4. Delete from inbox
- **Time**: ~30 seconds

#### 5. Strategic Planning

**You captured**: "Q1 OKR idea: Reduce API latency by 50%, migrate 3 services to microservices, ship new dashboard"

**Routing**:
- **Company**: {{company-2}} ({{company-2}}'s OKRs)
- **Type**: OKR planning
- **Location**: `companies/family/strategy/okrs/`
- **Action**:
  1. Open draft OKR doc: `q1-2025-okrs.md`
  2. Add objectives and key results
  3. Mark status as "draft" (not finalized)
  4. Move from inbox
- **Time**: ~2 minutes

#### 6. CTO Role Learning (Non-Company-Specific)

**You captured**: "Great leadership framework from HBR article - 1-on-1s should focus on growth not status updates"

**Routing**:
- **Company**: N/A (general CTO learning)
- **Type**: Leadership framework
- **Location**: `cto-resources/leadership/`
- **Action**:
  1. Create note: `one-on-one-growth-focus-framework.md`
  2. Add article link, key insights
  3. Tag: #leadership #1-on-1 #cto
  4. Move from inbox
- **Time**: ~2 minutes

#### 7. Cross-Company Insights

**You captured**: "Noticed I'm more productive at {{company}} on Mondays and {{company-2}} on Wednesdays - maybe batch by day of week?"

**Routing**:
- **Company**: Both (cross-company)
- **Type**: Dual-CTO coordination insight
- **Location**: `cross-company/`
- **Action**:
  1. Open or create: `context-switching-patterns.md`
  2. Add observation
  3. Consider experimenting next week
  4. Move from inbox
- **Time**: ~1 minute

### Professional vs Personal Knowledge

**Key distinction**: Ask "Is this work I'm doing?" or "Is this something I'm learning?"

**Work item** (goes to 05-professional/):
- "Prep for architecture review meeting"
- "Update team on Q1 roadmap"
- "John needs feedback on PR"
- "Schedule vendor demo"

**Personal knowledge** (goes to 03-knowledge/):
- "Article about microservices patterns" → learning/
- "Interesting CTO blog post about hiring" → learning/ (even though CTO-related, it's knowledge not work task)
- "Idea: What if ADHD productivity app targeted CTOs?" → ideas/

**Rule of thumb**: If it's about YOUR companies ({{company}}/{{company-2}}) and needs action → 05-professional. If it's learning/insights from others → 03-knowledge.

### Common Professional Item Patterns

**Daily captures that are work items**:
- ✅ Meeting prep notes
- ✅ Post-meeting action items
- ✅ Project status updates
- ✅ Team member feedback/notes
- ✅ Architecture ideas/decisions
- ✅ Vendor/partner communications
- ✅ OKR progress updates
- ✅ Technical debt observations

**Processing time**:
- Quick updates (status, meeting notes): 30 sec - 1 min
- Moderate (new docs, ADRs): 2-3 min
- Deep (specs, complex decisions): Flag for weekly review or dedicated time

**ADHD tip**: Most work items are quick moves (30 sec - 1 min). If it needs >2 min of thinking, flag it for later dedicated work time, don't try to process it during 5-min inbox session.

---

## When to Create New Notes

### Learning Note (from source)
**Create when**: Capturing from book, video, article, course
**Template**: `learning-note-template.md`
**Location**: `03-knowledge/areas/learning/`
**Naming**: `[Source Type] - [Title].md`
  - Example: `Video - Andrew Huberman ADHD Protocol.md`
  - Example: `Book - Building a Second Brain.md`

### Permanent Note (original insight)
**Create when**: You have a distilled insight or connection
**Template**: `permanent-note-template.md`
**Location**: Depends on content
  - Ideas → `03-knowledge/areas/ideas/`
  - Personal dev → `03-knowledge/areas/personal-dev/`
**Naming**: Descriptive title that captures the idea
  - Example: `ADHD thrives with external triggers not motivation.md`
  - Example: `Solo founders with AI tools are new normal.md`

### Quick Move (no new note)
**When**: Item just needs to be in the right place
**Action**: Move text directly into existing note or delete
**Example**: "Try Pomodoro tomorrow" → Add to existing ADHD strategies note

---

## Progressive Summarization (Distillation)

**BASB's core technique**: Highlight in layers as you review notes.

### Layer 0: Original Content
Raw capture - everything you saved

### Layer 1: Bold Passages (First pass)
**When**: During initial processing
**What**: Bold 10-20% of content that stands out
**How**: Select sentences that made you save this

### Layer 2: Highlight Key Points (Second pass)
**When**: Reviewing note later (weekly review)
**What**: Highlight 10-20% of bolded text
**How**: Use `==highlighted text==` for most important points

### Layer 3: Executive Summary (Third pass)
**When**: Note becomes frequently referenced
**What**: 3-5 sentence summary at top
**How**: Distill the entire note into actionable essence

### Layer 4: Remix/Express (Fourth pass)
**When**: Creating output (blog post, presentation, decision)
**What**: Synthesize with other notes into something new
**How**: Your unique perspective + knowledge → creation

**ADHD Tip**: Don't try to do all layers at once. Layer 1 during processing, Layer 2 during weekly review, Layer 3 only when needed.

---

## Processing Examples

### Example 1: Learning Capture

**Inbox item:**
```
"Andrew Huberman - ADHD brains need dopamine hits. Exercise in morning
increases baseline dopamine for 8-10 hours. 30 min cardio = natural medication."
```

**Processing decision:**
- ✅ This is learning from source (podcast)
- ✅ Goes to `03-knowledge/areas/learning/`

**Action:**
1. Check if note exists: `Video - Andrew Huberman ADHD Protocol.md`
2. If yes → Add to existing note
3. If no → Create new learning note from template
4. Add this insight with source timestamp
5. **Bold** the key point: "30 min morning cardio = 8-10 hours baseline dopamine"

**Time**: ~1 minute

---

### Example 2: Original Insight

**Inbox item:**
```
"Idea: ADHD productivity app that uses micro-habits (2-5 min tasks) with
immediate visual feedback. Track streaks not todo lists. Gamification for dopamine."
```

**Processing decision:**
- ❌ Not learning from source (original idea)
- ✅ Original idea → Product concept
- ✅ Goes to `03-knowledge/areas/ideas/`

**Action:**
1. Create permanent note: `ADHD productivity app - micro-habits and gamification.md`
2. Use permanent-note template
3. Add full description
4. Tag: #idea #product #adhd #micro-habits
5. Link to related notes (if any exist)

**Time**: ~2 minutes

---

### Example 3: Work Task

**Inbox item:**
```
"Email John about {{project}} timeline for Q1 features"
```

**Processing decision:**
- ✅ This is a work task
- ✅ Goes to `05-professional/project/` or work tool

**Action:**
1. Add to {{project}} project notes or task manager
2. Delete from inbox

**Time**: ~30 seconds

---

### Example 4: Quick Move

**Inbox item:**
```
"Time blocking works better when I block by energy level not clock time"
```

**Processing decision:**
- ✅ Personal productivity insight
- ✅ Fits existing note

**Action:**
1. Open `03-knowledge/areas/personal-dev/ADHD Productivity Strategies.md`
2. Add new bullet point
3. Delete from inbox

**Time**: ~30 seconds

---

### Example 5: Delete

**Inbox item:**
```
"Check if Obsidian has dark mode"
```

**Processing decision:**
- ❌ Task already done
- ❌ No knowledge to capture

**Action:**
1. Delete from inbox

**Time**: ~5 seconds

---

## ADHD-Optimized Processing Tips

### Time-Boxing is Sacred
- ⏱️ Set 5-minute timer - NO EXCEPTIONS
- When timer goes off, STOP processing
- Unprocessed items wait for tomorrow
- **Why**: Prevents perfectionism paralysis

### Process 3-5 Items Max
- Don't try to clear entire inbox
- Pick easiest/clearest items first
- Build momentum with quick wins
- **Why**: Prevents overwhelm and fatigue

### Skip Deep-Thinking Items
- If item needs >1 minute of thinking, skip it
- Come back during weekly review (dedicated time)
- Processing is triage, not analysis
- **Why**: Morning time is for action, not pondering

### Use Visual Cues
- ✅ Check boxes for processed items
- 🔴 Flag items that need more thought
- 📅 Add date if time-sensitive
- **Why**: ADHD brains respond to visual feedback

### Batch Similar Items
- All learning captures together
- All ideas together
- All personal-dev together
- **Why**: Reduces context switching

### Don't Aim for Inbox Zero
- Inbox Zero is a trap for ADHD
- Goal: Process SOME items, not ALL items
- Consistent small processing > occasional big processing
- **Why**: Sustainability over intensity

---

## Integration with Weekly Review

**Morning processing** = Daily triage (5 min, 3-5 items)
**Weekly review** = Deep processing (30-60 min, everything)

### What Doesn't Get Processed Daily:

**Items requiring deep thought**
- Complex ideas needing connections
- Multiple-source synthesis
- Deep learning notes review

**Items requiring research**
- "Need to look this up"
- "Compare with other frameworks"
- "Find source for this"

**Items that accumulated**
- Unprocessed inbox from past week
- Notes that need progressive summarization (Layer 2)
- Cross-linking between notes

**Weekly review handles**:
- Process remaining inbox items
- Progressive summarization (Layer 2)
- Create permanent notes from multiple sources
- Archive completed items
- Review all areas for patterns

**Keep daily processing light, weekly review deep.**

---

## Common Mistakes to Avoid

### ❌ Mistake 1: Processing for 15+ minutes
**Problem**: Burns morning energy, creates resistance
**Fix**: Strict 5-minute timer, no exceptions

### ❌ Mistake 2: Creating complex note structures
**Problem**: Perfect is enemy of done
**Fix**: Quick moves > elaborate notes

### ❌ Mistake 3: Mixing work and knowledge
**Problem**: Confusion about where things go
**Fix**: Work → 05-professional, Personal knowledge → 03-knowledge

### ❌ Mistake 4: Processing everything
**Problem**: Inbox zero pressure causes avoidance
**Fix**: 3-5 items max, rest waits

### ❌ Mistake 5: Creating notes for everything
**Problem**: Note proliferation, can't find anything
**Fix**: Add to existing notes when possible

### ❌ Mistake 6: Not using progressive summarization
**Problem**: Notes are walls of text
**Fix**: Layer 1 (bold) during processing minimum

### ❌ Mistake 7: Forgetting to delete
**Problem**: Inbox fills with irrelevant captures
**Fix**: Delete liberally - if not valuable now, won't be later

---

## Success Metrics

**You know processing is working when:**
- ✅ Daily processing takes 5 minutes (no more, no less)
- ✅ You process 3-5 items consistently
- ✅ Inbox shrinks but never hits zero (sustainable flow)
- ✅ You can find your notes when needed
- ✅ Knowledge accumulates visibly in 03-knowledge
- ✅ You reference old notes when creating new things

**It's NOT working if:**
- ❌ Processing takes 15+ minutes (too complex)
- ❌ You skip processing often (too burdensome)
- ❌ Can't decide where things go (unclear rules)
- ❌ Creating tons of notes but never reviewing (hoarding)
- ❌ Inbox overwhelm (trying for inbox zero)

---

## Quick Reference Card

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    MORNING PROCESSING (5 MIN)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⏰ When: After morning intention + brain dump
⏱️  Time: 5 minutes (strict timer)
📝 Goal: Process 3-5 items from 01-inbox/

STEPS:
1. Open 01-inbox/ folder (30 sec)
2. Pick 3-5 unprocessed items (30 sec)
3. Process each item (3 min)
4. Update status or delete (1 min)

DECISION FLOWCHART:
• Work-related? → 05-professional/
  - Meeting: companies/{company}/meetings/
  - Architecture: companies/{company}/architecture/
  - Project: companies/{company}/projects/
  - Team/People: companies/{company}/people/
  - Strategy: companies/{company}/strategy/
  - CTO learning: cto-resources/
  - Cross-company: cross-company/
• Personal task? → Task tool
• Learning? → 03-knowledge/areas/learning/
• Idea/Creative? → 03-knowledge/areas/ideas/
• ADHD/Productivity? → 03-knowledge/areas/personal-dev/
• Reference? → 03-knowledge/resources/
• Irrelevant? → Delete

ADHD RULES:
✅ Timer is sacred
✅ 3-5 items max
✅ Skip deep-thinking items
✅ Quick moves > elaborate notes
✅ Delete liberally

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Next Steps

✅ Processing rules documented
✅ Decision flowchart ready
✅ Morning workflow integrated

**Now:**
1. Try processing tomorrow morning (first time)
2. Use flowchart (keep visible)
3. Stick to 5-minute timer
4. Process 3-5 items only
5. Build the habit over 7 days

**Remember**: Process when mind is fresh (morning), capture when day is done (evening).

---

*Part of Life-OS System - Task 3: Knowledge Consolidation Workflow*
