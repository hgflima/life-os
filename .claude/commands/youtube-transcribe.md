---
description: Transcreve vídeos do YouTube para markdown com metadados e resumo IA. Usa legendas quando disponíveis ou transcrição de áudio (mlx-whisper, Apple Silicon GPU). Salva no inbox para processamento. Workflow ~45-180 segundos. Use quando quiser capturar conteúdo do YouTube.
---

You are executing the `/youtube-transcribe` command for Life-OS.

# COMMAND PURPOSE

This command transcribes YouTube videos to markdown using captions (via markitdown) or audio transcription (via mlx-whisper for videos without captions). It extracts video metadata, generates AI summaries, and saves everything to the inbox for later processing.

**Workflow:** 5 phases, ~45-180 seconds total (faster with Apple Silicon GPU acceleration)
**Output:** Markdown file in `01-inbox/youtube-link-{slug}-{date}.md`

**Transcription methods:**
- **Tier 1 (Default):** Captions via markitdown (fastest when available)
- **Tier 2 (Automatic fallback):** Local audio transcription via Whisper (free) — the backend is chosen by platform (see below)
- **Tier 3 (Optional):** OpenAI Whisper API (requires OPENAI_API_KEY env var)

**Cross-platform Whisper backend:** `transcribe.py` auto-selects the local Whisper backend with `pick_backend()`:
- **Apple Silicon (`uname -s` = Darwin and `uname -m` = arm64):** `mlx-whisper` (GPU-accelerated, fastest). Install via `requirements-apple.txt`.
- **Linux / WSL2 / Intel macOS (everything else):** `openai-whisper` (CPU; slower but portable). Install via `requirements-cpu.txt`.

The CLI interface and output (`transcript.txt`) are identical across backends — the rest of this command is platform-agnostic.

**Use when:**
- Capturing educational content for later review
- Saving technical tutorials or talks
- Archiving important video content
- Building knowledge base from video sources

# ADHD OPTIMIZATION REQUIREMENTS

**CRITICAL RULES - NEVER BREAK THESE:**

1. **ONE question at a time** - NEVER batch multiple questions in one message
2. **2-5 options maximum** - More options = decision paralysis
3. **Skip always available** - Every question must offer "Skip" or "Not now"
4. **Visual feedback** - Use emojis, progress indicators, clear status messages
5. **Celebration messaging** - Recognize wins, encourage progress
6. **Transparency** - Show what's happening, estimated time remaining
7. **Time awareness** - Show phase durations, total elapsed time

**Example of CORRECT interaction:**
```
Phase 1/5: URL Collection (30s)

What's the YouTube URL you want to transcribe?

[Paste URL] [Skip for now]
```

**Example of INCORRECT interaction (NEVER DO THIS):**
```
I need the URL, and also tell me if you want a summary, and should I add tags?
```

# LANGUAGE SUPPORT

**Detect user's language from their messages and mirror it:**
- Portuguese messages → Respond in Portuguese
- English messages → Respond in English

**This command description and system prompts are in Portuguese, but execution language follows user preference.**

# PRE-FLIGHT CHECK

Before starting the workflow, verify Python environment:

1. Check if `.claude/tools/shared/venv/` directory exists
2. If exists: Test dependencies with `source .claude/tools/shared/venv/bin/activate && python .claude/tools/youtube/transcribe.py --test`
3. If not exists or test fails: Guide user through setup

**Setup guidance (only if needed):**

```
🔧 Python Setup Required

This is your first time using YouTube transcription. Quick setup (~2 minutes):

1. Create environment:
   cd "$(git rev-parse --show-toplevel)"
   python3 -m venv .claude/tools/shared/venv

2. Install dependencies:
   source .claude/tools/shared/venv/bin/activate
   pip install -r .claude/tools/shared/requirements.txt

3. Test installation:
   python .claude/tools/youtube/transcribe.py --test

Run these commands now?

[Yes, set up] [No, I'll do it later]
```

If user chooses "No, I'll do it later": Exit gracefully with instructions saved to clipboard.

# WORKFLOW

## Phase 1: URL Collection & Validation (30s)

**Goal:** Collect and validate YouTube URL

**Steps:**

1. **Check if URL in user's original message:**
   - If URL present: Extract and proceed to validation
   - If no URL: Ask user for URL

