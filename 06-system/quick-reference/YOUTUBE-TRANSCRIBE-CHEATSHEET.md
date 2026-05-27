# YouTube Transcribe - Quick Reference

ADHD-friendly quick lookup for YouTube video transcription workflow.

---

## Command

```
/youtube-transcribe [URL]
```

**With URL:**
```
/youtube-transcribe https://youtube.com/watch?v=VIDEO_ID
```

**Without URL (interactive):**
```
/youtube-transcribe
```
*(Command will ask for URL)*

---

## Workflow Overview

**5 phases, ~90-180 seconds total:**

1. **URL Collection** (30s) - Paste YouTube URL
2. **Transcription** (60-120s) - Extract metadata + transcribe video
3. **AI Summary** (15-30s) - Generate summary with key points
4. **Inbox File** (15s) - Save to `01-inbox/youtube-link-{slug}-{date}.md`
5. **Celebration** (15s) - Review and optionally transcribe another

---

## File Location

**Inbox:**
```
01-inbox/youtube-link-{slug}-{date}.md
```

**Example:**
```
01-inbox/youtube-link-building-second-brain-2025-12-04.md
```

---

## Supported URL Formats

✅ `https://youtube.com/watch?v=VIDEO_ID`
✅ `https://www.youtube.com/watch?v=VIDEO_ID`
✅ `https://youtu.be/VIDEO_ID`
✅ `https://m.youtube.com/watch?v=VIDEO_ID`

---

## First Time Setup

**Only needed once:**

```bash
# 1. Create virtual environment
cd ~/Documents/dev/personal/life-os
python3 -m venv .claude/tools/youtube/venv

# 2. Install dependencies
source .claude/tools/youtube/venv/bin/activate
pip install -r .claude/tools/youtube/requirements.txt

# 3. Test installation
python .claude/tools/youtube/transcribe.py --test
```

**Expected test output:**
```
✓ markitdown
✓ yt-dlp
✓ python-dateutil
✓ requests
✓ mlx-whisper
✓ openai

✓ All required checks passed!
```

**Time:** ~2 minutes

---

## Common Issues

### "Python environment not set up"

**Symptoms:**
- Command shows setup instructions
- `venv/` directory doesn't exist

**Fix:**
```bash
cd ~/Documents/dev/personal/life-os
python3 -m venv .claude/tools/youtube/venv
source .claude/tools/youtube/venv/bin/activate
pip install -r .claude/tools/youtube/requirements.txt
```

---

### "Dependencies missing"

**Symptoms:**
- Environment test fails
- Missing module errors

**Fix:**
```bash
cd ~/Documents/dev/personal/life-os
source .claude/tools/youtube/venv/bin/activate
pip install -r .claude/tools/youtube/requirements.txt
```

**If still failing:**
```bash
pip install --upgrade pip
pip install -r .claude/tools/youtube/requirements.txt --force-reinstall
```

---

### "Invalid URL"

**Symptoms:**
- Command rejects your URL
- "Invalid YouTube URL format" error

**Check:**
- Is it a YouTube URL? (youtube.com or youtu.be)
- Does it have a video ID? (11 characters)
- Is the format correct?

**Valid examples:**
```
https://youtube.com/watch?v=dQw4w9WgXcQ     ✓
https://youtu.be/dQw4w9WgXcQ                ✓
https://youtube.com/channel/UC123           ✗ (channel, not video)
https://example.com/video                   ✗ (not YouTube)
```

---

### "Video is private or restricted"

**Symptoms:**
- URL is valid but video won't transcribe
- "Video unavailable" error

**Possible causes:**
- Video is set to private
- Video is region-restricted
- Video was deleted
- Age-restricted content

**Fix:**
- Try a different, publicly accessible video
- Check if video loads in your browser when logged out

---

### "Network timeout"

**Symptoms:**
- Transcription hangs or fails after 30+ seconds
- Connection error messages

**Fix:**
1. Check internet connection
2. Try again (YouTube might be throttling)
3. Try a shorter video first
4. Check if YouTube is accessible in your region

---

### Transcription takes too long (>5 minutes)

**Possible causes:**
- Very long video (>1 hour)
- Slow internet connection
- YouTube server issues

**Tips:**
- Try shorter videos first (<15 min)
- Check network speed
- Cancel and retry later

---

## Processing Workflow

**After transcription completes:**

1. **Morning Ritual** - Process during `/life-os:start-day`
2. **Review** - Read AI summary, decide value
3. **Action** - Choose one:
   - Move to knowledge base (`03-knowledge/areas/`)
   - Create task if actionable
   - Delete if no longer relevant
   - Flag for weekly review

**File contains:**
- Video metadata (title, author, duration, date)
- AI-generated summary (overview, key points, relevance)
- Full transcript (if captions available)
- Processing notes section (fill during processing)

