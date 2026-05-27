#!/usr/bin/env python3
"""
YouTube Video Transcription Tool

Uses markitdown + yt-dlp for captions/metadata and a platform-aware local
Whisper backend for audio: mlx-whisper on Apple Silicon (Metal GPU), or
openai-whisper on CPU/CUDA elsewhere. Optional OpenAI Whisper API fallback.
"""

import sys
import json
import re
import platform
from urllib.parse import urlparse, parse_qs


# Bot detection patterns from YouTube
BOT_DETECTION_PATTERNS = [
    'sign in to confirm',
    'confirm you\'re not a bot',
    'bot detection',
    'please sign in',
    'this helps protect our community',
]

DEFAULT_COOKIE_BROWSER = 'chrome'


def _is_bot_detection(error_msg):
    """Check if a yt-dlp error is a YouTube bot detection challenge."""
    error_lower = error_msg.lower()
    return any(pattern in error_lower for pattern in BOT_DETECTION_PATTERNS)


def _build_cookie_opts(cookies_from_browser):
    """Build yt-dlp cookie options dict for a given browser name."""
    if cookies_from_browser:
        return {'cookiesfrombrowser': (cookies_from_browser,)}
    return {}


def pick_backend():
    """Choose the local Whisper backend for the current platform.

    Apple Silicon (Darwin + arm64) → 'mlx'  (mlx-whisper, Metal GPU).
    Everything else (Linux, Intel Mac, WSL2) → 'cpu'  (openai-whisper, CPU/CUDA).

    Returns:
        str: "mlx" or "cpu"
    """
    if platform.system() == "Darwin" and platform.machine() == "arm64":
        return "mlx"
    return "cpu"


def format_transcript(text, target_words=150):
    """
    Formats a continuous transcript string into readable paragraphs.

    Splits text into paragraphs of approximately `target_words` words,
    breaking at sentence boundaries (. ! ? followed by a space).
    Already-formatted text (containing double newlines) is returned as-is.
    """
    if not text or not isinstance(text, str):
        return text

    # If text already has paragraph breaks, leave it alone
    if '\n\n' in text:
        return text

    # Split into sentences: split after . ! ? followed by a space
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    paragraphs = []
    current_paragraph = []
    current_word_count = 0

    for sentence in sentences:
        sentence_word_count = len(sentence.split())
        current_paragraph.append(sentence)
        current_word_count += sentence_word_count

        if current_word_count >= target_words:
            paragraphs.append(' '.join(current_paragraph))
            current_paragraph = []
            current_word_count = 0

    if current_paragraph:
        paragraphs.append(' '.join(current_paragraph))

    return '\n\n'.join(paragraphs)


def validate_url(url):
    """
    Validates YouTube URL and extracts video ID

    Supported formats:
    - https://youtube.com/watch?v=VIDEO_ID
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    - https://m.youtube.com/watch?v=VIDEO_ID

    Returns:
        tuple: (success: bool, video_id_or_error: str)
    """
    if not url or not isinstance(url, str):
        return False, "URL is required"

    # Parse URL
    try:
        parsed = urlparse(url)
    except Exception:
        return False, "Invalid URL format"

    # Check if it's a YouTube domain
    valid_domains = ['youtube.com', 'www.youtube.com', 'm.youtube.com', 'youtu.be']
    if parsed.netloc not in valid_domains:
        return False, f"Invalid YouTube URL. Supported domains: {', '.join(valid_domains)}"

    # Extract video ID
    video_id = None

    # Format: youtu.be/VIDEO_ID
    if parsed.netloc == 'youtu.be':
        video_id = parsed.path.lstrip('/')

    # Format: youtube.com/watch?v=VIDEO_ID
    elif 'watch' in parsed.path:
        query_params = parse_qs(parsed.query)
        if 'v' in query_params:
            video_id = query_params['v'][0]

    if not video_id or len(video_id) != 11:  # YouTube video IDs are always 11 characters
        return False, "Could not extract valid video ID from URL"

    return True, video_id


