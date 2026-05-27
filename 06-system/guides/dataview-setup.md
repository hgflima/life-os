---
type: guide
category: system
tags:
  - "#setup"
  - "#obsidian"
  - "#dataview"
  - "#automation"
created: 2025-11-24
---

# Dataview Setup Guide

**How to install and configure Dataview for Life-OS habit tracking and knowledge aggregation**

Dataview is an Obsidian plugin that turns your markdown notes into a queryable database. Life-OS uses it for habit aggregation, project tracking, and knowledge synthesis.

---

## What is Dataview?

**Dataview lets you:**
- Query data from your notes using SQL-like syntax
- Aggregate habit tracking from daily notes automatically
- Create dynamic dashboards that update in real-time
- Build views of your knowledge base (e.g., "all notes tagged #learning")
- Track project progress across multiple notes

**ADHD benefit:** Zero manual aggregation. Track in daily notes, Dataview does the rest.

---

## Installation (5 minutes)

### Step 1: Install Dataview Plugin

1. Open Obsidian
2. Go to **Settings** (gear icon in bottom left)
3. Navigate to **Community plugins**
4. Click **Turn on community plugins** (if not already enabled)
5. Click **Browse** button
6. Search for "Dataview"
7. Click **Install** on "Dataview" by Michael Brenan
8. Click **Enable** after installation completes

### Step 2: Enable JavaScript Queries (Required for Advanced Features)

1. Still in **Settings** → **Community plugins**
2. Find **Dataview** in installed plugins list
3. Click the gear icon next to Dataview
4. Scroll down to **Enable JavaScript Queries**
5. Toggle **ON**

**Why:** Some advanced habit streak calculations require JavaScript queries.

### Step 3: Verify Installation

1. Create a test note anywhere in your vault
2. Add this query block:

```dataview
TABLE file.name as "File Name"
FROM "02-cadence/daily/notes"
LIMIT 5
```

3. Switch to **Reading view** (Ctrl/Cmd + E)
4. You should see a table with your recent daily notes

**If it works:** ✅ Dataview is installed correctly!

**If you see the query as plain text:** ❌ Dataview is not enabled. Go back to Step 1.

---

## Understanding Dataview Syntax

### Basic Query Structure

```dataview
TABLE field1, field2, field3
FROM "folder/path"
WHERE condition
SORT field
LIMIT number
```

**Components:**
- `TABLE` - Display format (TABLE, LIST, TASK, CALENDAR)
- `FROM` - Which folder/files to query
- `WHERE` - Filter conditions
- `SORT` - Order results
- `LIMIT` - Max number of results

### Frontmatter Fields

Dataview reads YAML frontmatter from your notes:

```yaml
---
type: daily-note
date: 2025-11-24
tags:
  - "#daily"
projects:
  - "[[AI First]]"
energy: high
mood: focused
---
```

**Query these fields:**
```dataview
TABLE energy, mood
FROM "02-cadence/daily/notes"
WHERE energy = "high"
```

### Inline Fields

Add data directly in note content:

```markdown
Today's workout: [duration:: 45 min]
Calories: [calories:: 2200]
```

**Query inline fields:**
```dataview
TABLE duration, calories
FROM "04-personal/health"
WHERE duration > 30
```

---

## Life-OS Dataview Patterns

### Pattern 1: Habit Tracking from Daily Notes

**In daily note:**
```markdown
## 🏋️ Daily Habits

- [x] #habit/exercise Morning run (30 min)
- [x] #habit/meditation Headspace (10 min)
- [ ] #habit/reading
```

**Query habit completion:**
```dataview
TABLE WITHOUT ID
  file.link as "Date",
  length(filter(file.tasks, (t) => contains(t.text, "#habit/exercise") and t.completed)) as "Exercise",
  length(filter(file.tasks, (t) => contains(t.text, "#habit/meditation") and t.completed)) as "Meditation"
FROM "02-cadence/daily/notes"
WHERE file.day >= date(today) - dur(7 days)
SORT file.name DESC
```

### Pattern 2: Project Progress Tracking

**In daily notes:**
```markdown
projects:
  - "[[AI First]]"
  - "[[Life-OS System]]"
```

**Query project mentions:**
```dataview
LIST
FROM "02-cadence/daily/notes"
WHERE contains(projects, "[[AI First]]")
SORT file.name DESC
LIMIT 10
```

### Pattern 3: Weekly Review Aggregation

**Query all inbox items from the week:**
```dataview
TABLE status, created_at
FROM "01-inbox"
WHERE created_at >= date(today) - dur(7 days)
SORT created_at DESC
```

### Pattern 4: Knowledge Base by Tag

**Find all notes about a topic:**
```dataview
TABLE file.mtime as "Last Modified"
FROM #learning OR #technical
SORT file.mtime DESC
LIMIT 20
```

---

## Habit Dashboard Configuration

The `04-personal/growth/habits-dashboard.md` uses these Dataview patterns:

### Current Week Overview

```dataview
TABLE WITHOUT ID
  file.link as "Date",
  choice(exercise, "✅", "⬜") as "Exercise",
  choice(meditation, "✅", "⬜") as "Meditation"
FROM "02-cadence/daily/notes"
WHERE date >= date(today) - dur(7 days)
SORT file.name DESC
```

