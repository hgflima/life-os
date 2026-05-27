---
version: 1.0
created_at: "{{date_created}}"
updated_at: "{{date_updated}}"
---

# Habit Tracking Configuration

This file is the **single source of truth** for all habit tracking in Life-OS.

All tools read from this file:
- `/life-os:track-habits` - Determines which habits to track
- `/life-os:log-habits` - Determines which metrics to accept
- `06-system/templates/daily-note-template.md` - Auto-generates frontmatter fields
- `04-personal/growth/habits-dashboard.md` - Auto-generates queries

## How to Use

<!-- TODO: Adicione seus próprios hábitos/métricas seguindo o formato abaixo. Os exemplos com {{...}} são placeholders — substitua pelos seus valores. -->

**Add a new binary habit:**
```
{{habit_id}} | {{display_name}} | {{emoji}} | {{category}} | false
```

**Add a new metric:**
```
{{metric_id}} | {{display_name}} | {{unit}} | {{min}} | {{max}} | null | {{category}}
```

**Categories:** health, growth, productivity, custom

---

## Binary Habits
# Format: habit_id | display_name | emoji | category | default
# habit_id: lowercase-with-dashes (used in frontmatter)
# default: false (uncompleted) or true (auto-complete)
#
# Os exemplos abaixo são um ponto de partida comum. Edite, remova ou adicione
# conforme sua rotina. Comente uma linha com `#` para desativar sem perder histórico.

exercise | Exercise | 🏋️ | health | false
meditation | Meditation | 🧘 | health | false
reading | Reading | 📚 | growth | false
journaling | Journaling | ✍️ | growth | false
daily-plan | Daily Planning | 🎯 | productivity | false
daily-review | Daily Review | 🌙 | productivity | false

---

## Quantitative Metrics
# Format: metric_id | display_name | unit | min | max | default | category
# metric_id: lowercase_with_underscores (used in frontmatter)
# default: null (optional) or numeric (auto-populate)

sleep_hours | Sleep Hours | hours | 0 | 12 | null | health
energy_level | Energy Level | scale | 1 | 10 | null | health
deep_work_hours | Deep Work | hours | 0 | 8 | null | productivity

---

## Notes

- **Adding habits:** Just add a line, tools auto-detect on next run
- **Removing habits:** Comment out line with `#` (preserves history)
- **Renaming:** Change display_name only (keep habit_id same for backward compat)
- **Ordering:** Dashboard displays in this file's order

**ADHD-friendly:** Simple text format, no complex syntax, comments allowed
