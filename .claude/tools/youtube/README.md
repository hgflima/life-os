# YouTube Transcription Tool

Python tool for transcribing YouTube videos to markdown using captions (markitdown) or audio transcription (Whisper). Cross-platform: uses **mlx-whisper** on Apple Silicon (Metal GPU) and **openai-whisper** on everything else (CPU/CUDA).

## Overview

This tool is part of the YouTube transcription workflow. It:
- Validates YouTube URLs
- Extracts video metadata (title, author, duration, upload date)
- Transcribes video content using a **three-tier strategy:**
  - **Tier 1 (Default):** Captions via markitdown (fastest when available)
  - **Tier 2 (Auto fallback):** Audio transcription via local Whisper
    - Apple Silicon → `mlx-whisper` (Metal GPU native)
    - Other platforms → `openai-whisper` (CPU, or CUDA if available)
  - **Tier 3 (Optional):** OpenAI Whisper API (requires `OPENAI_API_KEY`)
- Returns structured JSON output for Claude Code parsing

**Target use:** Invoked by the `/youtube-transcribe` slash command in Claude Code.

## Backend selection

`transcribe.py` calls `pick_backend()` at audio-transcription time:

| Platform (`uname -s` / `uname -m`) | Backend | Package |
|---|---|---|
| Darwin + arm64 (Apple Silicon) | `mlx` | `mlx-whisper` |
| Anything else (Linux, Intel Mac, WSL2) | `cpu` | `openai-whisper` |

Imports are lazy inside each branch — an Intel/Linux box never imports `mlx`, and an Apple Silicon box never imports the CPU `whisper` package.

## One-Time Setup

All paths below are relative to the repository root. Run from there.

### 1. Create a virtual environment

```bash
python3 -m venv .claude/tools/shared/venv
source .claude/tools/shared/venv/bin/activate          # macOS / Linux
# .claude\tools\shared\venv\Scripts\activate           # Windows / PowerShell
```

### 2. Install dependencies

Base dependencies (HTTP, metadata, caption extraction) live in the repo-root `requirements.txt`. The Whisper backend is split per platform:

```bash
# Base (always)
pip install -r requirements.txt

# Apple Silicon audio backend
pip install -r .claude/tools/youtube/requirements-apple.txt

# CPU / CUDA audio backend (Linux, Intel Mac, WSL2)
pip install -r .claude/tools/youtube/requirements-cpu.txt
```

Install only the backend that matches your platform.

### 3. Test the installation

```bash
python .claude/tools/youtube/transcribe.py --test
```

Expected output: a checklist of `✓`/`✗` per dependency. The active Whisper
backend (mlx-whisper *or* openai-whisper) must show `✓`; the other one and
`openai` (cloud API) are optional.

## Audio Transcription

When a video has no captions, the tool automatically downloads the audio and
transcribes it locally. Two local backends, plus an optional cloud fallback:

### mlx-whisper — Apple Silicon (default there)

- Native Metal GPU acceleration via Apple's MLX framework. No CUDA needed.
- Model downloads automatically on first run (cached under `~/.cache/huggingface/`).
- 100% local, private, offline-capable after the model is cached.

### openai-whisper — CPU / CUDA (default elsewhere)

- Pure-Python Whisper from OpenAI. Runs on CPU everywhere; uses CUDA if a
  compatible GPU + PyTorch build is present.
- Model downloads automatically on first run (cached under `~/.cache/whisper/`).
- Slower than MLX on a Mac, but portable to Linux/WSL2.
- Requires `ffmpeg` on the system (`brew install ffmpeg` / `apt install ffmpeg`).

### OpenAI Whisper API — optional cloud fallback

Set `OPENAI_API_KEY` and the tool will try the cloud API when the local backend
fails and the audio file is < 25 MB. Paid (~$0.006/min). Never required.

## Usage

### Via Claude Code (recommended)

```
/youtube-transcribe https://youtube.com/watch?v=VIDEO_ID
```

### Direct CLI (for testing)

```bash
source .claude/tools/shared/venv/bin/activate
python .claude/tools/youtube/transcribe.py "https://youtube.com/watch?v=VIDEO_ID"
```

Output is JSON on stdout:

```json
{
  "success": true,
  "transcript": "Full markdown transcript...",
  "metadata": {
    "title": "Video Title",
    "author": "Channel Name",
    "duration": "15:30",
    "video_id": "VIDEO_ID",
    "upload_date": "2026-01-15",
    "thumbnail_url": "https://...",
    "url": "https://youtube.com/watch?v=VIDEO_ID"
  },
  "error": null
}
```

## Supported URL Formats

- `https://youtube.com/watch?v=VIDEO_ID`
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://m.youtube.com/watch?v=VIDEO_ID`

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `No module named 'markitdown'` | venv not active / base deps missing | activate venv, `pip install -r requirements.txt` |
| `mlx-whisper not installed` | wrong/missing backend on Apple Silicon | `pip install -r .claude/tools/youtube/requirements-apple.txt` |
| `openai-whisper not installed` | wrong/missing backend on CPU box | `pip install -r .claude/tools/youtube/requirements-cpu.txt` |
| `ffmpeg not found` (CPU backend) | system ffmpeg missing | `brew install ffmpeg` or `apt install ffmpeg` |
| `command not found: python3` | Python not installed / not on PATH | install Python ≥3.10 |
| Empty output | script crashed before JSON | re-run with `2>&1` to see stderr |
| Bot detection | YouTube anti-bot challenge | retry with `--cookies-from-browser firefox` |

## Script Architecture

Core functions in `transcribe.py`:

- `validate_url(url)` — validate format, extract the 11-char video ID.
- `extract_metadata(url)` — yt-dlp metadata (title, author, duration, date).
- `transcribe(url)` — caption extraction via markitdown.
- `download_audio(url, video_id)` — audio-only download to a temp file.
- `pick_backend()` — returns `"mlx"` or `"cpu"` from `uname -s` / `uname -m`.
- `transcribe_with_mlx_whisper(audio_path)` — Apple Silicon GPU transcription.
- `transcribe_with_openai_whisper(audio_path)` — CPU/CUDA transcription.
- `transcribe_with_openai_api(audio_path, api_key)` — optional cloud fallback.
- `process_url(url)` — full pipeline: validate → metadata → captions → audio.
- `test_environment()` — dependency checklist; exit 0 if required deps present.

## Integration

1. User runs `/youtube-transcribe` in Claude Code.
2. Command validates the environment (`--test`).
3. Command runs this script via the Bash tool.
4. Script outputs JSON to stdout.
5. Command parses JSON and creates an inbox file in `01-inbox/`.

## Security Notes

- All URLs are validated before processing; only YouTube domains accepted.
- No persistent state — temp audio files are removed after transcription.
- Public videos only; no authentication required by default.
