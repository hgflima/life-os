---
type: quick-reference
tags: ["#quick-reference", "#filing", "#naming"]
created: 2025-11-23
---
# Filing Taxonomy - File & Folder Naming Patterns

**Quick reference for how to name files and folders in Life-OS.**

---

## Folder Naming Conventions

**Standard:** kebab-case (lowercase-with-hyphens)

### The Rule

**All folders use kebab-case:**
- Lowercase letters only
- Words separated by hyphens (-)
- No spaces, no underscores, no special characters
- Numbers allowed (for prefixes or version indicators)

### Top-Level Folders (Numbered Prefixes)

**Pattern:** `##-folder-name/`

**Examples:**
```
00-index/          ✅ Profile and configuration
01-inbox/          ✅ Quick capture zone
02-cadence/        ✅ Time-based rhythms
03-knowledge/      ✅ PARA second brain
04-personal/       ✅ Personal domain
05-professional/   ✅ Professional domain
06-system/         ✅ Templates and guides
```

**Why numbered prefixes:**
- Forces intentional organization order
- Visual hierarchy (00 comes before 01)
- Easy to reference by number
- Sorts correctly in all file systems

### Subfolder Naming

**Pattern:** `folder-name/` (no number prefix)

**Examples:**
```
✅ Good:
daily-notes/
quick-reference/
team-members/
architecture-decisions/
1-on-1s/
tech-stack/

❌ Bad:
DailyNotes/              (camelCase)
daily_notes/             (snake_case)
Daily Notes/             (spaces)
daily.notes/             (dots except in filenames)
DAILY-NOTES/             (uppercase)
```

### Special Cases

**Numbers in folder names:**
```
✅ Acceptable:
1-on-1s/                 (number as semantic part)
2024/                    (year folders)
2025-q1/                 (quarter identifiers)

❌ Avoid:
01-meetings/             (only top-level gets number prefixes)
v2-architecture/         (version in folder name - use git instead)
```

**Company/project names:**
```
✅ Good:
work/                    (company name)
project/                 (project name)
project-2/               (transliterated, no special chars)

❌ Bad:
Work/                    (uppercase)
My_Project/              (underscores)
projeto-ção/             (special characters - use ascii)
```

### Why Kebab-Case?

**Technical reasons:**
- **URL-friendly**: Works in web paths without encoding
- **Cross-platform**: Windows, macOS, Linux all handle hyphens
- **Git-friendly**: No escaping needed in command line
- **Obsidian-compatible**: Wikilinks work perfectly

**ADHD-friendly reasons:**
- **Visual consistency**: One pattern to remember
- **No ambiguity**: Can't confuse with snake_case or camelCase
- **Scannable**: Hyphens make word boundaries obvious
- **Forgiving**: If you forget, existing folders show the pattern

### Folder Naming Decision Flowchart

**When creating a new folder, ask:**

1. **Is this a new top-level domain?**
   - Yes → Use numbered prefix: `##-domain-name/`
   - No → Continue to 2

2. **What are the words?**
   - Write them down
   - Lowercase everything
   - Replace spaces with hyphens
   - Done ✅

3. **Double-check:**
   - All lowercase? ✅
   - Using hyphens (not underscores)? ✅
   - No special characters? ✅
   - Makes sense in 3 months? ✅

### Common Mistakes

**❌ Don't:**
```
MyFolder/                 (camelCase)
my_folder/                (snake_case)
My Folder/                (spaces)
my.folder/                (dots)
MY-FOLDER/                (all caps)
123-folder/               (number prefix on non-top-level)
```

**✅ Do:**
```
my-folder/                (kebab-case)
architecture/             (simple, descriptive)
team-members/             (multi-word with hyphens)
1-on-1s/                  (number as semantic part, not prefix)
2024/                     (year for archiving)
```

### Real-World Examples

**From your existing Life-OS:**
```
00-index/                 ✅ Top-level with prefix
├── PROFILE.md
├── INTERESTS.md
└── WATCHLIST.md

01-inbox/                 ✅ Top-level with prefix

02-cadence/               ✅ Top-level with prefix
├── daily/                ✅ Subfolder, kebab-case
│   ├── notes/            ✅ Nested subfolder
│   └── briefs/           ✅ Nested subfolder
└── weekly/               ✅ Subfolder, kebab-case
    ├── reviews/          ✅ Nested subfolder
    └── checkins/         ✅ Nested subfolder

06-system/                ✅ Top-level with prefix
├── templates/            ✅ Subfolder, kebab-case
├── guides/               ✅ Subfolder, kebab-case
└── quick-reference/      ✅ Subfolder, multi-word
```