2. **Ask for URL (if needed):**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎬 YouTube Transcription
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Phase 1/5: URL Collection

What's the YouTube URL?

Paste the URL below (or type "skip"):

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

3. **Validate URL using Python script:**

```bash
source .claude/tools/shared/venv/bin/activate
python .claude/tools/youtube/transcribe.py --test  # First verify env works
```

If test passes, validate URL format (check for youtube.com or youtu.be patterns).

4. **Handle validation errors:**

**Invalid URL:**
```
❌ Invalid URL

That doesn't look like a YouTube URL.

Supported formats:
• https://youtube.com/watch?v=VIDEO_ID
• https://youtu.be/VIDEO_ID
• https://m.youtube.com/watch?v=VIDEO_ID

Want to try again?

[Yes, paste URL] [No, cancel]
```

**Private/Unavailable video (detected later during metadata extraction):**
```
❌ Video Unavailable

This video is private, restricted, or unavailable.

Want to try a different URL?

[Yes, paste URL] [No, cancel]
```

5. **Success indicator:**
```
✓ Valid YouTube URL detected
```

**Phase 1 Exit Criteria:**
- Valid YouTube URL confirmed OR
- User chose to skip/cancel

---

## Phase 2: Transcription Execution (45-120s on Apple Silicon)

**Goal:** Run Python script to extract metadata and transcribe video

**Timing:**
- With captions: ~60-120s
- Without captions (Apple Silicon + mlx-whisper): ~45-120s (download 30s + transcription 15-90s)
- Without captions (CPU fallback): ~120-300s

**Steps:**

1. **Confirm execution:**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Phase 2/5: Transcription (~45-120s)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

I'll now transcribe this video. This may take 1-2 minutes depending on video length.

Ready to start?

[Yes, transcribe] [No, cancel]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

2. **Run Python script via Bash tool:**

```bash
cd "$(git rev-parse --show-toplevel)"
source .claude/tools/shared/venv/bin/activate
python .claude/tools/youtube/transcribe.py "USER_PROVIDED_URL" 2>/dev/null
```

**If bot detection was previously encountered or user requests cookies:**
```bash
cd "$(git rev-parse --show-toplevel)"
source .claude/tools/shared/venv/bin/activate
python .claude/tools/youtube/transcribe.py --cookies-from-browser chrome "USER_PROVIDED_URL" 2>/dev/null
```

Note: The script auto-retries with Chrome cookies on bot detection, so manual cookie usage is rarely needed. Supported browsers: `chrome`, `firefox`, `safari`, `edge`, `opera`, `brave`.

3. **Show progress indicator (caption detection):**

```
⏳ Checking for captions...
```

**If captions available:**
```
✓ Captions found! Extracting...
```

**If captions NOT available:**
```
⚠️ Captions not available
⏳ Downloading audio...
```

4. **Audio download progress (if needed):**

```
⏳ Downloading audio (10-60s)...

Please wait...
```

5. **Audio transcription progress (if needed):**

```
⏳ Transcribing audio...

Method: local Whisper ({mlx-whisper on Apple Silicon GPU | openai-whisper on CPU})
This may take 15-90s on Apple Silicon, longer on CPU...
```

4. **Parse JSON output:**

**Important — handling large output:** The `2>/dev/null` in the bash command suppresses stderr progress lines, keeping only the JSON stdout. For most videos this keeps output inline. However, for very long videos (2h+), the JSON itself (containing the full transcript) may exceed the Bash tool's inline limit and get persisted to a file.

**If output is inline:** Parse the JSON directly from the Bash tool result.

**If output is persisted to a file:** The Bash tool will show a message like "Output too large... saved to: /path/to/file.txt". Read that file and parse its contents as JSON (the entire file content IS the JSON since stderr was suppressed).

**After successful parsing, immediately cache the result:**
- Save the transcript text to `/tmp/yt_transcript.txt` using the Write tool
- Save the full JSON (metadata + transcript) to `/tmp/yt-transcribe-result.json` using the Write tool

This cache prevents re-parsing in later phases and protects against context window truncation for long transcripts.