def extract_metadata(url, cookies_from_browser=None):
    """
    Extracts metadata from YouTube video using yt-dlp

    Args:
        url: YouTube video URL
        cookies_from_browser: Optional browser name for cookie authentication (e.g., 'chrome')

    Returns:
        tuple: (metadata dict or None, error string or None)
    """
    try:
        import yt_dlp
    except ImportError:
        return None, "yt-dlp not installed. Run: pip install yt-dlp"

    # Validate URL first
    valid, video_id_or_error = validate_url(url)
    if not valid:
        return None, video_id_or_error

    video_id = video_id_or_error

    # Configure yt-dlp options
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'extract_flat': False,
        **_build_cookie_opts(cookies_from_browser),
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

            # Format duration (seconds to HH:MM:SS or MM:SS)
            duration_seconds = info.get('duration', 0)
            hours = duration_seconds // 3600
            minutes = (duration_seconds % 3600) // 60
            seconds = duration_seconds % 60

            if hours > 0:
                duration_str = f"{hours}:{minutes:02d}:{seconds:02d}"
            else:
                duration_str = f"{minutes}:{seconds:02d}"

            # Format upload date (YYYYMMDD to YYYY-MM-DD)
            upload_date_raw = info.get('upload_date', '')
            if upload_date_raw and len(upload_date_raw) == 8:
                upload_date = f"{upload_date_raw[0:4]}-{upload_date_raw[4:6]}-{upload_date_raw[6:8]}"
            else:
                upload_date = "Unknown"

            metadata = {
                'title': info.get('title', 'Unknown Title'),
                'author': info.get('uploader', 'Unknown Author'),
                'duration': duration_str,
                'video_id': video_id,
                'upload_date': upload_date,
                'thumbnail_url': info.get('thumbnail', ''),
                'url': url
            }

            return metadata, None

    except yt_dlp.utils.DownloadError as e:
        error_msg = str(e)

        # Bot detection: auto-retry with Chrome cookies if no cookies were set
        if _is_bot_detection(error_msg) and not cookies_from_browser:
            print(f"⚠️ YouTube bot detection triggered. Retrying with {DEFAULT_COOKIE_BROWSER} cookies...", file=sys.stderr)
            retry_result, retry_error = extract_metadata(url, cookies_from_browser=DEFAULT_COOKIE_BROWSER)
            if retry_result and not retry_error:
                retry_result['note'] = f"Used {DEFAULT_COOKIE_BROWSER} cookies for authentication (bot detection bypass)"
                return retry_result, None
            return None, (
                f"YouTube bot detection triggered. Auto-retry with {DEFAULT_COOKIE_BROWSER} cookies also failed.\n"
                f"Manual workaround: run with --cookies-from-browser firefox (or another browser where you're logged into YouTube).\n"
                f"Original error: {error_msg}"
            )

        if _is_bot_detection(error_msg):
            return None, (
                f"YouTube bot detection triggered. Cookies from '{cookies_from_browser}' did not resolve it.\n"
                f"Try a different browser: --cookies-from-browser firefox\n"
                f"Error: {error_msg}"
            )

        if 'Private video' in error_msg or 'unavailable' in error_msg:
            return None, "Video is private, unavailable, or restricted"
        return None, f"Failed to fetch video metadata: {error_msg}"

    except Exception as e:
        return None, f"Unexpected error extracting metadata: {str(e)}"


def transcribe(url):
    """
    Transcribes YouTube video using markitdown

    Returns:
        tuple: (transcript: str or None, error: str or None)
    """
    try:
        from markitdown import MarkItDown
    except ImportError:
        return None, "markitdown not installed. Run: pip install markitdown"

    # Validate URL
    valid, video_id_or_error = validate_url(url)
    if not valid:
        return None, video_id_or_error

    try:
        md = MarkItDown()
        result = md.convert(url)

        if result and result.text_content:
            return result.text_content, None
        else:
            # No captions available - return success with placeholder
            return "**Note:** This video does not have captions available for transcription.", None

    except Exception as e:
        error_msg = str(e)
        if 'timeout' in error_msg.lower() or 'timed out' in error_msg.lower():
            return None, "Network timeout while transcribing. Check your connection and try again."
        return None, f"Transcription failed: {error_msg}"


