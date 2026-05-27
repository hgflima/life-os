#!/usr/bin/env python3
"""
Migrate frontmatter of all notes in 03-knowledge/** to the new status convention.

Rule:
  - status: completed OR layer >= 2  →  status: distilled
  - caso contrario                    →  status: raw
  - remove o campo `layer` em todos os casos
  - preserva body 100% verbatim (edita apenas as linhas de frontmatter)

Usage:
  python3 scripts/migrate-knowledge-status.py --dry-run
  python3 scripts/migrate-knowledge-status.py --apply
"""

import argparse
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = REPO_ROOT / "03-knowledge"


def split_frontmatter(text: str):
    """Return (fm_text, body_text, fm_start_line, fm_end_line) or None if no frontmatter."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            fm_text = "\n".join(lines[1:i])
            body = "\n".join(lines[i + 1 :])
            return fm_text, body, 1, i
    return None


def decide_new_status(current_status, layer_value):
    """Return new status value based on migration rule."""
    if current_status == "completed":
        return "distilled"
    if isinstance(layer_value, int) and layer_value >= 2:
        return "distilled"
    return "raw"


def migrate_file(path: Path):
    """Return (changed, diff_summary, new_content)."""
    original = path.read_text(encoding="utf-8")
    parsed = split_frontmatter(original)
    if parsed is None:
        return False, f"SKIP (no frontmatter): {path.relative_to(REPO_ROOT)}", None

    fm_text, body, _, _ = parsed

    try:
        fm = yaml.safe_load(fm_text) or {}
    except yaml.YAMLError as e:
        return False, f"SKIP (yaml error: {e}): {path.relative_to(REPO_ROOT)}", None

    if not isinstance(fm, dict):
        return False, f"SKIP (frontmatter not a mapping): {path.relative_to(REPO_ROOT)}", None

    current_status = fm.get("status")
    layer_value = fm.get("layer")

    new_status = decide_new_status(current_status, layer_value)

    # Operate line by line on the frontmatter only.
    fm_lines = fm_text.split("\n")
    new_fm_lines = []
    status_found = False
    for line in fm_lines:
        # Remove layer line entirely (only top-level `layer:` keys).
        if re.match(r"^layer\s*:", line):
            continue
        # Replace status line.
        m = re.match(r"^(status\s*:)(\s*).*$", line)
        if m:
            new_fm_lines.append(f"{m.group(1)} {new_status}")
            status_found = True
            continue
        new_fm_lines.append(line)

    if not status_found:
        # Inject `status: <new>` as the last key of the frontmatter.
        # Drop any trailing blank lines from frontmatter to keep it tidy.
        while new_fm_lines and new_fm_lines[-1].strip() == "":
            new_fm_lines.pop()
        new_fm_lines.append(f"status: {new_status}")

    new_fm_text = "\n".join(new_fm_lines)
    new_content = f"---\n{new_fm_text}\n---\n{body}"

    changed = new_content != original
    summary = (
        f"{path.relative_to(REPO_ROOT)}: "
        f"status={current_status!r} layer={layer_value!r} → status={new_status!r}, "
        f"layer removed={'yes' if layer_value is not None else 'no'}"
    )
    return changed, summary, new_content


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true", help="Show what would change")
    g.add_argument("--apply", action="store_true", help="Apply changes")
    ap.add_argument(
        "--backup-dir",
        default=None,
        help="Backup directory (default: backup/pre-migration-<timestamp>)",
    )
    args = ap.parse_args()

    files = sorted(KNOWLEDGE_DIR.rglob("*.md"))
    if not files:
        print("No markdown files found under 03-knowledge/", file=sys.stderr)
        return 1

    results = []
    for path in files:
        changed, summary, new_content = migrate_file(path)
        results.append((path, changed, summary, new_content))

    total = len(results)
    changed_list = [r for r in results if r[1]]
    to_distilled = sum(1 for _, c, s, _ in results if c and "→ status: 'distilled'" in s)
    to_raw = sum(1 for _, c, s, _ in results if c and "→ status: 'raw'" in s)
    skipped = sum(1 for _, c, s, _ in results if not c and s.startswith("SKIP"))

    print(f"Total files scanned: {total}")
    print(f"Would change: {len(changed_list)}")
    print(f"  → distilled: {to_distilled}")
    print(f"  → raw: {to_raw}")
    print(f"Skipped (no frontmatter / parse error): {skipped}")
    print()

    for _, changed, summary, _ in results:
        marker = "M" if changed else "."
        print(f"  [{marker}] {summary}")

    if args.dry_run:
        print("\n[DRY RUN] No files written.")
        return 0

    # Apply path
    if not changed_list:
        print("\nNothing to apply.")
        return 0

    backup_dir = args.backup_dir or str(
        REPO_ROOT / "backup" / f"pre-migration-{datetime.now().strftime('%Y-%m-%d-%H%M%S')}"
    )
    backup_path = Path(backup_dir)
    backup_path.mkdir(parents=True, exist_ok=True)

    for path, changed, _, new_content in results:
        if not changed:
            continue
        rel = path.relative_to(REPO_ROOT)
        dest = backup_path / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest)
        path.write_text(new_content, encoding="utf-8")

    print(f"\n[APPLIED] {len(changed_list)} files modified.")
    print(f"[BACKUP] Originals saved to: {backup_path.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