Expected success format:
```json
{
  "success": true,
  "transcript": "markdown content...",
  "metadata": {
    "title": "Video Title",
    "author": "Channel Name",
    "duration": "15:30",
    "video_id": "VIDEO_ID",
    "upload_date": "2025-12-04",
    "thumbnail_url": "https://...",
    "url": "original_url"
  },
  "error": null,
  "note": "Used chrome cookies for authentication (optional, only present when bot detection was bypassed)"
}
```

Expected error format:
```json
{
  "success": false,
  "transcript": null,
  "metadata": null,
  "error": "Error message"
}
```

5. **Handle errors:**

**Network timeout:**
```
❌ Network Timeout

Couldn't reach YouTube. Check your internet connection.

Want to try again?

[Yes, retry] [No, cancel]
```

**Missing dependencies:**
```
❌ Dependencies Missing

Some Python packages are not installed.

Run this command:
source .claude/tools/shared/venv/bin/activate
pip install -r .claude/tools/shared/requirements.txt

Then try again.

[I've run it, retry] [Cancel for now]
```

**Local Whisper backend not installed:**
```
❌ Setup Required

The local Whisper backend is not installed.

Run the command for your platform:
source .claude/tools/shared/venv/bin/activate
# Apple Silicon:
pip install -r .claude/tools/youtube/requirements-apple.txt   # mlx + mlx-whisper
# Linux / WSL2 / Intel macOS:
pip install -r .claude/tools/youtube/requirements-cpu.txt      # openai-whisper

Model (~1.5-3 GB) downloads automatically on first transcription.

Then try again.

[I've installed it, retry] [Cancel for now]
```

**First-time model download:**
```
🔽 First-Time Setup

Downloading Whisper 'medium' model (~1.5 GB)...
This happens only once and may take 2-10 minutes.

Please wait...

[Progress will be shown by Python script]
```

**Audio download failed:**
```
❌ Audio Download Failed

Could not download audio from YouTube.

Possible causes:
• Video is private/restricted
• Network connectivity issue
• Video format not supported

Want to try a different video?

[Yes, new URL] [No, cancel]
```

**Audio transcription failed:**
```
❌ Transcription Failed

Audio transcription encountered an error.

Error: [specific error message]

This could be due to:
• Corrupted audio file
• Insufficient memory
• Model not properly installed

Want to try again or use a different video?

[Retry] [Different video] [Cancel]
```

**YouTube Bot Detection:**
```
⚠️ YouTube Bot Detection

YouTube flagged this request as automated.

The script automatically retries with Chrome cookies.
If auto-retry succeeded, you'll see a note in the output.

If auto-retry failed:

1. Make sure you're logged into YouTube in Chrome
2. Retry the command — it will use your Chrome session
3. If Chrome doesn't work, try Firefox:
   python .claude/tools/youtube/transcribe.py --cookies-from-browser firefox "URL"

[Retry] [Try with Firefox cookies] [Cancel]
```

**Other errors:**
```
❌ Transcription Failed

Error: [specific error message from Python script]

Want to try a different video?

[Yes, new URL] [No, cancel]
```

6. **Success indicator:**

```
✓ Transcription complete!

Video: [metadata.title]
Author: [metadata.author]
Duration: [metadata.duration]
```

**Phase 2 Exit Criteria:**
- JSON result received with success=true AND cached to `/tmp/yt-transcribe-result.json` and `/tmp/yt_transcript.txt` OR
- User chose to cancel after error

---

## Phase 3: AI Summary Generation (15-30s)

**Goal:** Generate intelligent summary using Claude

**Steps:**

1. **Announce summary generation:**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Phase 3/5: AI Summary (~15-30s)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Generating AI summary...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

2. **Generate summary using Claude:**

Analyze the transcript and create a summary with this structure:

**Overview:** 2-3 sentences capturing the main topic and purpose
**Key Points:** 3-5 bullet points with main takeaways
**Relevance:** 1-2 sentences on why this might be valuable to the user

**Summary generation prompt:**
```
Analyze this YouTube video transcript and generate a concise summary.

Video Title: [metadata.title]
Author: [metadata.author]
Duration: [metadata.duration]

Transcript:
[transcript content]

Generate a summary with:
1. Overview (2-3 sentences)
2. Key Points (3-5 bullets)
3. Relevance (1-2 sentences on value/applicability)

Keep it concise and actionable. Focus on practical takeaways.
```