def download_audio(url, video_id, cookies_from_browser=None):
    """
    Downloads audio-only stream from YouTube video

    Args:
        url: YouTube video URL
        video_id: YouTube video ID (for filename)
        cookies_from_browser: Optional browser name for cookie authentication (e.g., 'chrome')

    Returns:
        tuple: (audio_path: str or None, error: str or None)
    """
    try:
        import yt_dlp
        import tempfile
        import os
    except ImportError as e:
        return None, f"Missing dependency: {str(e)}"

    try:
        # Create temporary directory for audio file
        audio_dir = tempfile.mkdtemp(prefix='youtube_audio_')
        # Don't include extension - let yt-dlp handle it
        audio_base = os.path.join(audio_dir, f"audio_{video_id}")

        # Configure yt-dlp to download audio only
        ydl_opts = {
            'format': 'bestaudio/best',
            'quiet': True,
            'no_warnings': True,
            'outtmpl': audio_base,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
            }],
            **_build_cookie_opts(cookies_from_browser),
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("⏳ Downloading audio...", file=sys.stderr)
            ydl.download([url])

        # Find the actual audio file (yt-dlp adds .mp3 extension)
        audio_path = f"{audio_base}.mp3"
        if not os.path.exists(audio_path):
            # Sometimes yt-dlp might name it differently, find any .mp3 in the dir
            import glob
            mp3_files = glob.glob(os.path.join(audio_dir, "*.mp3"))
            if mp3_files:
                audio_path = mp3_files[0]
            else:
                return None, f"Audio file not found in {audio_dir}"

        return audio_path, None

    except yt_dlp.utils.DownloadError as e:
        error_msg = str(e)
        if _is_bot_detection(error_msg) and not cookies_from_browser:
            print(f"⚠️ YouTube bot detection during audio download. Retrying with {DEFAULT_COOKIE_BROWSER} cookies...", file=sys.stderr)
            return download_audio(url, video_id, cookies_from_browser=DEFAULT_COOKIE_BROWSER)
        if _is_bot_detection(error_msg):
            return None, (
                f"YouTube bot detection triggered during audio download. "
                f"Cookies from '{cookies_from_browser}' did not resolve it.\n"
                f"Try: --cookies-from-browser firefox"
            )
        return None, f"Audio download failed: {error_msg}"

    except Exception as e:
        return None, f"Audio download failed: {str(e)}"


def transcribe_with_mlx_whisper(audio_path):
    """
    Transcribes audio using mlx-whisper (Apple Silicon native GPU acceleration)

    Uses large-v3 model via MLX framework for optimal performance on M-series chips.
    Leverages unified memory and GPU cores natively.
    Downloads model automatically on first run.

    Args:
        audio_path: Path to audio file

    Returns:
        tuple: (transcript: str or None, error: str or None)
    """
    try:
        import mlx_whisper
    except ImportError:
        return None, "mlx-whisper not installed. Run: pip install mlx-whisper"

    try:
        print("⏳ Loading Whisper model (MLX, Apple Silicon GPU)...", file=sys.stderr)

        # Use large-v3-turbo MLX model — fast, accurate, ~800MB
        # MLX runs natively on Apple Silicon GPU (Metal), no CUDA needed
        model_repo = "mlx-community/whisper-large-v3-turbo"

        print("⏳ Transcribing audio (this may take 10-60 seconds on M4 Max)...", file=sys.stderr)

        result = mlx_whisper.transcribe(
            audio_path,
            path_or_hf_repo=model_repo,
            language=None,  # Auto-detect language
            verbose=False,
        )

        transcript = result.get("text", "")

        if not transcript.strip():
            return None, "Transcription produced empty result"

        return transcript, None

    except Exception as e:
        return None, f"mlx-whisper transcription failed: {str(e)}"


def transcribe_with_openai_whisper(audio_path, model_name="medium"):
    """
    Transcribes audio using openai-whisper (local, CPU or CUDA).

    Pure-Python Whisper from OpenAI. Runs on CPU on any platform; uses CUDA
    automatically when a compatible torch build and GPU are available. This is
    the default backend off Apple Silicon (Linux, Intel Mac, WSL2).

    Requires system ffmpeg. Downloads the model automatically on first run
    (cached under ~/.cache/whisper/).

    Args:
        audio_path: Path to audio file
        model_name: Whisper model size (default "medium" — good accuracy/speed
            trade-off on CPU; use "large-v3" for best accuracy if you have time)

    Returns:
        tuple: (transcript: str or None, error: str or None)
    """
    try:
        import whisper
    except ImportError:
        return None, (
            "openai-whisper not installed. "
            "Run: pip install -r .claude/tools/youtube/requirements-cpu.txt"
        )

    try:
        print(f"⏳ Loading Whisper model '{model_name}' (openai-whisper, CPU/CUDA)...", file=sys.stderr)

        model = whisper.load_model(model_name)

        print("⏳ Transcribing audio (CPU is slower than GPU; this may take a few minutes)...", file=sys.stderr)

        result = model.transcribe(audio_path, verbose=False)

        transcript = result.get("text", "")

        if not transcript.strip():
            return None, "Transcription produced empty result"

        return transcript, None

    except Exception as e:
        return None, f"openai-whisper transcription failed: {str(e)}"