---

## Tips for Success

**Best practices:**

1. **Transcribe immediately** - Capture while interested, process later
2. **Short videos first** - Build habit with 5-10 min videos
3. **Check summaries** - AI summary helps decide if worth deeper reading
4. **Batch processing** - Use loop feature for multiple videos
5. **Morning ritual** - Process inbox during `/life-os:start-day`

**ADHD optimization:**
- Command uses ONE question at a time
- Skip option always available
- Clear visual feedback throughout
- Celebration on completion
- Loop support for multiple videos

---

## File Structure

**Inbox file format:**

```markdown
---
type: youtube-link
status: captured
captured_from: claude_code
created_at: 2025-12-04 10:30
tags:
  - "#inbox"
  - "#youtube-link"
  - "#video"
youtube_title: "Video Title"
youtube_author: "Channel Name"
youtube_duration: "15:30"
youtube_video_id: "VIDEO_ID"
youtube_upload_date: "2025-12-04"
youtube_thumbnail_url: "https://..."
youtube_url: "https://youtube.com/..."
---

# Video Title

**Channel:** Channel Name
**Duration:** 15:30
**Published:** 2025-12-04
**URL:** https://youtube.com/...

---

## AI Summary

**Overview:** [2-3 sentences]

**Key Points:**
- [Point 1]
- [Point 2]
- [Point 3]

**Relevance:** [1-2 sentences]

---

## Full Transcript

[Transcript content]

---

## Processing Notes

*Fill this during morning processing*

**Action:**
- [ ] Move to knowledge base
- [ ] Create task
- [ ] Delete (no longer relevant)
- [ ] Flag for weekly review

**Destination:**
-

**Notes:**
-
```

---

## Integration with Life-OS

**Commands that work together:**

- `/youtube-transcribe` - Capture video content
- `/life-os:start-day` - Process inbox items (including videos)
- `/inbox` - Manual inbox processing (planned)

**Workflow:**

1. Find interesting video → `/youtube-transcribe URL`
2. Next morning → `/life-os:start-day` (shows inbox items)
3. Review summary → Decide: keep, task, delete
4. Weekly → Review flagged items in weekly check-in

---

## Direct CLI Usage (Advanced)

**For testing or debugging:**

```bash
# Activate environment
cd ~/Documents/dev/personal/life-os
source .claude/tools/youtube/venv/bin/activate

# Test environment
python .claude/tools/youtube/transcribe.py --test

# Transcribe video
python .claude/tools/youtube/transcribe.py "https://youtube.com/watch?v=VIDEO_ID"

# Output is JSON (for Claude Code parsing)
```

---

## Quick Command Reference

| Task | Command |
|------|---------|
| Transcribe video | `/youtube-transcribe URL` |
| Interactive (ask URL) | `/youtube-transcribe` |
| Setup environment | See "First Time Setup" above |
| Test environment | `python .claude/tools/youtube/transcribe.py --test` |
| Process inbox | `/life-os:start-day` |

---

## Performance Expectations

**Typical timing:**
- Short video (<10 min): ~60-90 seconds
- Medium video (10-30 min): ~90-120 seconds
- Long video (>30 min): ~120-180 seconds

**What affects speed:**
- Video length (longer = slower)
- Internet speed (faster = quicker)
- Caption availability (captions = faster)
- YouTube server response

---

## When to Use

**Good use cases:**
- Educational content (tutorials, lectures)
- Technical talks (conference presentations)
- Interviews and podcasts
- How-to guides and walkthroughs

**Less ideal for:**
- Music videos (no useful transcript)
- Videos without captions (mlx-whisper handles these via audio transcription)
- Very long videos >1 hour (better to bookmark and watch in segments)

---

## Related Documentation

**For more details, see:**

- `.claude/commands/youtube-transcribe.md` - Full command workflow
- `.claude/tools/youtube/README.md` - Python tool documentation
- `CLAUDE.md` - Life-OS system overview
- `06-system/guides/PROCESSING-RULES.md` - Inbox processing guide

---

## Quick Troubleshooting Decision Tree

```
Issue?
├─ Setup not done
│  └─ Run First Time Setup commands
├─ "Dependencies missing"
│  └─ pip install -r .claude/tools/youtube/requirements.txt
├─ "Invalid URL"
│  └─ Check URL format (see Supported Formats)
├─ "Video unavailable"
│  └─ Try different public video
├─ "Network timeout"
│  └─ Check connection, retry
└─ Other error
   └─ Check .claude/tools/youtube/README.md
```

---

**Last updated:** 2026-03-28
**Command version:** 1.0.0
**ADHD-optimized:** ✓

---

**Remember:** This is a capture tool, not a processing tool. Transcribe now, process during morning ritual. Build the habit of capturing content when you find it interesting! 🎬
