---
type: quick-reference
tags: ["#quick-reference", "#frontmatter", "#metadata"]
created: 2025-11-23
---

# Frontmatter Cheatsheet

**Quick lookup for all YAML metadata fields used in Life-OS templates.**

---

## Common Fields (All Templates)

```yaml
---
type: "template-type"           # REQUIRED - What kind of note is this?
tags: ["#tag1", "#tag2"]        # REQUIRED - Categories for search/organization
created: "YYYY-MM-DD HH:MM"     # Auto-filled - When was this created?
status: "current-state"         # Workflow state (see status rules abaixo)
---
```

---

## Field Reference

### `type` - Note Classification

**Purpose:** Tells Life-OS what kind of note this is
**Format:** String (lowercase with hyphens)

**Valid values by template:**
- **daily-note** - Daily capture and reflection
- **weekly-review** - Weekly pattern recognition
- **braindump** - Quick thought capture
- **youtube-link** - Video reference
- **tiktok-link** - Short video reference
- **instagram-link** - Social media reference
- **blog-post** - Article/blog reference
- **learning-note** - Content learning (books, courses, videos)
- **permanent-note** - Evergreen insight
- **daily-brief** - News intelligence briefing
- **weekly-checkin** - Comprehensive weekly review (skill-generated)

**Example:**
```yaml
type: "learning-note"
```

---

### `tags` - Categorization

**Purpose:** Categories for search, filtering, and connection
**Format:** Array of strings with `#` prefix

**Common tags:**
- **Domain:** `#personal`, `#professional`, `#projects`
- **System:** `#life-os`, `#adhd`, `#daily`, `#weekly-review`
- **Content:** `#learning`, `#insight`, `#reflection`, `#planning`
- **Subject:** `#ai`, `#productivity`, `#neuroscience`, `#entrepreneurship`

**Example:**
```yaml
tags: ["#daily", "#personal", "#reflection"]
```

---

### `status` - Workflow State

**Purpose:** Track where this item is in your workflow
**Format:** String (lowercase with hyphens)

**Valores válidos por escopo — consultar sempre as rules:**

| Escopo | Valores | Rule |
|---|---|---|
| `01-inbox/` | `captured` · `processed` | `.claude/rules/status-inbox.md` |
| `03-knowledge/` (notas) | `raw` · `distilled` | `.claude/rules/status-knowledge.md` |
| `03-knowledge/people/` | `stub` · `enriched` | `.claude/rules/status-knowledge.md` |
| `02-cadence/daily/notes/` | `in-progress` · `completed` | `.claude/rules/status-cadence.md` |
| `02-cadence/weekly/reviews/` | `in-progress` · `completed` | `.claude/rules/status-cadence.md` |
| Briefs / check-ins | `completed` (skill-generated) | `.claude/rules/status-cadence.md` |

**Campo `layer` removido** — não existe mais em nenhuma nota.

**Example:**
```yaml
status: "raw"
```

---

### `created` - Creation Timestamp

**Purpose:** When was this note created?
**Format:** `YYYY-MM-DD HH:MM` or `YYYY-MM-DD`

**Example:**
```yaml
created: "2025-11-23 09:30"
```

**Note:** Obsidian template variables auto-fill this:
```yaml
created: "{{date:YYYY-MM-DD}} {{time:HH:mm}}"
```

---

### `updated` - Last Modified (Optional)

**Purpose:** Track when note was last edited
**Format:** `YYYY-MM-DD HH:MM`

**Example:**
```yaml
updated: "2025-11-23 14:15"
```

---

### `domain` - Life Area (Optional)

**Purpose:** Which area of life does this belong to?
**Format:** String

**Common values:**
- `shared` - Crosses multiple domains
- `personal` - Personal life
- `professional` - Work/career
- `projects` - Specific projects

**Example:**
```yaml
domain: "professional"
```

---

### `area` - PARA Category (Knowledge notes)

**Purpose:** Which PARA area does this knowledge belong to?
**Format:** String

**Common values:**
- `productivity` - Productivity systems
- `neuroscience` - Brain science
- `ai` - Artificial intelligence
- `entrepreneurship` - Business building

**Example:**
```yaml
area: "productivity"
```

---

### `source` - Content Origin (Learning notes)

**Purpose:** Where did this information come from?
**Format:** String or object

**Examples:**
```yaml
source: "Atomic Habits by James Clear"
```

```yaml
source:
  type: "book"
  title: "Atomic Habits"
  author: "James Clear"
  url: "https://example.com"
```

---

### `related` - Cross-References (Optional)

**Purpose:** Link to related notes
**Format:** Array of wikilinks

**Example:**
```yaml
related:
  - "[[ADHD Productivity Systems]]"
  - "[[Micro-Habits Framework]]"
```

---

### `role_in_item` - Papel da pessoa (Inbox, Step 2.5)

**Purpose:** Classifica o papel da pessoa detectada no item.
**Format:** String (lowercase)
**Scope:** Só aparece em inbox items onde `/life-os:capture` Step 2.5 detectou `source_author`. Adicionado automaticamente.