def transcribe_with_openai_api(audio_path, api_key):
    """
    Transcribes audio using OpenAI Whisper API

    Requires OPENAI_API_KEY environment variable
    File size limit: 25 MB

    Args:
        audio_path: Path to audio file
        api_key: OpenAI API key

    Returns:
        tuple: (transcript: str or None, error: str or None)
    """
    try:
        from openai import OpenAI
        import os
    except ImportError:
        return None, "openai package not installed. Run: pip install openai"

    try:
        # Check file size (API limit: 25 MB)
        file_size = os.path.getsize(audio_path)
        if file_size > 25 * 1024 * 1024:
            return None, "Audio file too large for OpenAI API (>25 MB). Use local transcription instead."

        print("⏳ Transcribing with OpenAI API...", file=sys.stderr)

        client = OpenAI(api_key=api_key)

        with open(audio_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                response_format="text"
            )

        if not transcript.strip():
            return None, "Transcription produced empty result"

        return transcript, None

    except Exception as e:
        return None, f"OpenAI API transcription failed: {str(e)}"


def process_url(url, cookies_from_browser=None):
    """
    Complete processing pipeline: validate, extract metadata, transcribe

    Args:
        url: YouTube video URL
        cookies_from_browser: Optional browser name for cookie authentication (e.g., 'chrome')

    Returns:
        dict: JSON-serializable result with success, transcript, metadata, error fields
    """
    import os
    import shutil

    # Step 1: Validate URL
    valid, video_id_or_error = validate_url(url)
    if not valid:
        return {
            'success': False,
            'transcript': None,
            'metadata': None,
            'error': video_id_or_error
        }

    video_id = video_id_or_error

    # Step 2: Extract metadata
    metadata, error = extract_metadata(url, cookies_from_browser=cookies_from_browser)
    if error:
        return {
            'success': False,
            'transcript': None,
            'metadata': None,
            'error': error
        }

    # Step 3: Try to extract captions with markitdown
    transcript, error = transcribe(url)

    # Check if transcript looks like only metadata (not a real transcription)
    is_only_metadata = False
    if transcript and not error:
        # Indicators that markitdown returned only metadata, not a real transcript
        metadata_indicators = [
            "Video Metadata",
            "Keywords:",
            "Runtime:",
            "### Description",
            "### Video Metadata"
        ]
        # If transcript contains metadata indicators, it's probably not a real transcript
        # Real transcripts are spoken words, not structured metadata
        if any(indicator in transcript for indicator in metadata_indicators):
            is_only_metadata = True
            print("⚠️ markitdown returned only metadata, not a real transcript", file=sys.stderr)

    # If transcription failed, no captions available, or only metadata, use audio transcription
    if error or (transcript and "does not have captions available" in transcript) or is_only_metadata:
        print("⚠️ Captions not available. Attempting audio transcription...", file=sys.stderr)

        # Download audio
        # Use cookies from metadata extraction if bot detection was bypassed
        effective_cookies = cookies_from_browser
        if not effective_cookies and metadata and metadata.get('note') and DEFAULT_COOKIE_BROWSER in metadata.get('note', ''):
            effective_cookies = DEFAULT_COOKIE_BROWSER
        audio_path, download_error = download_audio(url, video_id, cookies_from_browser=effective_cookies)
        if download_error:
            return {
                'success': False,
                'transcript': None,
                'metadata': metadata,
                'error': download_error
            }

        # Choose the local transcription backend for this platform.
        # Apple Silicon → mlx-whisper (Metal GPU); else → openai-whisper (CPU/CUDA).
        # Both are free and local. Fall back to the OpenAI cloud API only if the
        # local backend fails and an API key is set.
        backend = pick_backend()
        if backend == "mlx":
            audio_transcript, audio_error = transcribe_with_mlx_whisper(audio_path)
        else:
            audio_transcript, audio_error = transcribe_with_openai_whisper(audio_path)

        if audio_error:
            print(f"⚠️ Local transcription ({backend}) failed: {audio_error}", file=sys.stderr)
            api_key = os.environ.get('OPENAI_API_KEY')
            if api_key and os.path.getsize(audio_path) < 25 * 1024 * 1024:
                print("⏳ Falling back to OpenAI API...", file=sys.stderr)
                audio_transcript, audio_error = transcribe_with_openai_api(audio_path, api_key)

        # Cleanup temporary audio file
        try:
            audio_dir = os.path.dirname(audio_path)
            shutil.rmtree(audio_dir)
            print("✓ Cleaned up temporary files", file=sys.stderr)
        except Exception as cleanup_error:
            print(f"⚠️ Warning: Failed to cleanup temp files: {cleanup_error}", file=sys.stderr)

        # Check if audio transcription succeeded
        if audio_error:
            return {
                'success': False,
                'transcript': None,
                'metadata': metadata,
                'error': audio_error
            }

        transcript = format_transcript(audio_transcript)
        print("✓ Audio transcription complete!", file=sys.stderr)

    # Success
    result = {
        'success': True,
        'transcript': transcript,
        'metadata': metadata,
        'error': None
    }
    if metadata and metadata.get('note'):
        result['note'] = metadata['note']
    return result


