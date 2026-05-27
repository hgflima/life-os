# /life-os:log-habits - Quick Metric Logging

**Purpose:** Log quantitative metrics in <30 seconds

**Usage:**
```
/life-os:log-habits sleep 7.5
/life-os:log-habits energy 8
/life-os:log-habits deep-work 4
/life-os:log-habits exercise-duration 45
```

## Workflow

### Phase 0: Load Metric Configuration (5s)

**MANDATORY FIRST STEP** - Execute before metric logging.

#### Step 0.1: Read HABITS.md

1. Read `00-index/HABITS.md` using Read tool
2. Parse quantitative metrics section (lines matching `^[a-z_]+ \|`)
3. Extract metric data:
   - Split each line by `|`
   - Trim whitespace
   - Extract: metric_id (parts[0]), display_name (parts[1]), unit (parts[2]), min (parts[3]), max (parts[4])

4. Store in memory for this session:
   - `availableMetrics = [{id: 'sleep_hours', name: 'Sleep Hours', unit: 'hours', min: 0, max: 12}, ...]`
   - `metricUnits = {'sleep_hours': 'hours', 'energy_level': 'scale', ...}`
   - `metricRanges = {'sleep_hours': {min: 0, max: 12}, ...}`

**Error handling:**
- If HABITS.md missing: Show error "Config file not found. Create 00-index/HABITS.md first."
- If parse error: Show clear error message
- Continue only if config loaded successfully

---

### Step 1: Parse User Input (5s)

**Input format:** `/life-os:log-habits {metric_id} {value}`

**Examples:**
- `/life-os:log-habits sleep 7.5` → metric: 'sleep_hours', value: 7.5
- `/life-os:log-habits energy 8` → metric: 'energy_level', value: 8
- `/life-os:log-habits deep-work 4` → metric: 'deep_work_hours', value: 4
- `/life-os:log-habits exercise-duration 45` → metric: 'exercise_duration', value: 45

**Parsing logic:**

1. Extract metric keyword and value from user input
2. Normalize metric keyword:
   - Remove hyphens: "deep-work" → "deep_work"
   - Try partial matching: "sleep" → "sleep_hours"
   - Match metric_id from config

**Validation:**

1. Check if metric exists in availableMetrics
   - If not found: Show error with available metrics list

2. Check if value is numeric
   - If not numeric: Show error "Value must be a number"

3. Check if value within min/max range from config
   - If out of range: Show warning (but allow logging)
   - Example: `⚠️ sleep_hours: 15 exceeds max (12). Continue anyway? Sleep data can be unusual.`

**User Decision for out-of-range:**
- Offer choice: `[Yes, log it] [No, change value]`
- If "Yes": Continue with value as-is
- If "No": Prompt for new value

---

### Step 2: Find Today's Daily Note (5s)

1. Get today's date (YYYY-MM-DD format)
2. Look for `02-cadence/daily/notes/{today}.md`
3. If not found:
   - Show message: "Today's daily note not found. Create it first with /life-os:start-day"
   - Stop workflow
4. Read file using Read tool

---

### Step 3: Update Frontmatter (10s)

**Find metric field in frontmatter:**

1. Search frontmatter for `{metric_id}:`
2. Three scenarios:

**Scenario A: Field exists with value**
```yaml
sleep_hours: 6.0
```
→ Update value:
```yaml
sleep_hours: 7.5
```

**Scenario B: Field exists but commented**
```yaml
# sleep_hours:  # hours
```
→ Uncomment and set value:
```yaml
sleep_hours: 7.5
```

**Scenario C: Field completely missing**
→ Add field at end of frontmatter (before closing `---`):
```yaml
sleep_hours: 7.5
```

**Use Edit tool for update:**
- For Scenario A: Replace old value with new value
- For Scenario B: Replace entire commented line with active field
- For Scenario C: Add new line before `---`

**IMPORTANT:** Value must be numeric only (no units)
- Correct: `sleep_hours: 7.5`
- Wrong: `sleep_hours: "7.5h"`

---

### Step 4: Celebrate & Loop (5s)

**Show confirmation:**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Metric Logged!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 {display_name}: {value} {unit}

✓ Added to today's note
✓ Dashboard will update

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Log another metric?

[Yes] [No, I'm done]
```

**Loop behavior:**

- If "Yes": Return to Step 1 (keep config in memory, no reload)
- If "No": Exit workflow

**Total time:** 20-30 seconds per metric

---

## ADHD Optimizations

- **Single command syntax** (no menus, no multi-step prompts)
- **Immediate validation** (clear errors before saving)
- **Auto-loop for batch logging** (log multiple metrics in one session)
- **Skip option always available** ("No, I'm done")
- **Visual confirmation** (celebration message reinforces success)
- **No cognitive load** (validation automatic, ranges from config)

---

## Examples

```
User: /life-os:log-habits sleep 7.5

📊 Log Metric

✓ Detected: Sleep Hours
✓ Value: 7.5 hours
✓ Range: 0-12 hours (valid)

Confirm?

[Yes] [No, change value]
```

```
User: /life-os:log-habits energy 8

📊 Log Metric

✓ Detected: Energy Level
✓ Value: 8/10
✓ Range: 1-10 (valid)

Confirm?

[Yes] [No, change value]
```

```
User: /life-os:log-habits sleep 15

📊 Log Metric

⚠️ Sleep Hours: 15 hours exceeds max (12)

This seems unusual. Sleep data can vary.

Continue anyway?

[Yes, log it] [No, change value]
```

---

## Error Messages

**Metric not found:**
```
❌ Metric 'xyz' not configured.

Available metrics:
- sleep_hours (hours, 0-12)
- energy_level (scale, 1-10)
- deep_work_hours (hours, 0-8)
- exercise_duration (minutes, 0-300)

Add custom metrics in 00-index/HABITS.md
```

**Value not numeric:**
```
❌ Value must be a number.

Example: /life-os:log-habits sleep 7.5

Try again?

[Yes] [Cancel]
```

**Daily note missing:**
```
❌ Today's daily note not found.

Create it first with:

/life-os:start-day

[Create now] [Cancel]
```

---

## Integration

- **Reads from:** `00-index/HABITS.md` (zero hardcoding)
- **Validates against:** Configured min/max ranges
- **Updates:** Today's daily note frontmatter
- **Dashboard:** Auto-reflects changes (DataviewJS queries)

---

## Advanced Features

**Partial matching:**
- `sleep` → matches `sleep_hours`
- `energy` → matches `energy_level`
- `deep` → matches `deep_work_hours`
- `exercise` → matches `exercise_duration`

**Batch logging:**
```
User: /life-os:log-habits sleep 7.5
[Success]

Log another metric? → Yes

User: /life-os:log-habits energy 8
[Success]

Log another metric? → Yes

User: /life-os:log-habits deep-work 4
[Success]

Log another metric? → No, I'm done
```

**Custom metrics support:**
```
User adds to HABITS.md:
water_intake | Water Intake | liters | 0 | 5 | null | health

User: /life-os:log-habits water-intake 2.5
[Success - auto-detected from config]
```

---

## Notes

- **Timing:** <30s per metric (target maintained)
- **Config-driven:** All metrics from HABITS.md
- **Validation:** Range checking with override option
- **User control:** Can log unusual values if intentional
- **Forward compatible:** New metrics in config auto-work
- **Backward compatible:** Old notes without metrics still work

---

*Part of Life-OS Phase 2: Quantitative Metrics Tracking*