**Valid values:**
- `author` — pessoa é autora do conteúdo (blog, paper, vídeo, book, repo, podcast hospedeiro)
- `interviewee` — pessoa foi entrevistada/convidada (podcast, interview)
- `mentioned` — pessoa aparece no body mas não é autora (raro no inbox)

**Example:**
```yaml
role_in_item: author
```

Consultar `.claude/rules/people.md` para tabela completa de heurística.

---

### `media_type` - Subseção de mídia na ficha (Inbox, Step 2.5)

**Purpose:** Define em qual subseção de `## Autor de` o link entra na ficha da pessoa.
**Format:** String (lowercase, hyphenated)
**Scope:** Só aparece em inbox items com `role_in_item: author`.

**Valid values:**
- `livros`
- `papers`
- `videos`
- `podcasts`
- `blogs-artigos`
- `talks`
- `repositorios`
- `posts-sociais`
- `outros`

**Mapping from `type:`** (ver `.claude/rules/people.md` para tabela completa):

| `type:` do inbox | `media_type` |
|---|---|
| `blog-post`, `article` | `blogs-artigos` |
| `paper`, `arxiv-link` | `papers` |
| `youtube-link`, `youtube-video` | `videos` |
| `book` | `livros` |
| `github-repo`, `github-skill`, `github-file`, `github-profile` | `repositorios` |
| `podcast` | `podcasts` |
| `talk` | `talks` |
| `twitter-link`, `twitter-thread` | `posts-sociais` |
| outros | `outros` |

**Example:**
```yaml
media_type: blogs-artigos
```

---

### `person_slug` + `source_author_link` (Inbox, Step 2.5)

**Purpose:** Liga o inbox item bidirecionalmente à ficha da pessoa em `03-knowledge/people/{slug}.md`.
**Scope:** Adicionados automaticamente pelo `/life-os:capture` quando detecta `source_author`.

**Example:**
```yaml
person_slug: martin-fowler
source_author_link: "[[martin-fowler]]"
```

Ver `.claude/rules/people.md` para fluxo completo de detecção e slugify.

---

## Template-Specific Examples

### Daily Note
```yaml
---
type: "daily-note"
date: "2025-11-23"
created: "2025-11-23 08:00"
tags: ["#daily", "#personal"]
status: "in-progress"
mood: "energized"
---
```

### Weekly Review
```yaml
---
type: "weekly-review"
week-start: "2025-11-18"
week-end: "2025-11-24"
tags: ["#weekly-review", "#life-os", "#reflection"]
status: "in-progress"
projects:
  - "[[AI First]]"
  - "[[Máquina de Vendas]]"
  - "[[Life-OS System]]"
---
```

### Inbox Item (Braindump)
```yaml
---
type: "braindump"
captured: "2025-11-23 14:30"
status: "captured"
tags: ["#inbox", "#idea", "#ai"]
domain: "professional"
---
```

### Learning Note
```yaml
---
type: "learning-note"
source: "Deep Work by Cal Newport"
area: "productivity"
created: "2025-11-23"
status: "raw"
tags: ["#learning", "#productivity", "#focus"]
---
```

### Permanent Note
```yaml
---
type: "permanent-note"
area: "neuroscience"
created: "2025-11-23"
status: "raw"
tags: ["#permanent", "#adhd", "#productivity"]
related:
  - "[[ADHD and Dopamine]]"
  - "[[Micro-Habits for ADHD]]"
---
```

### Blog Post (com autor detectado — pós Step 2.5)
```yaml
---
type: "blog-post"
status: "captured"
captured_from: "claude_code"
created_at: "2026-04-20"
tags: ["#inbox", "#blog-post", "#ai"]
source_url: "https://martinfowler.com/articles/..."
source_title: "Context Engineering"
source_author: "Martin Fowler"
source_published: "2026-03-15"
person_slug: "martin-fowler"
source_author_link: "[[martin-fowler]]"
role_in_item: "author"
media_type: "blogs-artigos"
---
```

---

## Quick Tips

**Required vs Optional:**
- Always include: `type`, `tags`, `created`
- Status tracking: Add `status` for workflow items
- Cross-linking: Use `related` to connect ideas

**Template Variables:**
- `{{date:YYYY-MM-DD}}` - Today's date
- `{{time:HH:mm}}` - Current time
- `{{title}}` - Note filename

**ADHD-Friendly:**
- Copy from templates - don't memorize
- Use status to track where you left off
- Tags help you find things later when you forget

---

## Adding Custom Habits and Metrics

**Life-OS Phase 2 feature: Fully configurable habit and metric tracking**

### How It Works

All habits and metrics are defined in `00-index/HABITS.md` (single source of truth).

**When you add a habit/metric to HABITS.md:**
1. Daily note template auto-generates frontmatter field
2. `/life-os:track-habits` and `/life-os:log-habits` commands auto-detect it
3. Dashboard auto-creates columns/sections
4. **No code changes needed**

### Adding a Custom Binary Habit

**Step 1:** Edit `00-index/HABITS.md`

Add line to Binary Habits section:
```
guitar-practice | Guitar Practice | 🎸 | growth | false
```

**Format:** `habit_id | display_name | emoji | category | default`

