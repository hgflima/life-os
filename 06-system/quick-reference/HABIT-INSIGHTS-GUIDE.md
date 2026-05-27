---
type: quick-reference
tags: ["#quick-reference", "#habits", "#insights", "#interpretation"]
created: 2025-12-07
---

# Habit Insights Interpretation Guide

**Quick lookup for understanding habit tracking insights and taking action.**

---

## How Insights Work

All insights are generated dynamically from:
1. **`00-index/HABITS.md`** - Defines what to track (single source of truth)
2. **Daily notes frontmatter** - Your actual tracking data
3. **Dashboard DataviewJS** - Pattern detection algorithms
4. **Weekly check-in skill** - Comprehensive analysis and suggestions

**Key principle:** Insights adapt to YOUR configuration. Add/remove habits in HABITS.md and everything auto-updates.

---

## Streak Milestones

Streaks measure consecutive days completing a habit. They build momentum and track consistency.

### Milestone Badges

| Days | Badge | Name | Meaning |
|------|-------|------|---------|
| 3+ | 🌱 | Seed | Initial momentum - You've started! |
| 7+ | 🌿 | Forming | Habit forming - Building the pattern |
| 14+ | 🔥 | Momentum | Strong pattern - Habit taking root |
| 30+ | 💎 | Diamond | Established habit - Part of routine |
| 90+ | 🏆 | Mastery | Lifestyle integration - Automatic |

### How Streaks Are Calculated

**Algorithm:**
1. Start from most recent daily note
2. Count consecutive days backward where `habit: true`
3. Stop at first `habit: false` or missing field
4. Current streak = count from step 2

**Example:**
```
Dec 7: exercise: true   ← Most recent
Dec 6: exercise: true
Dec 5: exercise: true
Dec 4: exercise: false  ← Streak breaks here
Dec 3: exercise: true

Current streak: 3 days (Dec 5-7)
```

### Progress to Next Milestone

Dashboard shows how many days until next milestone:

**Example:**
```
🏋️ Exercise
Current: 5 days 🌿 Forming
Longest: 12 days

*2 more days to 🔥 Momentum (14-day streak)*
```

**Interpretation:** You're 2 days away from hitting 14-day streak (Momentum milestone).

---

## Quantitative Metrics

Metrics track numeric values (sleep hours, energy level, deep work hours).

### Status Indicators

Auto-calculated based on value position in configured min/max range from HABITS.md.

**Formula:**
- **Midpoint** = (min + max) / 2
- **Good threshold** = midpoint + 50% of upper half
- **Bad threshold** = midpoint - 50% of lower half

| Status | Emoji | Meaning |
|--------|-------|---------|
| Good | ✅ | Top 30% of range |
| Okay | ⚠️ | Middle 40% of range |
| Low | ❌ | Bottom 30% of range |
| Not tracked | ⬜ | No data this period |

### Example: Sleep Hours (min=0, max=12)

```
Midpoint: 6 hours
Good threshold: 6 + 50% of (12-6) = 9 hours
Bad threshold: 6 - 50% of (6-0) = 3 hours

Status ranges:
✅ Good: ≥9 hours
⚠️ Okay: 3-9 hours
❌ Low: ≤3 hours
```

**Your data:**
```
Sleep Hours: Avg 7.2 hours ✅
```

**Interpretation:** Average of 7.2 hours is in the Good range (≥9h), so you're sleeping well this week.

### Trend Detection

Compares first half of week vs second half to detect direction.

**Algorithm:**
1. Split week's data into first 3-4 days vs last 3-4 days
2. Calculate average for each half
3. Compare:
   - Increasing: Second half avg > first half avg by ≥10%
   - Decreasing: Second half avg < first half avg by ≥10%
   - Stable: Difference <10%

**Example:**
```
Deep Work Hours:
Mon-Wed avg: 6h
Thu-Sat avg: 3h

Trend: Declining (6h → 3h)
```

**Interpretation:** You started the week strong with deep work but it dropped by 50% toward the end.

---

## Correlation Patterns

Correlations show when two metrics tend to move together.

### Correlation Strength

**Algorithm:**
1. For each day, check if both metrics are above/below their midpoints
2. Count days where both high or both low
3. Correlation rate = (both_high + both_low) / total_days_tracked

| Rate | Strength | Meaning |
|------|----------|---------|
| ≥80% | Strong | Very consistent relationship |
| 70-79% | Moderate | Noticeable pattern |
| <70% | Weak | No clear relationship |

**Only shown if:** ≥70% correlation AND ≥5 days of data

### Example: Sleep vs Energy