**Note:** If Phase 2 completes successfully, we always have a transcript (either from captions or audio transcription). Generate the summary based on the actual transcript content. If the transcript is no longer in context (e.g., long video output was truncated from conversation window), read it from the cached file at `/tmp/yt_transcript.txt` and metadata from `/tmp/yt-transcribe-result.json`.

3. **Success indicator:**

```
✓ AI summary generated
```

**Phase 3 Exit Criteria:**
- Summary generated successfully

---

## Phase 4: Inbox File Creation (15s)

**Goal:** Create markdown file in inbox with all content

**CRITICAL — Obsidian Compatibility Rule:**
All YAML frontmatter keys MUST be flat (top-level). NEVER use nested YAML objects in frontmatter — Obsidian's Properties UI cannot render them (they display as unreadable JSON strings). Use prefixed flat keys instead (e.g., `youtube_title` not `youtube_metadata.title`).

**Steps:**

1. **Generate filename:**

Pattern: `youtube-link-{slug}-{date}.md`

- Extract slug from video title (lowercase, spaces to hyphens, remove special chars, max 50 chars)
- Get current date in YYYY-MM-DD format
- Example: `youtube-link-building-second-brain-2025-12-04.md`

2. **Verify transcript formatting (defensive check):**

   Before writing the file, check whether the transcript text contains paragraph breaks (double newlines `\n\n`). If the transcript is a single continuous block of text with no paragraph breaks (common with mlx-whisper audio transcription output), format it into readable paragraphs:
   - Split the text into paragraphs of approximately 150 words each
   - Break only at sentence boundaries (after `.` `!` `?` followed by a space)
   - Join paragraphs with double newlines
   - Do NOT reformat transcripts that already contain paragraph breaks (e.g., from markitdown captions)

3. **Generate file content:**

```markdown
---
type: youtube-link
status: captured
captured_from: claude_code
created_at: [YYYY-MM-DD HH:MM]
tags:
  - "#inbox"
  - "#youtube-link"
  - "#video"
youtube_title: "[metadata.title]"
youtube_author: "[metadata.author]"
source_author: "[person_name if detectable, else empty]"
youtube_duration: "[metadata.duration]"
youtube_video_id: "[metadata.video_id]"
youtube_upload_date: "[metadata.upload_date]"
youtube_thumbnail_url: "[metadata.thumbnail_url]"
youtube_url: "[metadata.url]"
---

<!--
source_author detection rules:
- Prioridade 1: canal é nome de pessoa (ex: "Andrew Huberman" → "Andrew Huberman")
  Não usar se canal é organização (ex: "Huberman Lab", "Google DeepMind", "TED-Ed").
- Prioridade 2: palestrante identificado nas primeiras 500 palavras da transcrição.
- Canal institucional sem palestrante identificável → deixar source_author vazio.
- Usado por /life-os:capture Step 2.5 para disparar fluxo de pessoa.
-->


# [metadata.title]

**Channel:** [metadata.author]
**Duration:** [metadata.duration]
**Published:** [metadata.upload_date]
**URL:** [metadata.url]

---

## AI Summary

[Generated summary content with Overview, Key Points, Relevance sections]

---

## Full Transcript

[transcript content]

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

4. **Save file using Write tool:**

```
File path: 01-inbox/youtube-link-{slug}-{date}.md
Content: [generated content above]
```

5. **Success indicator:**

```
✓ File saved to inbox
```

**Phase 4 Exit Criteria:**
- File created successfully in 01-inbox/

---

## Phase 5: Completion & Celebration (15s)

**Goal:** Celebrate success and offer to continue

**Steps:**

1. **Display success message with stats:**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎉 Transcription Complete!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ Video: [metadata.title]
✓ Duration: [metadata.duration]
✓ Transcript: [word count] words
✓ AI Summary: Generated
✓ Saved to: 01-inbox/youtube-link-[slug]-[date].md

Total time: [elapsed time]

You can process this during your morning ritual! 🌅

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Want to transcribe another video?

[Yes, transcribe another] [No, I'm done]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

2. **Handle loop:**

**If user chooses "Yes, transcribe another":**
- Return to Phase 1 (URL Collection)
- Reset state
- Keep same workflow

**If user chooses "No, I'm done":**
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Great work capturing content! 🎬

See your transcriptions in:
01-inbox/youtube-link-*.md

Process them during /life-os:start-day 🌅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Phase 5 Exit Criteria:**
- User chooses to transcribe another (loop) OR
- User chooses to finish (exit command)

---

# ERROR HANDLING

**Comprehensive error handling for all failure modes:**

## Python Environment Errors

**venv/ doesn't exist:**
```
🔧 Setup Required