**From your new professional system:**
```
05-professional/          ✅ Top-level with prefix
├── companies/            ✅ Subfolder, kebab-case
│   ├── work/             ✅ Company name
│   │   ├── architecture/ ✅ Domain folder
│   │   ├── meetings/     ✅ Content type
│   │   │   ├── 1-on-1s/  ✅ Number as semantic meaning
│   │   │   ├── team/     ✅ Meeting type
│   │   │   └── leadership/
│   │   ├── people/       ✅ Domain folder
│   │   │   └── team-members/  ✅ Multi-word
│   │   └── projects/     ✅ Domain folder
│   │       └── project/  ✅ Project name
│   └── family/           ✅ Company abbreviation
│       └── [same structure]
├── cross-company/        ✅ Multi-word connection
├── cto-resources/        ✅ Role + type
└── archives/             ✅ Simple, descriptive
    ├── 2024/             ✅ Year for organization
    └── 2025/
```

### ADHD Quick Reference

**Forgot the pattern?**
1. Look at existing folders in parent directory
2. Copy the kebab-case pattern
3. Apply to your folder name

**Can't decide on folder name?**
1. What does it contain? (2-3 words)
2. Lowercase those words
3. Add hyphens between words
4. Done ✅

**Made a mistake?**
- You can rename folders
- Git tracks renames
- Better to fix now than live with bad names
- Update wikilinks in Obsidian after rename

---

## File Naming Patterns

The Pattern Library

### 📥 Inbox Items
**Location:** `01-inbox/`
**Pattern:** `{type}-{3-5-word-slug}-yyyy-mm-dd.md`

**Rules:**
- Start with type: `braindump`, `youtube-link`, `tiktok-link`, `instagram-link`, `blog-post`
- Add descriptive slug (3-5 words, lowercase, hyphens)
- End with date (yyyy-mm-dd format)

**Examples:**
```
braindump-adhd-morning-productivity-2025-11-23.md
youtube-link-huberman-dopamine-protocol-2025-11-22.md
blog-post-ai-coding-agents-comparison-2025-11-21.md
tiktok-link-productivity-hack-pomodoro-2025-11-20.md
instagram-link-workspace-setup-inspiration-2025-11-19.md
```

**Why this pattern:**
- Type prefix groups similar items when sorted
- Descriptive slug helps you remember content
- Date lets you find when you captured it
- Easy to search by any component

---

### 📅 Daily Notes
**Location:** `02-cadence/daily/notes/`
**Pattern:** `yyyy-mm-dd.md`

**Rules:**
- Date only, ISO format (yyyy-mm-dd)
- One note per day
- Auto-created by Obsidian daily notes

**Examples:**
```
2025-11-23.md
2025-11-22.md
2025-11-21.md
```

**Why this pattern:**
- Chronological sorting (newest first when sorted descending)
- Easy to find specific date
- Obsidian convention
- Links work: `[[2025-11-23]]`

---

### 📰 Daily Briefs
**Location:** `02-cadence/daily/briefs/`
**Pattern:** `yyyy-mm-dd.md`

**Rules:**
- Date only, ISO format
- Matches daily notes pattern
- Auto-created by daily-brief skill

**Examples:**
```
2025-11-23.md
2025-11-22.md
2025-11-21.md
```

**Why this pattern:**
- Parallel structure with daily notes
- One brief per day
- Easy date-based lookup

---

### 📊 Weekly Reviews
**Location:** `02-cadence/weekly/reviews/`
**Pattern:** `yyyy-mm-dd.md`

**Rules:**
- Date of Monday that starts the week
- ISO format (yyyy-mm-dd)
- Even if you write it on Friday/Sunday, use Monday's date

**Examples:**
```
2025-11-18.md  (Week of Nov 18-24, Monday = Nov 18)
2025-11-25.md  (Week of Nov 25-Dec 1, Monday = Nov 25)
2025-12-02.md  (Week of Dec 2-8, Monday = Dec 2)
```

**Why this pattern:**
- Consistent week identification
- Chronological sorting
- No ambiguity about which week

---

### 📋 Weekly Check-ins
**Location:** `02-cadence/weekly/checkins/`
**Pattern:** `yyyy-mm-dd.md`