```yaml
# HABITS.md config
sleep_hours | Sleep Hours | hours | 0 | 12 | null | health
energy_level | Energy Level | scale | 1 | 10 | null | health
```

**Week's data:**
```
Mon: sleep=8, energy=9   (both high)
Tue: sleep=7, energy=8   (both high)
Wed: sleep=5, energy=4   (both low)
Thu: sleep=9, energy=9   (both high)
Fri: sleep=6, energy=5   (both low)
Sat: sleep=8, energy=9   (both high)
Sun: sleep=7, energy=8   (both high)

Correlation: 7/7 days = 100% aligned
```

**Dashboard shows:**
```
Sleep Hours ↔ Energy Level: Strong correlation (100% aligned)
When sleep ≥7h, energy consistently ≥8/10
```

**Interpretation:** Your sleep directly affects your energy. Prioritizing 7+ hours of sleep reliably boosts energy to 8+/10.

**Action:** Protect sleep hours to maintain high energy levels.

---

## Habit Stacking

Habit stacking identifies habits frequently done together on the same day.

### Stack Rate Calculation

**Algorithm:**
1. Count days where both habits completed
2. Count days where only habit A completed
3. Count days where only habit B completed
4. Stack rate = together / (together + A_only + B_only)

**Only shown if:** ≥5 days together AND ≥50% stack rate

### Example: Morning Routine

```
Exercise + Meditation data:
Together: 4 days (Mon, Tue, Thu, Sat)
Exercise only: 1 day (Fri)
Meditation only: 0 days

Stack rate: 4 / (4 + 1 + 0) = 80%
```

**Dashboard shows:**
```
🏋️ Exercise + 🧘 Meditation: 80% stack rate (4 days together)
Insight: Morning routine working well
```

**Interpretation:** When you exercise, you meditate 80% of the time. This is a strong habit chain.

**Actions:**
- **Leverage the stack:** Use exercise as trigger for meditation
- **Anchor to calendar:** Add "Morning Routine" calendar event to make it external trigger
- **Protect the stack:** If you skip exercise, still do meditation to prevent double-skipping

---

## Weekly Check-in Insights

Weekly check-in skill generates comprehensive analysis based on HABITS.md config.

### Completion Rates

Shows how often you completed each habit (X/7 days).

**Example:**
```
📊 Binary Habits

- 🏋️ Exercise: 5/7 days (71%)
  🔥 5-day streak! 🌿 Forming
- 🧘 Meditation: 3/7 days (43%)
- 📚 Reading: 7/7 days (100%)
  🔥 12-day streak! 🔥 Momentum
- ✍️ Journaling: 2/7 days (29%)
```

**Interpretation:**
- **71% (5/7):** Good consistency, approaching daily habit
- **43% (3/7):** Inconsistent, needs attention or deprioritization
- **100% (7/7):** Perfect week, strong habit
- **29% (2/7):** Low priority or high friction

### AI Suggestions

AI analyzes your data and generates personalized recommendations.

**Suggestion types:**

1. **Capitalize on streaks**
   - **What:** Identify habits close to next milestone
   - **Example:** "You're 2 days away from 14-day reading streak (🔥 Momentum). Keep going!"
   - **Action:** Prioritize habit for next 2 days to hit milestone

2. **Address declining metrics**
   - **What:** Flag metrics trending down >10%
   - **Example:** "Deep work dropped from 6h Monday to 3h Friday. Consider protecting morning blocks earlier in week."
   - **Action:** Review what changed mid-week and adjust

3. **Leverage correlations**
   - **What:** Use strong correlations to improve outcomes
   - **Example:** "Strong sleep-energy correlation detected. Prioritizing sleep ≥7h boosts energy."
   - **Action:** Focus on sleep to indirectly improve energy

4. **Build on stacks**
   - **What:** Strengthen existing habit chains
   - **Example:** "Morning routine (Exercise + Meditation) 80% stack rate. Anchor to calendar event."
   - **Action:** Add calendar reminder to make stack more consistent

5. **Experiment with missing days**
   - **What:** Suggest friction-reducing experiments for low-completion habits
   - **Example:** "Journaling only 2/7 days. Try pairing with reading (67% stack already)."
   - **Action:** Test suggested approach for 1 week

---

## Custom Habits and Metrics

**System automatically includes ANY habit/metric defined in `00-index/HABITS.md`.**

### Adding Custom Habits

**Step 1:** Edit `00-index/HABITS.md`

Add line to Binary Habits section:
```
guitar-practice | Guitar Practice | 🎸 | growth | false
```

**Step 2:** Create new daily note