**Step 2:** Create new daily note

Frontmatter auto-includes:
```yaml
guitar-practice: false
```

Daily Habits section auto-includes:
```markdown
- [ ] #habit/guitar-practice
```

**Step 3:** Track it

```
/life-os:track-habits

[After completing guitar practice]

The assistant detects "guitar-practice" from config automatically.
```

**Step 4:** Dashboard updates

Current Week Overview auto-shows new column: `🎸 Guitar Practice`

### Adding a Custom Quantitative Metric

**Step 1:** Edit `00-index/HABITS.md`

Add line to Quantitative Metrics section:
```
water_intake | Water Intake | liters | 0 | 5 | null | health
```

**Format:** `metric_id | display_name | unit | min | max | default | category`

**Step 2:** Create new daily note

Frontmatter includes commented field:
```yaml
# water_intake:  # liters
```

**Step 3:** Uncomment and log value

**Manual (in Obsidian):**
```yaml
water_intake: 2.5
```

**Quick command (in Claude Code):**
```
/mi:log water-intake 2.5
```

**Step 4:** Dashboard updates

Quantitative Metrics section auto-creates:

### Water Intake

| Date | Water Intake | Status |
|------|-------------|--------|
| [[2025-12-07]] | 2.5 liters | ✅ |

**Average:** 2.5 liters

### Metric Field Format

**Important:** Values must be numeric only (no units in frontmatter)

✅ **Correct:**
```yaml
sleep_hours: 7.5
energy_level: 8
water_intake: 2.5
```

❌ **Wrong:**
```yaml
sleep_hours: "7.5h"
energy_level: "8/10"
water_intake: "2.5 liters"
```

**Why:** Dataview needs numeric values for calculations (averages, status).

Units are stored in HABITS.md metadata, not frontmatter.

### Status Indicators (Auto-Calculated)

Dashboard shows status emoji based on value position in configured range:

- ✅ **Good**: Top 30% of range (value ≥ midpoint + 50% of upper half)
- ⚠️ **Okay**: Middle 40% of range
- ❌ **Low**: Bottom 30% of range (value ≤ midpoint - 50% of lower half)
- ⬜ **Not tracked**: No data

**Example (sleep_hours: min=0, max=12):**
- Midpoint: 6 hours
- ✅ Good: ≥ 9 hours (6 + 50% of [6→12])
- ⚠️ Okay: 4.5 - 9 hours
- ❌ Low: ≤ 4.5 hours (6 - 50% of [0→6])

### Partial Matching (Convenience Feature)

`/mi:log` supports partial keyword matching:

```
/mi:log sleep 7.5     → Matches: sleep_hours
/mi:log energy 8      → Matches: energy_level
/mi:log deep-work 4   → Matches: deep_work_hours
/mi:log water 2.5     → Matches: water_intake
```

**Normalization:**
- Hyphens → underscores: "deep-work" → "deep_work"
- Partial string match: "sleep" → "sleep_hours"
- First match wins if multiple metrics match

### Range Validation and Override

`/mi:log` validates values against configured min/max ranges.

**In range:** Logs immediately
```
/mi:log energy 8
→ ✓ Valid (range 1-10), logged
```

**Out of range:** Shows warning, allows override
```
/mi:log sleep 15
→ ⚠️ sleep_hours: 15 exceeds max (12)
→ Continue anyway? Sleep data can be unusual.
→ [Yes, log it] [No, change value]
```

**Why allow override:**
- Unusual but valid data (slept 14h when sick)
- User knows their context best
- System assists but doesn't block

### Examples of Custom Metrics

**Health:**
```
water_intake | Water Intake | liters | 0 | 5 | null | health
weight | Weight | kg | 50 | 120 | null | health
steps | Daily Steps | steps | 0 | 30000 | null | health
```

**Productivity:**
```
meetings | Meetings Count | count | 0 | 15 | null | productivity
emails_sent | Emails Sent | count | 0 | 100 | null | productivity
pomodoros | Pomodoro Sessions | count | 0 | 16 | null | productivity
```

**Wellness:**
```
stress_level | Stress Level | scale | 1 | 10 | null | health
focus_quality | Focus Quality | scale | 1 | 10 | null | productivity
social_time | Social Time | hours | 0 | 8 | null | health
```

### Removing Habits/Metrics

**To remove (preserving history):**

1. Open `00-index/HABITS.md`
2. Comment out line with `#`:
   ```
   # guitar-practice | Guitar Practice | 🎸 | growth | false
   ```
3. New daily notes won't have this field
4. Old notes with field still work (backward compatible)

**Why comment instead of delete:**
- Preserves configuration history
- Can easily restore later
- Git shows what was removed and when

### Renaming Display Names (Safe)

**You can safely change display names without breaking anything:**

```
Before: exercise | Exercise | 🏋️ | health | false
After:  exercise | Workout | 🏋️ | health | false
```

**Why safe:**
- `habit_id` stays the same (`exercise`)
- Frontmatter still uses `exercise: true`
- Only dashboard display label changes

**Don't change habit_id** (breaks backward compatibility with existing notes)

---

*Part of 06-system/quick-reference/ | Life-OS System*
