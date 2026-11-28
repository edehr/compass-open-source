#!/usr/bin/env python3
"""Verify that every relative markdown link resolves to a real file in the repo.

GitBook publishes pages at URLs derived from SUMMARY.md nesting, which can
differ from a file's actual path on disk. Internal links are still resolved
against the file's real path, so checking that here catches the class of bug
where a relative link (e.g. too many/too few `../`) points at a path that
doesn't exist -- before it ships as a 404 on the published site.

This also flags links that point directly at the GitHub repo instead of a
relative markdown link. GitBook falls back to a raw GitHub blob URL when a
page exists on disk but isn't wired into SUMMARY.md, so a link of this shape
is a signal that the target page isn't actually published on the site.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]

# GitBook writes unresolvable links as GitHub URLs into whichever repo it syncs
# with. This repo was seeded from edehr/compass-edehr, so match both.
REPO_URL_PREFIXES = (
    "https://github.com/edehr/compass-open-source/",
    "https://github.com/edehr/compass-edehr/",
)

LINK_RE = re.compile(r'\[([^\]]*)\]\(([^)]+)\)')
FENCED_CODE_RE = re.compile(r'```.*?```', re.DOTALL)
INLINE_CODE_RE = re.compile(r'`[^`\n]+`')


def strip_code(text):
    """Blank out fenced/inline code spans so example syntax isn't treated as a real link."""
    text = FENCED_CODE_RE.sub(lambda m: re.sub(r'[^\n]', ' ', m.group(0)), text)
    text = INLINE_CODE_RE.sub(lambda m: ' ' * len(m.group(0)), text)
    return text


def iter_md_files():
    for p in ROOT.rglob("*.md"):
        if "/.git/" in str(p):
            continue
        yield p


def main():
    broken = []
    repo_links = []
    checked = 0

    for md_file in iter_md_files():
        text = md_file.read_text(encoding="utf-8", errors="replace")
        scan_text = strip_code(text)
        for match in LINK_RE.finditer(scan_text):
            link_text, target = match.groups()
            target = target.strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1].strip()
            if not target:
                continue

            if target.startswith(REPO_URL_PREFIXES):
                line_no = text[: match.start()].count("\n") + 1
                repo_links.append((md_file, line_no, link_text, target))
                continue

            if target.startswith(("http://", "https://", "mailto:", "#", "/")):
                continue  # external URL, anchor-only, or absolute site path

            path_part = unquote(target.split("#", 1)[0])
            if not path_part:
                continue

            resolved = (md_file.parent / path_part).resolve()
            checked += 1
            if not resolved.exists():
                line_no = text[: match.start()].count("\n") + 1
                broken.append((md_file, line_no, link_text, target))

    print(f"Checked {checked} relative links across markdown files.\n")

    if broken:
        print(f"Found {len(broken)} broken relative link(s):\n")
        for md_file, line_no, link_text, target in broken:
            rel = md_file.relative_to(ROOT)
            print(f"{rel}:{line_no}  [{link_text}]({target})")
            print(f"::error file={rel},line={line_no}::Broken relative link: ({target}) does not resolve to a file")

    if repo_links:
        print(f"Found {len(repo_links)} link(s) pointing at the GitHub repo instead of a relative link:\n")
        for md_file, line_no, link_text, target in repo_links:
            rel = md_file.relative_to(ROOT)
            print(f"{rel}:{line_no}  [{link_text}]({target})")
            print(f"::error file={rel},line={line_no}::Link points at the GitHub repo, not the published site -- likely not wired into SUMMARY.md: ({target})")

    if broken or repo_links:
        return 1

    print("No broken relative links found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
