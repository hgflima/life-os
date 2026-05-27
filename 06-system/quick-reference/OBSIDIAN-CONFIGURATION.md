# Obsidian Configuration

## Active Plugins

**Daily Notes:**
- Config: `.obsidian/daily-notes.json`
- Folder: `02-cadence/daily/notes`
- Template: `06-system/templates/daily-note-template.md`
- Hotkey: Ctrl/Cmd + D
- Date format: YYYY-MM-DD

**Templater:**
- Plugin location: `.obsidian/plugins/templater-obsidian/`
- Used for dynamic template variables: `{{date:YYYY-MM-DD}}`

**Dataview:**
- Plugin location: `.obsidian/plugins/dataview/`
- Used for querying and displaying metadata across notes
- Setup guide: [[dataview-setup|Dataview setup guide]]

**Full Calendar:**
- Plugin location: `.obsidian/plugins/obsidian-full-calendar/`
- Config: `.obsidian/plugins/obsidian-full-calendar/data.json`
- Calendar directory: `04-personal/calendar/` (single source of truth)
- Subfolders: `personal/` (green), `liber/` (purple), `rv/` (blue)
- Used for: Visual daily planning, time-blocking, meeting management

## Full Calendar Format (Critical)

**YAML format requirements:**
- Values: NO quotes (`title: Event` NOT `title: "Event"`)
- Filenames: Use SPACES (`2025-11-27 Event.md` NOT `2025-11-27-event.md`)
- `completed` field: Use `false` not `null`
- Required fields: title, allDay, startTime, endTime, date, completed

**Event file template:**
```yaml
---
title: Meeting Title
allDay: false
startTime: 09:30
endTime: 11:30
date: 2025-11-27
completed: false
---
```

**Color configuration:**
Defined in `.obsidian/plugins/obsidian-full-calendar/data.json` via `calendarSources` array:
- personal: hsl(140, 70%, 55%) — Green
- liber: hsl(258, 88%, 66%) — Purple
- rv: hsl(200, 70%, 60%) — Blue

## Frontmatter Standards

Reference: [[FRONTMATTER-CHEATSHEET]]

**Required fields (all notes):**
- `type`: Note type (daily-note, daily-brief, weekly-checkin, inbox-item, learning-note, permanent-note)
- `date`: Creation date (YYYY-MM-DD)
- `tags`: Array of tags

**Common optional fields:**
- `status`: Item status (captured, processing, processed)
- `projects`: Related projects
- `energy`: Energy level (for daily notes)
- `mood`: Mood tracking (for daily notes)
