#!/usr/bin/env python3
"""
Web Article Fetcher for Life-OS
Extracts article content from web pages using readability-lxml (Mozilla's Readability algorithm).
Optional --playwright flag for JS-rendered sites.
"""

import sys
import json
import re
from urllib.parse import urlparse

# Realistic browser User-Agent
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

REQUEST_TIMEOUT = 15
PLAYWRIGHT_TIMEOUT = 30000  # ms


def fetch_with_readability(url):
    """
    Tier 1: Fetch article using requests + readability-lxml.
    Fast, handles most well-structured sites.
    """
    import requests
    from readability import Document
    from lxml.html.clean import Cleaner

    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
    }

    resp = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT, allow_redirects=True)
    resp.raise_for_status()

    doc = Document(resp.text)
    title = doc.title()
    html_content = doc.summary()

    # Convert HTML to plain text / markdown
    content_md = html_to_markdown(html_content)
    word_count = len(content_md.split())

    # Extract author from meta tags
    author = extract_author(resp.text)

    return {
        "success": word_count > 50,
        "title": title,
        "author": author,
        "content": content_md,
        "word_count": word_count,
        "url": url,
        "tier_used": "readability",
        "error": None if word_count > 50 else "Readability extracted too little content",
    }


def fetch_with_playwright(url):
    """
    Tier 2: Fetch article using Playwright headless browser + readability-lxml.
    Handles JS-rendered content, lazy loading, anti-bot protections.
    """
    from playwright.sync_api import sync_playwright
    from readability import Document

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent=USER_AGENT,
            locale="pt-BR",
            viewport={"width": 1280, "height": 720},
        )
        page = context.new_page()
        page.goto(url, wait_until="networkidle", timeout=PLAYWRIGHT_TIMEOUT)

        # Scroll down to trigger lazy-loaded content
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(1500)

        html = page.content()
        browser.close()

    doc = Document(html)
    title = doc.title()
    html_content = doc.summary()

    content_md = html_to_markdown(html_content)
    word_count = len(content_md.split())

    author = extract_author(html)

    return {
        "success": word_count > 50,
        "title": title,
        "author": author,
        "content": content_md,
        "word_count": word_count,
        "url": url,
        "tier_used": "playwright",
        "error": None if word_count > 50 else "Playwright extracted too little content",
    }


def html_to_markdown(html):
    """Convert HTML fragment to clean markdown-ish text."""
    if not html:
        return ""

    from lxml import etree
    from lxml.html import fromstring, tostring

    try:
        tree = fromstring(html)
    except Exception:
        # Fallback: strip tags with regex
        text = re.sub(r"<[^>]+>", "", html)
        return re.sub(r"\n{3,}", "\n\n", text).strip()

    lines = []

    def walk(el, depth=0):
        tag = el.tag if isinstance(el.tag, str) else ""

        # Headings
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            text = (el.text_content() or "").strip()
            if text:
                lines.append(f"\n{'#' * level} {text}\n")
            return

        # Paragraphs
        if tag == "p":
            text = (el.text_content() or "").strip()
            if text:
                lines.append(f"\n{text}\n")
            return

        # List items
        if tag == "li":
            text = (el.text_content() or "").strip()
            if text:
                lines.append(f"- {text}")
            return

        # Code blocks
        if tag == "pre":
            code = (el.text_content() or "").strip()
            if code:
                lines.append(f"\n```\n{code}\n```\n")
            return

        # Blockquotes
        if tag == "blockquote":
            text = (el.text_content() or "").strip()
            if text:
                quoted = "\n".join(f"> {line}" for line in text.split("\n"))
                lines.append(f"\n{quoted}\n")
            return

        # Recurse into children for other tags
        for child in el:
            walk(child, depth + 1)

    walk(tree)

    result = "\n".join(lines)
    # Clean up excessive whitespace
    result = re.sub(r"\n{3,}", "\n\n", result)
    return result.strip()


def extract_author(html):
    """Try to extract author from common meta tags."""
    patterns = [
        r'<meta\s+name=["\']author["\']\s+content=["\']([^"\']+)["\']',
        r'<meta\s+content=["\']([^"\']+)["\']\s+name=["\']author["\']',
        r'<meta\s+property=["\']article:author["\']\s+content=["\']([^"\']+)["\']',
        r'"author"\s*:\s*"([^"]+)"',
        r'"author"\s*:\s*\{\s*"name"\s*:\s*"([^"]+)"',
    ]
    for pattern in patterns:
        match = re.search(pattern, html, re.IGNORECASE)
        if match:
            return match.group(1).strip()
    return None


def test_environment():
    """Test that dependencies are installed and working."""
    results = {}

    # Test requests
    try:
        import requests
        results["requests"] = f"OK (v{requests.__version__})"
    except ImportError:
        results["requests"] = "MISSING - pip install requests"

    # Test readability-lxml
    try:
        from readability import Document
        results["readability-lxml"] = "OK"
    except ImportError:
        results["readability-lxml"] = "MISSING - pip install readability-lxml"

    # Test lxml
    try:
        import lxml
        results["lxml"] = f"OK (v{lxml.__version__})"
    except ImportError:
        results["lxml"] = "MISSING - pip install lxml"

    # Test lxml_html_clean
    try:
        import lxml_html_clean
        results["lxml_html_clean"] = "OK"
    except ImportError:
        results["lxml_html_clean"] = "MISSING - pip install lxml_html_clean"

    # Test playwright (optional)
    try:
        from playwright.sync_api import sync_playwright
        results["playwright"] = "OK (optional - for Tier 2)"
    except ImportError:
        results["playwright"] = "NOT INSTALLED (optional - pip install playwright && playwright install chromium)"

    print("=== fetch_article.py Environment Test ===")
    all_core_ok = True
    for dep, status in results.items():
        icon = "✓" if status.startswith("OK") else ("⚠" if "optional" in status.lower() or "NOT INSTALLED" in status else "✗")
        print(f"  {icon} {dep}: {status}")
        if "MISSING" in status and dep != "playwright":
            all_core_ok = False

    if all_core_ok:
        print("\n✓ Core dependencies OK. Ready to fetch articles.")
    else:
        print("\n✗ Missing core dependencies. Run:")
        print("  pip install -r .claude/tools/web/requirements.txt")

    return 0 if all_core_ok else 1


def main():
    """
    CLI entry point

    Usage:
        python fetch_article.py --test                    # Test environment
        python fetch_article.py "https://example.com"     # Fetch with readability (Tier 1)
        python fetch_article.py --playwright "https://..."  # Fetch with Playwright (Tier 2)
    """
    if len(sys.argv) < 2:
        print("Usage:")
        print('  python fetch_article.py --test')
        print('  python fetch_article.py "https://example.com/article"')
        print('  python fetch_article.py --playwright "https://example.com/article"')
        return 1

    if sys.argv[1] == "--test":
        return test_environment()

    # Parse arguments
    use_playwright = False
    url = None

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--playwright":
            use_playwright = True
            i += 1
        elif not args[i].startswith("--"):
            url = args[i]
            i += 1
        else:
            print(f"Unknown option: {args[i]}", file=sys.stderr)
            return 1

    if not url:
        print("Error: No URL provided.", file=sys.stderr)
        return 1

    try:
        if use_playwright:
            result = fetch_with_playwright(url)
        else:
            result = fetch_with_readability(url)
    except Exception as e:
        result = {
            "success": False,
            "title": None,
            "author": None,
            "content": None,
            "word_count": 0,
            "url": url,
            "tier_used": "playwright" if use_playwright else "readability",
            "error": str(e),
        }

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
