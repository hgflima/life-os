---
type: daily-note
date: 1970-01-01
tags:
  - "#daily"
  - "#life-os"
projects:
  - "[[Life-OS System]]"
energy:
mood:
# Habit Tracking (auto-populated from 00-index/HABITS.md)
# DO NOT manually edit this section - managed by config file
# To add/remove habits, edit 00-index/HABITS.md
<%*
// Read and parse HABITS.md
try {
  const habitsFile = tp.file.find_tfile("00-index/HABITS.md");
  const content = await app.vault.read(habitsFile);

  // Parse binary habits (lines with format: id | name | emoji | category | default)
  const habitLines = content.split('\n')
    .filter(line => line.match(/^[a-z-]+ \|/))
    .map(line => {
      const parts = line.split('|').map(p => p.trim());
      return {id: parts[0], default: parts[4]};
    });

  // Generate frontmatter fields
  habitLines.forEach(h => {
    tR += `${h.id}: ${h.default}\n`;
  });

} catch (error) {
  // Fallback to defaults if HABITS.md missing or error
  tR += "exercise: false\n";
  tR += "meditation: false\n";
  tR += "reading: false\n";
  tR += "journaling: false\n";
  tR += "daily-plan: false\n";
}
%>
# Quantitative Metrics (auto-populated from 00-index/HABITS.md)
# Optional - uncomment to enable tracking
<%*
try {
  const habitsFile = tp.file.find_tfile("00-index/HABITS.md");
  const content = await app.vault.read(habitsFile);

  // Parse metrics (lines with format: id | name | unit | min | max | default | category)
  const metricLines = content.split('\n')
    .filter(line => line.match(/^[a-z_]+ \|/))
    .map(line => {
      const parts = line.split('|').map(p => p.trim());
      return {id: parts[0], unit: parts[2]};
    });

  // Generate commented fields with metadata
  metricLines.forEach(m => {
    tR += `# ${m.id}:  # ${m.unit}\n`;
  });

} catch (error) {
  // Fallback to defaults if HABITS.md missing or error
  tR += "# sleep_hours:  # hours\n";
  tR += "# energy_level:  # scale\n";
  tR += "# deep_work_hours:  # hours\n";
  tR += "# exercise_duration:  # minutes\n";
}
%>
---

# [Title Here]

## 🌅 Morning Intention
*What matters most today? (One sentence)*



## 🧠 Brain Dump
*5-10 min mind clearing - get everything out of your head*

-
-
-

## 🎯 Top 3 Priorities
*Focus over overwhelm - what moves the needle?*

1. [ ]
2. [ ]
3. [ ]

## 🏢 Professional Context
*5-min morning loading - which company? what's the focus? (After personal morning ritual)*

### Today's Company Focus
*Which company(ies) am I working with today?*

- [ ] {{company}}
- [ ] {{company-2}}

### {{company}}
**Today's Focus**: *One priority for this company*

**Meetings**:
- [ ] [[yyyy-mm-dd-meeting-title]] @ time

**Quick Wins**:
-

### {{company-2}}
**Today's Focus**: *One priority for this company*

**Meetings**:
- [ ] [[yyyy-mm-dd-meeting-title]] @ time

**Quick Wins**:
-

**Context Switch Time**: *If switching companies today, when?*

---

## 🏋️ Daily Habits
*Track where you already are - zero friction*

<%*
// Generate dynamic habit checkboxes from HABITS.md
try {
  const habitsFile = tp.file.find_tfile("00-index/HABITS.md");
  const content = await app.vault.read(habitsFile);

  // Parse binary habits
  const habitLines = content.split('\n')
    .filter(line => line.match(/^[a-z-]+ \|/))
    .map(line => {
      const parts = line.split('|').map(p => p.trim());
      return {id: parts[0]};
    });

  // Generate checkboxes
  habitLines.forEach(h => {
    tR += `- [ ] #habit/${h.id}\n`;
  });

} catch (error) {
  // Fallback to defaults if HABITS.md missing
  tR += "- [ ] #habit/daily-plan\n";
  tR += "- [ ] #habit/exercise\n";
  tR += "- [ ] #habit/meditation\n";
  tR += "- [ ] #habit/reading\n";
  tR += "- [ ] #habit/journaling\n";
}
%>

## 🏆 Wins Today
*Track progress - any size counts*

-
-
-

## 🌙 Evening Reflection
*What did I learn today?*



---

## 🔗 Project Context

### {{project}} ({{company}})


### {{project-2}} ({{company-2}})


### Life-OS System


---

## 📊 Daily Metrics
- Screen time:
- Deep work blocks:
- Energy pattern:

---

*Created with Life-OS Daily Capture System*