Frontmatter auto-includes:
```yaml
guitar-practice: false
```

**Step 3:** Track it

```
/life-os:track-habits

[After guitar practice session]

The assistant detects "guitar-practice" automatically
```

**Step 4:** Dashboard updates

Current Week Overview auto-shows new column: `🎸 Guitar Practice`

Streaks section auto-shows: `🎸 Guitar Practice` with milestone tracking

### Adding Custom Metrics

**Step 1:** Edit `00-index/HABITS.md`

Add line to Quantitative Metrics section:
```
water_intake | Water Intake | liters | 0 | 5 | null | health
```

**Step 2:** Create new daily note

Frontmatter includes commented field:
```yaml
# water_intake:  # liters
```

**Step 3:** Log values

**Manual (Obsidian):**
```yaml
water_intake: 2.5
```

**Quick command (Claude Code):**
```
/mi:log water-intake 2.5
```

**Step 4:** Dashboard updates

Quantitative Metrics section auto-creates:

```
### Water Intake

| Date | Water Intake | Status |
|------|--------------|--------|
| [[2025-12-07]] | 2.5 liters | ✅ |

**Average:** 2.5 liters
```

**Step 5:** Weekly insights include it

```
📈 Quantitative Metrics

- Water Intake: Avg 2.3 liters ⚠️
  Trend: Declining (2.8L → 1.8L)
```

**AI suggestion might say:**
```
Water intake dropped 35% this week. Consider:
- Set hourly reminder
- Keep water bottle visible on desk
- Link to existing habit (drink water after meditation)
```

---

## Taking Action on Insights

### Priority Framework

**Focus on:**
1. ✅ **Streaks close to milestones** - Low effort, high motivation payoff
2. ⚠️ **Strong correlations** - Leverage relationships for compound effects
3. 🔥 **High stack rates** - Build on what's working
4. ❌ **Declining trends** - Catch problems early
5. 💡 **Low-friction experiments** - Test improvements for low-completion habits

**Avoid:**
- Trying to fix everything at once (pick 1-2 focus areas)
- Forcing habits that consistently fail (might not matter to you)
- Ignoring successful patterns (celebrate and protect what works)

### Decision Matrix

| Insight Type | Priority | Action Timeline | Effort |
|--------------|----------|-----------------|--------|
| 2 days to milestone | 🔥 High | This week | Low |
| Strong correlation (≥80%) | 🔥 High | Ongoing | Low |
| Declining metric (>20% drop) | ⚠️ Medium | This week | Medium |
| Habit stack ≥70% | ✅ Low | Next month | Low |
| Low completion (<30%) | ⏸️ Review | Monthly review | N/A |

### Example: Weekly Action Plan

**From insights:**
```
📊 Binary Habits:
- 📚 Reading: 5/7 days, 12-day streak 🔥 Momentum

📈 Quantitative Metrics:
- Sleep ↔ Energy: 85% correlation (strong)
- Deep Work: Declining (6h → 3h)

🔍 Patterns:
- Exercise + Meditation: 80% stack rate
```

**Action plan:**
```
This Week:
1. 🔥 Priority: Read 2 more days to hit 14-day streak (Momentum milestone)
2. ⚠️ Investigate: What changed Thu/Fri that reduced deep work?
3. ✅ Protect: Maintain sleep ≥7h to keep energy high

Next Week:
4. 💡 Experiment: Add calendar event "Morning Routine" to anchor Exercise+Meditation stack
```

---

## Interpreting "No Data" or Empty Insights

### Why You Might See Empty Sections

**Streaks section empty:**
- No habits tracked yet
- All habits have 0-day streaks (none completed consecutively)
- **Action:** Start tracking any habit today

**Correlations empty:**
```
*No significant correlations detected yet. Track metrics for 5+ days to see patterns.*
```
- Need ≥5 days of data for both metrics
- Correlation rate <70% (no clear relationship)
- **Action:** Continue tracking for full week

**Habit stacking empty:**
```
*No habit stacks detected yet. Complete multiple habits on same day to build stacks.*
```
- No two habits completed together ≥5 days
- **Action:** Try pairing habits intentionally (morning exercise + meditation)

**Milestone progress empty:**
- No current streaks ≥1 day
- **Action:** Complete any habit today to start streak

### This Is Normal

**System tolerates:**
- Skipped days
- Weeks with no tracking
- Missing data for specific metrics

**No guilt design:** Empty insights = opportunity to start fresh, not failure.

---

## Advanced Pattern Recognition

### Multi-Week Patterns

After 4+ weeks of tracking, weekly check-ins reveal:

