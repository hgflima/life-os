#!/usr/bin/env python3
"""
Auto-linking determinístico para notas em 03-knowledge/.

Estratégia: para cada cluster definido em CLUSTERS, se o arquivo pertence ao cluster
e ainda não tem wikilink pra MOC correspondente, insere `**Part of:** [[moc-x]]`
logo após o frontmatter + H1.

Idempotente: não duplica insercao se o wikilink ja existir no body.

Usage:
  python3 scripts/auto-link-knowledge.py --dry-run
  python3 scripts/auto-link-knowledge.py --apply
"""

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = REPO_ROOT / "03-knowledge"

# Map folders under 03-knowledge/ to the MOC every note inside them belongs to.
#
# Each entry is (path_prefix_relative_to_03-knowledge, moc_filename_without_md).
# Edit this list to match your own vault. With an empty list the script is a
# no-op. Example:
#
#   CLUSTERS = [
#       ("resources/ai-tools/claude-code/", "moc-claude-code"),
#       ("areas/health/adhd/", "moc-adhd"),
#   ]
CLUSTERS = []


def cluster_for(path: Path) -> str | None:
    rel = path.relative_to(KNOWLEDGE_DIR).as_posix() + "/"
    for prefix, moc in CLUSTERS:
        if rel.startswith(prefix):
            return moc
    return None


def inject_part_of(content: str, moc: str) -> tuple[bool, str]:
    wikilink = f"[[{moc}]]"
    if wikilink in content:
        return False, content

    lines = content.split("\n")
    # Find end of frontmatter
    if not lines or lines[0].strip() != "---":
        return False, content
    fm_end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            fm_end = i
            break
    if fm_end is None:
        return False, content

    # Find H1 after frontmatter; insert after it
    insert_at = fm_end + 1
    for j in range(fm_end + 1, min(fm_end + 10, len(lines))):
        if lines[j].startswith("# "):
            insert_at = j + 1
            break

    # Insert a blank line + footer + blank line
    inserted = [""] if insert_at > 0 and lines[insert_at - 1].strip() else []
    inserted += [f"**Part of:** [[{moc}]]", ""]
    new_lines = lines[:insert_at] + inserted + lines[insert_at:]
    return True, "\n".join(new_lines)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    files = sorted(KNOWLEDGE_DIR.rglob("*.md"))
    changed = 0
    skipped = 0
    total = 0
    for path in files:
        # Skip MOCs themselves and people/
        rel = path.relative_to(KNOWLEDGE_DIR).as_posix()
        if rel.startswith("mocs/") or rel.startswith("people/"):
            continue
        moc = cluster_for(path)
        if moc is None:
            continue
        total += 1
        content = path.read_text(encoding="utf-8")
        did, new_content = inject_part_of(content, moc)
        if not did:
            skipped += 1
            print(f"  [.] {rel} (already linked or no H1)")
            continue
        changed += 1
        print(f"  [M] {rel} → {moc}")
        if args.apply:
            path.write_text(new_content, encoding="utf-8")

    print()
    print(f"Cluster files: {total}")
    print(f"Modified: {changed}")
    print(f"Skipped (already linked): {skipped}")
    if args.dry_run:
        print("\n[DRY RUN] No files written.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