def test_environment():
    """
    Tests that all required dependencies are installed

    Returns:
        int: Exit code (0 = success, 1 = failure)
    """
    checks = []

    # Check markitdown
    try:
        from markitdown import MarkItDown
        checks.append(('markitdown', True, None))
    except ImportError as e:
        checks.append(('markitdown', False, str(e)))

    # Check yt-dlp
    try:
        import yt_dlp
        checks.append(('yt-dlp', True, None))
    except ImportError as e:
        checks.append(('yt-dlp', False, str(e)))

    # Check python-dateutil
    try:
        import dateutil
        checks.append(('python-dateutil', True, None))
    except ImportError as e:
        checks.append(('python-dateutil', False, str(e)))

    # Check requests
    try:
        import requests
        checks.append(('requests', True, None))
    except ImportError as e:
        checks.append(('requests', False, str(e)))

    # Check the local Whisper backend required for THIS platform.
    # The non-active backend is not required and is not checked here.
    backend = pick_backend()
    if backend == "mlx":
        try:
            import mlx_whisper
            checks.append(('mlx-whisper (Apple Silicon)', True, None))
        except ImportError as e:
            checks.append(('mlx-whisper (Apple Silicon)', False, str(e)))
    else:
        try:
            import whisper  # openai-whisper
            checks.append(('openai-whisper (CPU/CUDA)', True, None))
        except ImportError as e:
            checks.append(('openai-whisper (CPU/CUDA)', False, str(e)))

    # Check openai (optional, for cloud API transcription fallback)
    try:
        from openai import OpenAI
        checks.append(('openai', True, None))
    except ImportError as e:
        checks.append(('openai (optional)', False, str(e)))

    # Print results
    all_passed = True
    for package, passed, error in checks:
        if passed:
            print(f"✓ {package}")
        else:
            # openai is optional, don't fail on it
            if '(optional)' in package:
                print(f"⚠ {package}: Not installed (optional)")
            else:
                print(f"✗ {package}: {error}")
                all_passed = False

    if all_passed:
        print("\n✓ All required checks passed!")
        return 0
    else:
        print("\n✗ Some dependencies are missing. Run: pip install -r requirements.txt")
        return 1


def main():
    """
    CLI entry point

    Usage:
        python transcribe.py --test                                          # Test environment
        python transcribe.py "https://youtube.com/..."                       # Transcribe video
        python transcribe.py --cookies-from-browser chrome "https://..."     # With browser cookies
    """
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python transcribe.py --test")
        print('  python transcribe.py "https://youtube.com/watch?v=VIDEO_ID"')
        print('  python transcribe.py --cookies-from-browser chrome "https://youtube.com/watch?v=VIDEO_ID"')
        return 1

    # Test mode
    if sys.argv[1] == '--test':
        return test_environment()

    # Parse arguments
    cookies_from_browser = None
    url = None

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == '--cookies-from-browser' and i + 1 < len(args):
            cookies_from_browser = args[i + 1]
            i += 2
        elif not args[i].startswith('--'):
            url = args[i]
            i += 1
        else:
            print(f"Unknown option: {args[i]}", file=sys.stderr)
            return 1

    if not url:
        print("Error: No YouTube URL provided.", file=sys.stderr)
        return 1

    result = process_url(url, cookies_from_browser=cookies_from_browser)

    # Output JSON to stdout
    print(json.dumps(result, indent=2, ensure_ascii=False))

    return 0 if result['success'] else 1


if __name__ == '__main__':
    sys.exit(main())