**Rules:**
- Same as weekly reviews (Monday date)
- Auto-created by weekly-checkin skill

**Examples:**
```
2025-11-18.md
2025-11-25.md
2025-12-02.md
```

**Why this pattern:**
- Parallel structure with weekly reviews
- Skill-generated, follows convention

---

### 📅 Calendar Events
**Location:** `04-personal/calendar/{personal,work,family}/`
**Pattern:** `yyyy-mm-dd Event Title.md`

**⚠️ CRITICAL EXCEPTION: Uses SPACES, not hyphens!**

**Rules:**
- Date prefix in ISO format (yyyy-mm-dd)
- Event title with SPACES between words (NOT hyphens)
- Proper capitalization for readability
- YAML frontmatter without quotes

**Examples:**
```
2025-11-27 Morning Ritual.md
2025-11-27 {{project}} Project.md
2025-11-27 Carga leads CRM.md
2025-11-27 Evening Reflection.md
2025-11-27 Life OS Automations.md
```

**Why this exception:**
- **Full Calendar plugin requirement**: The Obsidian Full Calendar plugin requires spaces in filenames to properly detect and display events
- **Not our choice**: This is a third-party plugin constraint, not a Life-OS design decision
- **Tested behavior**: Using hyphens (kebab-case) causes events to NOT appear in the calendar widget
- **Trade-off accepted**: Visual calendar benefits outweigh consistency with naming conventions

**File format (CRITICAL):**
```yaml
---
title: Event Title
allDay: false
startTime: 09:30
endTime: 11:30
date: 2025-11-27
completed: false
---
```

**Format requirements:**
- NO quotes in YAML values (title: Event NOT title: "Event")
- completed field must be `false` not `null`
- Filename MUST use spaces (2025-11-27 Event.md)
- Title in frontmatter matches filename event title

**Why this pattern:**
- Plugin compatibility is non-negotiable
- Spaces make event titles more readable in calendar UI
- Date prefix maintains chronological sorting
- Subfolders (personal/work/family/) provide organization

---

### 📚 Learning Notes
**Location:** `03-knowledge/resources/`
**Pattern:** `descriptive-slug.md`

**Rules:**
- No date (evergreen content)
- Descriptive title (3-7 words)
- Lowercase with hyphens
- Include source type or key concept

**Examples:**
```
atomic-habits-james-clear.md
huberman-adhd-focus-protocols.md
deep-work-cal-newport-notes.md
building-second-brain-basb-summary.md
claude-code-agent-development.md
```

**Why this pattern:**
- Content-based, not time-based
- Easy to remember and find
- Source/topic clearly identified

---

### 💡 Permanent Notes
**Location:** `03-knowledge/areas/`
**Pattern:** `descriptive-concept-slug.md`

**Rules:**
- No date (truly evergreen)
- Concept-focused naming
- Lowercase with hyphens
- Clear, specific insight

**Examples:**
```
adhd-dopamine-micro-habits.md
progressive-summarization-method.md
code-method-capture-organize-distill-express.md
neurodivergent-productivity-strategies.md
ai-powered-workflow-automation.md
```

**Why this pattern:**
- Timeless insights, no dates
- Concept-first naming
- Easy cross-referencing

---

### 🗺️ MOCs (Maps of Content)
**Location:** `03-knowledge/mocs/`
**Pattern:** `moc-{topic-slug}.md`

**Rules:**
- Prefixo `moc-` como marcador de tipo
- Slug em kebab-case (lowercase, hífens, sem acentos, sem espaços)
- Nunca caracteres especiais — `Música` vira `musica`

**Examples:**
```
moc-claude-code.md
moc-adhd.md
moc-harness-engineering.md
moc-musica.md
```

**Why this pattern:**
- Alinha com a convenção kebab-case do vault
- Prefixo `moc-` mantém identificabilidade visual (similar a `braindump-` no inbox)
- Sem espaços/acentos evita wikilinks quebrados e issues cross-platform
- Campo `topic:` no frontmatter preserva o nome legível com acentos (ex: `topic: Música`)

---

### 🏢 Professional Notes
**Location:** `05-professional/`
**Pattern:** `project-or-topic-slug.md`

**Rules:**
- Project-specific or work-topic naming
- Lowercase with hyphens
- Can include company/client name

**Examples:**
```
family-project-2-architecture.md
work-project-product-spec.md
team-meeting-notes-2025-q4.md
annual-performance-review-2025.md
```