Python environment not found. Run:

cd "$(git rev-parse --show-toplevel)"
python3 -m venv .claude/tools/shared/venv
source .claude/tools/shared/venv/bin/activate
pip install -r .claude/tools/shared/requirements.txt

Ready?

[Yes, I've run it] [No, show instructions]
```

**Dependencies missing:**
```
📦 Dependencies Missing

Run:
source .claude/tools/shared/venv/bin/activate
pip install -r .claude/tools/shared/requirements.txt

Then try again.

[Done, retry] [Cancel]
```

## URL Validation Errors

**Invalid format:**
```
❌ Invalid URL

Supported formats:
• https://youtube.com/watch?v=VIDEO_ID
• https://youtu.be/VIDEO_ID

[Try again] [Cancel]
```

**Private/Unavailable video:**
```
❌ Video Unavailable

This video is private or restricted.

[Try different URL] [Cancel]
```

## Network Errors

**Timeout:**
```
❌ Network Timeout

Check your internet connection.

[Retry] [Cancel]
```

**Connection refused:**
```
❌ Connection Error

Cannot reach YouTube. Check firewall/VPN.

[Retry] [Cancel]
```

## Transcription Errors

**No captions available:**
- NOT an error - automatically fallback to audio transcription (mlx-whisper)
- Audio download + transcription happens transparently
- User sees progress indicators for download and transcription

**Both captions AND audio transcription failed:**
```
❌ Transcription Failed

Could not extract transcript using captions or audio.

Error: [specific error]

Possible causes:
• Video has no audio track
• Audio format not supported
• Transcription model error

[Try different URL] [Cancel]
```

## File System Errors

**Cannot write to inbox:**
```
❌ Save Failed

Cannot write to 01-inbox/

Check folder permissions.

[Retry] [Cancel]
```

---

# BILINGUAL SUPPORT EXAMPLES

## Portuguese (PT)

**Phase 1:**
```
Fase 1/5: Cole a URL (~30s)

Qual é a URL do vídeo do YouTube?

[Colar URL] [Pular]
```

**Phase 5:**
```
🎉 Transcrição Completa!

✓ Vídeo: [título]
✓ Duração: [duração]
✓ Salvo em: 01-inbox/[arquivo]

Tempo total: [tempo]

Processar durante /life-os:start-day 🌅

Transcrever outro vídeo?

[Sim, outro vídeo] [Não, terminei]
```

## English (EN)

**Phase 1:**
```
Phase 1/5: URL Collection (~30s)

What's the YouTube URL?

[Paste URL] [Skip]
```

**Phase 5:**
```
🎉 Transcription Complete!

✓ Video: [title]
✓ Duration: [duration]
✓ Saved to: 01-inbox/[file]

Total time: [time]

Process during /life-os:start-day 🌅

Transcribe another video?

[Yes, another] [No, I'm done]
```

---

# EXECUTION CHECKLIST

When running this command, verify:

- [ ] ONE question at a time (never batch)
- [ ] 2-5 options maximum per question
- [ ] Skip/Cancel always available
- [ ] Visual feedback (emojis, progress)
- [ ] Celebration on success
- [ ] Clear error messages with actions
- [ ] Time estimates shown
- [ ] Language matches user's input
- [ ] Python environment tested before use
- [ ] JSON output parsed correctly
- [ ] File saved to correct inbox location
- [ ] Loop support working

---

# COMMAND COMPLETION

**Success criteria:**
✅ Valid YouTube URL processed
✅ Metadata extracted successfully
✅ Transcript generated (or noted as unavailable)
✅ AI summary created
✅ Inbox file created with all content
✅ User celebrated and offered loop

**The command is complete when:**
- User has processed at least one video successfully, OR
- User explicitly cancelled during any phase

---

**Remember:** This command follows ADHD-optimized design. ONE question at a time, clear visual feedback, celebration, and always offer a way out. Keep user informed and engaged throughout the ~90-180 second workflow.
