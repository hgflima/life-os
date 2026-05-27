# HABITS.md Config Parser

Use this in all tools that need habit/metric configuration.

## Usage

1. Read `00-index/HABITS.md`
2. Parse binary habits section (lines starting with lowercase, contains `|`)
3. Parse metrics section (lines starting with lowercase_underscore, contains `|`)
4. Return structured data

## Output Format

```javascript
{
  habits: [
    {id: 'exercise', name: 'Exercise', emoji: '🏋️', category: 'health', default: false},
    {id: 'meditation', name: 'Meditation', emoji: '🧘', category: 'health', default: false}
  ],
  metrics: [
    {id: 'sleep_hours', name: 'Sleep Hours', unit: 'hours', min: 0, max: 12, default: null, category: 'health'}
  ]
}
```

## Error Handling

- File missing → return empty arrays + warning
- Line malformed → skip line + warning
- Invalid type → skip line + warning

## Example Integration

```markdown
### Step 1: Load habit config

1. Read `00-index/HABITS.md`
2. Parse using logic above
3. Store in memory for this session
4. Use `habits[]` and `metrics[]` throughout workflow
```

## Parsing Logic

### Binary Habits Section

**Pattern:** Lines matching `^[a-z-]+ \|` (habit_id starts with lowercase letter or hyphen, contains pipe)

**Example line:**
```
exercise | Exercise | 🏋️ | health | false
```

**Parse steps:**
1. Split line by `|`
2. Trim whitespace from each part
3. Extract:
   - `parts[0]` = habit_id (e.g., "exercise")
   - `parts[1]` = display_name (e.g., "Exercise")
   - `parts[2]` = emoji (e.g., "🏋️")
   - `parts[3]` = category (e.g., "health")
   - `parts[4]` = default (e.g., "false")

### Quantitative Metrics Section

**Pattern:** Lines matching `^[a-z_]+ \|` (metric_id with underscores, contains pipe)

**Example line:**
```
sleep_hours | Sleep Hours | hours | 0 | 12 | null | health
```

**Parse steps:**
1. Split line by `|`
2. Trim whitespace from each part
3. Extract:
   - `parts[0]` = metric_id (e.g., "sleep_hours")
   - `parts[1]` = display_name (e.g., "Sleep Hours")
   - `parts[2]` = unit (e.g., "hours")
   - `parts[3]` = min (e.g., "0")
   - `parts[4]` = max (e.g., "12")
   - `parts[5]` = default (e.g., "null")
   - `parts[6]` = category (e.g., "health")

## Implementation Examples

### Templater (JavaScript)

```javascript
// Read file
const habitsFile = tp.file.find_tfile("00-index/HABITS.md");
const content = await app.vault.read(habitsFile);

// Parse binary habits
const habitLines = content.split('\n')
  .filter(line => line.match(/^[a-z-]+ \|/))
  .map(line => {
    const parts = line.split('|').map(p => p.trim());
    return {
      id: parts[0],
      name: parts[1],
      emoji: parts[2],
      category: parts[3],
      default: parts[4] === 'true'
    };
  });

// Parse metrics
const metricLines = content.split('\n')
  .filter(line => line.match(/^[a-z_]+ \|/))
  .map(line => {
    const parts = line.split('|').map(p => p.trim());
    return {
      id: parts[0],
      name: parts[1],
      unit: parts[2],
      min: parseFloat(parts[3]),
      max: parseFloat(parts[4]),
      default: parts[5] === 'null' ? null : parseFloat(parts[5]),
      category: parts[6]
    };
  });
```

### DataviewJS (Obsidian)

```javascript
// Read file
const content = await dv.io.load("00-index/HABITS.md");

// Parse binary habits
const habits = content.split('\n')
  .filter(line => line.match(/^[a-z-]+ \|/))
  .map(line => {
    const parts = line.split('|').map(p => p.trim());
    return {id: parts[0], name: parts[1], emoji: parts[2]};
  });

// Use habits array
habits.forEach(h => {
  dv.header(3, h.emoji + " " + h.name);
  // ... query logic
});
```

### Claude Code (Markdown workflow)

```markdown
### Step 0: Load Habit Configuration

1. Read `00-index/HABITS.md` using Read tool
2. Parse content:
   - Filter lines matching `^[a-z-]+ \|` for habits
   - Filter lines matching `^[a-z_]+ \|` for metrics
3. Split each line by `|` and extract fields
4. Store in memory: `availableHabits = ['exercise', 'meditation', ...]`
5. Store in memory: `availableMetrics = ['sleep_hours', 'energy_level', ...]`

**Error handling:**
- If HABITS.md missing: Use defaults [exercise, meditation, reading, journaling, daily-plan]
- If parse error: Show warning, use defaults
- Continue with workflow

**Output:** Lists of valid habit/metric IDs for this session
```

## Validation Rules

### Habit ID Validation
- Must start with lowercase letter
- Can contain lowercase letters, numbers, and hyphens
- Examples: `exercise`, `meditation`, `guitar-practice`

### Metric ID Validation
- Must start with lowercase letter
- Can contain lowercase letters, numbers, and underscores
- Examples: `sleep_hours`, `energy_level`, `water_intake`

### Default Values
- Habits: `true` or `false` (boolean)
- Metrics: `null` or numeric value

## Common Patterns

**Get habit IDs only:**
```javascript
const habitIds = habits.map(h => h.id);
// ['exercise', 'meditation', 'reading', 'journaling', 'daily-plan']
```

**Check if habit exists:**
```javascript
const isValidHabit = habitIds.includes('exercise'); // true
const isValidHabit = habitIds.includes('guitar'); // false
```

**Get metric by ID:**
```javascript
const metric = metrics.find(m => m.id === 'sleep_hours');
// {id: 'sleep_hours', name: 'Sleep Hours', unit: 'hours', min: 0, max: 12, ...}
```

**Validate metric value:**
```javascript
const value = 7.5;
const metric = metrics.find(m => m.id === 'sleep_hours');
const isValid = value >= metric.min && value <= metric.max; // true
```