**Why this pattern:**
- Work context clearly identified
- Project/topic grouping
- Professional organization

---

## Decision Flowchart

**When naming a new file, ask:**

1. **Is this a quick capture?**
   - Yes → Inbox pattern: `{type}-{slug}-{date}.md`

2. **Is this today's daily note?**
   - Yes → Daily pattern: `yyyy-mm-dd.md`

3. **Is this a calendar event?**
   - Yes → Calendar pattern: `yyyy-mm-dd Event Title.md` (SPACES!)
   - Note: This is an EXCEPTION - uses spaces for plugin compatibility

4. **Is this a weekly review/checkin?**
   - Yes → Weekly pattern: `yyyy-mm-dd.md` (Monday date)

5. **Am I learning from content?**
   - Yes → Learning pattern: `source-title-slug.md`

6. **Is this a permanent insight?**
   - Yes → Permanent pattern: `concept-slug.md`

7. **Is this work-related?**
   - Yes → Professional pattern: `project-topic-slug.md`

---

## Slug Best Practices

**Good slugs:**
- 3-7 words max (avoid essays)
- Descriptive (you'll remember it in 3 months)
- Specific (not generic)
- Searchable keywords

**Examples:**

✅ **Good:**
- `adhd-productivity-morning-routine`
- `claude-api-structured-outputs`
- `weekly-review-framework-basb`

❌ **Bad:**
- `note` (too generic)
- `some-random-thoughts-about-productivity-and-stuff` (too long)
- `x` (not descriptive)

---

## Date Formatting

**Always use ISO 8601:**
- Format: `yyyy-mm-dd`
- Example: `2025-11-23`

**Why:**
- Sorts chronologically
- Internationally recognized
- No ambiguity (not 11/23/25 vs 23/11/25)

---

## ADHD Tips

**Can't decide on a slug?**
- Write first 3 words that come to mind
- Lowercase them
- Add hyphens
- Done ✅

**Forgot the pattern?**
- Look at existing files in that folder
- Copy the pattern
- Adjust for your content

**Overthinking the name?**
- It's just a filename, not a marriage
- You can rename later
- Good enough > perfect

---

## Common Mistakes

**❌ Don't:**
- Mix uppercase/lowercase randomly
- Use spaces (use hyphens instead) - EXCEPT calendar events!
- Include special characters (!@#$%^&*)
- Make slugs too long or too short
- Forget the date on inbox items

**✅ Do:**
- Be consistent with patterns
- Use descriptive keywords
- Keep it simple
- Follow folder conventions

**⚠️ Calendar Events (EXCEPTION):**
❌ Don't use hyphens: `2025-11-27-morning-ritual.md` (won't appear in calendar!)
❌ Don't use kebab-case: `2025-11-27-my-project.md` (breaks plugin)
✅ DO use spaces: `2025-11-27 Morning Ritual.md` (plugin requirement)
✅ DO capitalize properly: `2025-11-27 {{project}} Project.md` (readable)

---

## Quick Examples by Folder

```
01-inbox/
├── braindump-ai-coding-workflow-2025-11-23.md
├── youtube-link-huberman-sleep-protocol-2025-11-22.md
└── blog-post-indie-hacker-micro-saas-2025-11-21.md

02-cadence/daily/notes/
├── 2025-11-23.md
├── 2025-11-22.md
└── 2025-11-21.md

02-cadence/daily/briefs/
├── 2025-11-23.md
├── 2025-11-22.md
└── 2025-11-21.md

02-cadence/weekly/reviews/
├── 2025-11-18.md
└── 2025-11-25.md

04-personal/calendar/personal/
├── 2025-11-27 Morning Ritual.md
├── 2025-11-27 Lunch Break.md
└── 2025-11-27 Evening Reflection.md

04-personal/calendar/work/
├── 2025-11-27 {{project}} Project.md
└── 2025-11-27 Risco Sacado Roadmap.md

04-personal/calendar/family/
└── 2025-11-27 Carga leads CRM.md

03-knowledge/resources/
├── atomic-habits-james-clear.md
├── building-second-brain-basb.md
└── huberman-adhd-protocols.md

03-knowledge/areas/
├── progressive-summarization-method.md
├── adhd-productivity-strategies.md
└── code-method-workflow.md

05-professional/
├── family-project-2-architecture.md
└── work-project-roadmap.md
```

---

*Part of 06-system/quick-reference/ | Life-OS System*
