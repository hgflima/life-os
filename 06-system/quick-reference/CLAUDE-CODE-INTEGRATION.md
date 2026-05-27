# Claude Code Integration

## Commands (`/life-os:*`)

| Command | Purpose | Time |
|---------|---------|------|
| `/life-os:start-day` | Morning routine: daily note + calendar + section-by-section wizard + chain to daily-plan | 5-8 min |
| `/life-os:daily-plan` | Visual day planning: calendar, personal events, focus blocks, backlog task proposals | 5-10 min |
| `/life-os:inbox-organize` | ADHD-optimized inbox processing (3-5 items) | 5 min |
| `/life-os:capture` | Quick capture to inbox with auto-distillation | 30-60 sec |
| `/life-os:track-habits` | Track completed activity (exercise, meditation, etc.) | 60-90 sec |
| `/life-os:log-habits` | Quick metric logging | 60 sec |
| `/life-os:distill` | Progressive summarization of knowledge notes | 5-10 min |
| `/life-os:cheatsheet` | Generate 80/20 cheatsheet for any tool/framework | 2-5 min |

## Skills

- **daily-brief** — Personalized news (7-day freshness, verified sources). Saves to `02-cadence/daily/briefs/`
- **weekly-checkin** — Cross-domain pattern analysis and reflection. Saves to `02-cadence/weekly/checkins/`
- **google-calendar** — Google Calendar API integration (list, create, edit, delete events)
- **youtube-transcribe** — Transcribe YouTube videos to markdown in inbox
- **lessons-learned** — Post-incident analysis and correction

## Other Skills

- **onboarding** — Initial setup wizard (creates PROFILE.md, INTERESTS.md, WATCHLIST.md)
- **daily-brief** and **weekly-checkin** have their own SKILL.md with detailed requirements

## ADHD Interaction Patterns

All commands follow these patterns:
- ONE question at a time (never batch)
- 2-5 options maximum
- Skip always available
- Visual feedback with emojis
- Celebration messaging
- No guilt design
- Time awareness (estimated duration shown upfront)