**Seasonal patterns:**
```
Weekly completion rates:
Week 1: Exercise 71% (5/7)
Week 2: Exercise 57% (4/7)
Week 3: Exercise 86% (6/7)
Week 4: Exercise 71% (5/7)

Pattern: Dip in Week 2 (mid-month stress?)
```

**Cyclical trends:**
```
Energy levels:
Week 1: Avg 8.2
Week 2: Avg 7.1
Week 3: Avg 8.5
Week 4: Avg 7.3

Pattern: Energy oscillates, peaks odd weeks
```

**Improvement trajectories:**
```
Meditation completion:
Week 1: 29% (2/7)
Week 2: 43% (3/7)
Week 3: 57% (4/7)
Week 4: 71% (5/7)

Trend: Steady improvement, habit forming
```

### Cross-Domain Correlations

**Work stress ↔ Personal habits:**
```
Week 1: High work meetings (12) → Low exercise (2/7)
Week 2: Moderate meetings (6) → Good exercise (5/7)

Potential correlation: Work intensity affects personal habits
```

**Project progress ↔ Energy:**
```
AI First project: 3 wins this week
Energy level: Avg 9/10

Potential boost: Professional wins energize you
```

---

## Troubleshooting

### "My streak reset but I didn't skip!"

**Possible causes:**
1. Frontmatter field missing in daily note (check: `habit: true` exists)
2. Typo in habit_id (check: matches HABITS.md exactly)
3. Daily note from that day doesn't exist

**Fix:**
1. Read daily note from "skipped" day
2. Verify frontmatter has `{habit_id}: true`
3. If missing, add it manually
4. Dashboard will recalculate on next refresh

### "Correlation shows but doesn't make sense"

**Example:** High coffee intake ↔ Low productivity (counterintuitive)

**Possible interpretations:**
- Correlation ≠ causation (both caused by third factor: stress)
- Reverse causation (low productivity days → drink more coffee to compensate)
- Spurious correlation (coincidence, needs more data)

**Action:** Review individual days to understand context

### "Stack rate seems wrong"

**Example:** Exercise + Meditation shows 100% but I don't always do both

**Possible causes:**
1. Small sample size (only 2-3 days total)
2. Only counting days where at least one occurred
3. Recent pattern, not historical

**Check:**
- Look at actual days counted: "4 days together"
- Review individual daily notes to verify
- Need ≥7 days for reliable stack detection

### "Metric shows Good but feels bad"

**Example:** Sleep Hours Avg 7.2h ✅ but you feel exhausted

**Possible issues:**
1. Range misconfigured in HABITS.md (adjust max to 10h if 12h unrealistic)
2. Quality ≠ quantity (7h broken sleep vs 7h deep sleep)
3. Individual variation (you might need 8.5h, not 7h)

**Action:**
- Adjust HABITS.md range to match YOUR optimal
- Add `sleep_quality` custom metric (scale 1-10)
- Cross-reference with `energy_level` correlation

---

## Quick Reference Card

**Copy this to your daily note for quick lookups:**

```markdown
## Habit Insights Quick Reference

**Streak Milestones:**
🌱 Seed (3d) → 🌿 Forming (7d) → 🔥 Momentum (14d) → 💎 Diamond (30d) → 🏆 Mastery (90d)

**Metric Status:**
✅ Good (top 30%) | ⚠️ Okay (middle 40%) | ❌ Low (bottom 30%)

**Correlation Strength:**
≥80% Strong | 70-79% Moderate | <70% Weak

**Action Priority:**
1. Streaks close to milestones (2-3 days away)
2. Strong correlations (≥80%)
3. Declining trends (>20% drop)
4. High stack rates (≥70%)
5. Low-completion experiments (<30%)

**Need More Data:**
- Correlations: ≥5 days both metrics
- Stacks: ≥5 days together
- Trends: ≥7 days tracked
```

---

## Philosophy

**Insights are signals, not mandates.**

- Data shows patterns, you decide what matters
- Strong correlation = opportunity, not obligation
- Low completion might mean "doesn't matter to me" (that's valid)
- Streaks build momentum but breaking them isn't failure
- Use insights to inform experiments, not create guilt

**Your system, your rules.**

The config-driven architecture means you control:
- What to track (add/remove in HABITS.md)
- What ranges are "good" (adjust min/max)
- What milestones celebrate (edit milestone thresholds)
- What correlations matter (you interpret significance)

**Good enough > perfect.**

- 5/7 days (71%) is excellent consistency
- Missing metrics some days is fine
- Not every insight needs action
- System tolerates real life

---

*Part of 06-system/quick-reference/ | Life-OS System*