**What this does:**
- `TABLE WITHOUT ID` - Show table without row IDs
- `file.link` - Clickable link to daily note
- `choice(exercise, "✅", "⬜")` - Show checkmark if true, else empty box
- `WHERE date >= date(today) - dur(7 days)` - Last 7 days only

### Completion Rate Calculation

```dataview
TABLE WITHOUT ID
  "Exercise" as Habit,
  length(filter(rows, (r) => r.exercise = true)) as "Completed",
  length(rows) as "Total Days",
  round((length(filter(rows, (r) => r.exercise = true)) / length(rows)) * 100, 1) + "%" as "Rate"
FROM "02-cadence/daily/notes"
WHERE date >= date(today) - dur(30 days)
```

**What this does:**
- `filter(rows, (r) => r.exercise = true)` - Count days with exercise completed
- `length(rows)` - Total number of daily notes
- `round(..., 1)` - Round percentage to 1 decimal place

---

## Advanced: Streak Tracking (JavaScript)

Dataview JavaScript (DataviewJS) enables more complex calculations like habit streaks.

**Enable DataviewJS:**
1. Settings → Dataview → Enable JavaScript Queries (already done in Step 2)

**Streak calculation example:**

````markdown
```dataviewjs
const pages = dv.pages('"02-cadence/daily/notes"')
  .where(p => p.date >= dv.date('today') - dv.duration('30 days'))
  .sort(p => p.file.name, 'desc');

let currentStreak = 0;
for (let page of pages) {
  if (page.exercise) {
    currentStreak++;
  } else {
    break;
  }
}

dv.paragraph(`**Current Exercise Streak:** ${currentStreak} days 🔥`);
```
````

**Add this to your habits-dashboard.md** for dynamic streak tracking.

---

## Common Issues & Fixes

### Issue 1: Queries Show as Plain Text

**Problem:** Dataview queries appear as code blocks instead of tables.

**Fix:**
1. Check Dataview is enabled: Settings → Community plugins → Dataview (should be ON)
2. Switch to Reading view (Ctrl/Cmd + E)
3. Reload note (close and reopen)

### Issue 2: "No results found"

**Problem:** Query returns empty results.

**Debug steps:**
1. Check folder path: `FROM "02-cadence/daily/notes"` (correct path?)
2. Verify files exist in that folder
3. Check field names match your frontmatter exactly
4. Test simpler query first:
   ```dataview
   LIST
   FROM "02-cadence/daily/notes"
   ```

### Issue 3: Habits Not Showing in Dashboard

**Problem:** Habit dashboard shows empty checkboxes.

**Cause:** Frontmatter fields don't match query field names.

**Fix:**
- Daily note must have fields like `exercise: true` in frontmatter
- OR use inline checkboxes: `- [x] #habit/exercise`
- Check dashboard query uses correct field name

### Issue 4: JavaScript Queries Don't Work

**Problem:** DataviewJS blocks show errors.

**Fix:**
1. Settings → Dataview → Enable JavaScript Queries (toggle ON)
2. Restart Obsidian
3. Check JavaScript syntax (no typos)

---

## Performance Tips

### Keep Queries Efficient

**Good:**
```dataview
FROM "02-cadence/daily/notes"
WHERE date >= date(today) - dur(30 days)
LIMIT 30
```

**Bad (slow):**
```dataview
FROM ""
WHERE contains(file.name, "2025")
```

**Why:** Querying entire vault is slow. Always scope to specific folders.

### Use LIMIT

Always add `LIMIT` to queries that could return many results:

```dataview
LIST
FROM #learning
LIMIT 20
```

### Cache Consideration

Dataview caches query results. If data doesn't update:
1. Close and reopen the note
2. Restart Obsidian (rare)

---

## Integration with Life-OS Workflows

### Morning Ritual Integration

**Before Dataview:**
- Manually check habit streaks
- Manually review progress

**After Dataview:**
- Open habits-dashboard.md during morning ritual
- See automatic completion rates
- Track patterns visually

**Time saved:** 3-5 minutes daily

### Weekly Review Integration

**Use Dataview to aggregate:**
- All inbox items captured this week
- All knowledge notes created this week
- All habit completion rates
- All project mentions in daily notes

**Query for weekly review:**
```dataview
TABLE file.ctime as "Created", status
FROM "01-inbox"
WHERE file.ctime >= date(today) - dur(7 days)
SORT file.ctime DESC
```

---

## Next Steps

1. ✅ Install Dataview (follow Step 1-3 above)
2. ✅ Verify installation with test query
3. ✅ Open `04-personal/growth/habits-dashboard.md`
4. ✅ Start tracking habits in daily notes
5. ✅ Check dashboard after 3-5 days to see patterns

**Optional:**
- Explore Dataview documentation: https://blacksmithgu.github.io/obsidian-dataview/
- Add custom queries to dashboard
- Create project-specific dashboards
- Build knowledge base views

---

## Resources

- **Official Docs:** https://blacksmithgu.github.io/obsidian-dataview/
- **Query Examples:** https://blacksmithgu.github.io/obsidian-dataview/queries/examples/
- **Community Forum:** https://forum.obsidian.md/tag/dataview

---

*Part of Life-OS System - Automate aggregation, eliminate manual tracking, see patterns automatically*
