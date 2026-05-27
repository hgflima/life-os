---
type: guide
tags:
  - "#guide"
  - "#obsidian"
  - "#setup"
created: 2025-11-21
---

# Obsidian Daily Notes Plugin Setup

*Complete configuration guide for your Life-OS daily capture system*

---

## Prerequisites

✅ Obsidian installed
✅ Life-OS vault open (`<seu-vault-life-os>`)
✅ Template file created (`06-system/templates/daily-note-template.md`)

---

## Step 1: Enable Daily Notes Core Plugin

**Core plugins are built into Obsidian - no installation needed.**

1. Open Obsidian Settings
   - Click gear icon (⚙️) in bottom-left corner
   - Or use hotkey: `Ctrl/Cmd + ,`

2. Navigate to **Core plugins** (left sidebar)

3. Find **Daily notes** in the list

4. Toggle it **ON** (switch should turn purple)

**Visual confirmation:** You'll see new ribbon icon (calendar with dot) in left sidebar.

---

## Step 2: Configure Daily Notes Settings

Still in Settings, click on **Daily notes** in the left sidebar (under "Plugin options").

### Configuration:

**1. New file location**
```
02-cadence/daily/notes
```
- This tells Obsidian where to create daily notes
- Creates folder automatically if it doesn't exist
- ⚠️ No leading slash, no trailing slash

**2. Template file location**
```
06-templates/daily-note-template.md
```
- Path to your template file
- Relative to vault root
- ⚠️ Include the `.md` extension

**3. Date format**
```
YYYY-MM-DD
```
- This creates files like `2025-11-21.md`
- Standard ISO format (sorts correctly)
- Matches Obsidian convention

**4. Open daily note on startup** (Optional)
- Toggle **OFF** if you want manual control
- Toggle **ON** if you want to see today's note when Obsidian opens
- **Recommendation for ADHD:** Turn ON (automatic trigger = habit formation)

**5. Folder for new daily notes** (Should auto-populate)
- Should show: `02-cadence/daily/notes`
- If blank, type it in

---

## Step 3: Set Up Keyboard Shortcuts

**Why shortcuts matter for ADHD:** Reduce friction = increase consistency.

### Essential Shortcuts:

1. Open **Settings** → **Hotkeys** (left sidebar)

2. Search for: **Daily notes: Open today's daily note**
   - Click the input field
   - Press your preferred shortcut
   - **Recommended:** `Ctrl/Cmd + D` (D for Daily)
   - Alternative: `Ctrl/Cmd + Shift + D`

3. Search for: **Daily notes: Open tomorrow's daily note**
   - Optional, but useful for planning
   - **Recommended:** `Ctrl/Cmd + Shift + T` (T for Tomorrow)

4. Search for: **Daily notes: Open yesterday's daily note**
   - Useful for reviewing past notes
   - **Recommended:** `Ctrl/Cmd + Shift + Y` (Y for Yesterday)

**Quick capture workflow:**
- Create new note in `01-inbox/` folder
- Use template: `inbox-item-template.md`
- Name: `{type}-{slug}-yyyy-mm-dd.md`
- Add your content
- Save and close
- Back to work

**Alternative (for brain dump):**
- `Ctrl/Cmd + D` → Opens today's note
- Add to **Brain Dump** section (for morning thoughts)
- Close and continue

---

## Step 4: Test Your Setup

Let's verify everything works:

### Test 1: Create Today's Note

1. Use your hotkey: `Ctrl/Cmd + D`
   - Or click the calendar icon in left ribbon
   - Or use Command Palette: `Ctrl/Cmd + P` → type "daily note"

2. **Expected result:**
   - New file created: `02-cadence/daily/notes/2025-11-21.md`
   - Template automatically applied
   - File opens in editor

3. **Check the note:**
   - ✅ YAML frontmatter has today's date
   - ✅ All sections visible (Morning Intention, Brain Dump, etc.)
   - ✅ Project links present

### Test 2: Quick Capture

1. Close today's note
2. Do some other work (open different note or file)
3. Press `Ctrl/Cmd + D` again
4. **Expected result:** Today's note opens instantly (doesn't create duplicate)

### Test 3: Check File Location

1. Open File Explorer in Obsidian (left sidebar)
2. Navigate to `02-cadence/daily/notes/`
3. **Expected result:** Today's note is there

---

## Step 5: Optional Enhancements

### A. Templater Plugin (Advanced)

**What it does:** More powerful templating than core Templates plugin.

**Benefits:**
- Dynamic date insertion (e.g., `{{date:YYYY-MM-DD}}`)
- Cursor positioning
- JavaScript in templates
- More complex automation

**Do you need it now?** No. Start with core Daily Notes plugin first.

**When to consider:** If you want advanced template features later.

### B. Calendar Plugin (Visual Daily Note Navigation)

**What it does:** Adds a calendar view to sidebar.

**Benefits:**
- Visual navigation of daily notes
- See which days have notes
- Click date to open/create note
- Monthly overview

**Installation:**
1. Settings → Community plugins → Browse
2. Search "Calendar"
3. Install + Enable

**Not required, but nice to have.**

### C. Periodic Notes Plugin (Weekly/Monthly Notes)

**What it does:** Extends daily notes to weekly, monthly, quarterly notes.

**When you need it:** Task 3 (Weekly Reviews)

**Not needed yet.** Focus on daily habit first.

---

## Troubleshooting

### Issue: Template not applied to new notes

**Cause:** Template path incorrect.

**Fix:**
1. Settings → Daily notes
2. Check "Template file location"
3. Should be: `06-system/templates/daily-note-template.md`
4. Try creating new note

### Issue: Notes created in wrong folder

**Cause:** Folder path incorrect.

**Fix:**
1. Settings → Daily notes
2. Check "New file location"
3. Should be: `02-cadence/daily/notes` (no slashes)
4. Delete test note, try again

### Issue: Hotkey doesn't work

**Cause:** Conflict with existing hotkey.

**Fix:**
1. Settings → Hotkeys
2. Search for your chosen combination
3. If multiple commands use it, reassign
4. Try a different combination

### Issue: Daily Notes plugin not visible

**Cause:** Core plugin not enabled.

**Fix:**
1. Settings → Core plugins
2. Find "Daily notes"
3. Toggle ON
4. Restart Obsidian

### Issue: Template file not found

**Cause:** File doesn't exist or wrong path.

**Fix:**
1. Close Obsidian
2. Navigate to vault in file system
3. Verify `06-system/templates/daily-note-template.md` exists
4. Open Obsidian
5. Reconfigure template path

---

## Integration with Life-OS Workflow

### Morning Ritual
1. Open Obsidian
2. `Ctrl/Cmd + D` → Today's note opens
3. Follow DAILY-RITUAL.md guide (5 min)

### Throughout Day
1. Quick thought? Create new item in `01-inbox/`
2. Use `inbox-item-template.md`
3. Save and close
4. Back to work

**Alternative for quick notes:**
- `Ctrl/Cmd + D` → Today's note
- Add to **Brain Dump** section

### Evening Ritual
1. `Ctrl/Cmd + D` → Today's note
2. Log wins, reflect (5 min)
3. No processing - save for morning when fresh

### Weekly Review (Task 5)
1. Review past week's daily notes
2. Extract patterns, insights
3. Process accumulated `01-inbox/` items (status: processing)

---

## ADHD-Specific Tips

### Reduce friction:
- ✅ Memorize one hotkey: `Ctrl/Cmd + D`
- ✅ Use ribbon icon if you forget hotkey
- ✅ Pin daily notes folder in File Explorer

### Build the habit:
- ✅ Enable "Open daily note on startup"
- ✅ Close other notes (daily note = first thing you see)
- ✅ Set calendar reminders (morning + evening)

### Prevent overwhelm:
- ✅ Don't customize template yet (use it first)
- ✅ Don't install extra plugins yet (start simple)
- ✅ Don't compare to others' systems (yours is unique)

### When you forget:
- ✅ Just open today's note and start now
- ✅ Don't retroactively create past notes (forward focus)
- ✅ Reset, don't guilt spiral

---

## Quick Reference Card

**Print or save this:**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
      LIFE-OS DAILY NOTES SETUP
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📍 Daily notes location:
   02-cadence/daily/notes/

📄 Template location:
   06-templates/daily-note-template.md

⌨️  Essential hotkey:
   Ctrl/Cmd + D → Open today's note

⏰ Daily rhythm:
   🌅 Morning: 5 min setup
   📥 Throughout: Quick capture
   🌙 Evening: 5 min review

📖 Full workflow guide:
   06-templates/DAILY-RITUAL.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Next Steps

✅ Daily Notes plugin configured
✅ Template connected
✅ Hotkeys set
✅ Test successful

**Now:**
1. Read [[DAILY-RITUAL]] guide
2. Set up calendar reminders ([[CALENDAR-SETUP]])
3. Start tomorrow morning with first daily note

**Remember:** Building a habit takes 7 days. Just show up.

---

*Part of Life-OS System - Task 2: Establish Daily Capture Ritual*
