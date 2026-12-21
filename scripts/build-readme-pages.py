"""Rebuild the site's readmes/*.html pages from module README.md files.

Usage:
  python scripts/build-readme-pages.py --owner-root C:/path/to/owner-snapshots
  python scripts/build-readme-pages.py path/to/core.md path/to/ordinances.md ...

Each page keeps its existing HTML shell (head, header, release note, footer)
and replaces only the <main> contents with pandoc output for the README.
Relative links and images are rewritten to the module repository on GitHub.
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
READMES = ROOT / "readmes"
TITLE_SUFFIX = " | Townlight Windows Beta 1"

# slug, repository directory name, page title
MAPPING = (
    ("core", "core", "Townlight Core Manual"),
    ("code", "ordinances", "Townlight Code Manual"),
    ("meetings", "meetings", "Townlight Meetings Manual"),
    ("records", "sunshine", "Townlight Records Manual"),
    ("station", "station", "Townlight Station Manual"),
    ("planning", "plan", "Townlight Planning Manual"),
    ("zoning", "zone", "Townlight Zoning Manual"),
    ("permitting", "permit", "Townlight Permitting Manual"),
    ("inspections", "inspect", "Townlight Inspections Manual"),
    ("suite", "townlight", "Townlight Suite Manual"),
)
BY_SLUG = {slug: (repo, title) for slug, repo, title in MAPPING}
BY_REPO = {repo: (slug, title) for slug, repo, title in MAPPING}
SLUGS = {slug for slug, _, _ in MAPPING}


def map_url(attr: str, quote: str, url: str, owner_repo: str) -> str:
    if not url or url.startswith("#") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url) or url.startswith("//"):
        return f"{attr}={quote}{url}{quote}"
    if attr.lower() == "href":
        if url.startswith("docs/beta-1/"):
            new = "../" + url[len("docs/beta-1/"):]
        else:
            new = f"https://github.com/{owner_repo}/blob/HEAD/{url}"
    else:
        new = f"https://raw.githubusercontent.com/{owner_repo}/HEAD/{url}"
    return f"{attr}={quote}{new}{quote}"


def render_readme(markdown: str, slug: str, repo: str, title: str) -> Path:
    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise RuntimeError("Pandoc is required to build readme pages")
    rendered = subprocess.check_output(
        [pandoc, "--from=markdown+raw_html", "--to=html5", "--toc", "--toc-depth=2",
         "--standalone", "-M", "pagetitle=" + title],
        input=markdown, text=True, encoding="utf-8",
    )
    match = re.search(r"<body[^>]*>(.*?)</body>", rendered, re.S)
    if not match:
        raise RuntimeError(f"Pandoc did not render a body for {slug}")
    body = match.group(1)
    owner_repo = f"townlight/{repo}"
    body = re.sub(
        r"\b(href|src|srcset)\s*=\s*([\"'])(.*?)\2",
        lambda mo: map_url(mo.group(1), mo.group(2), mo.group(3), owner_repo),
        body,
        flags=re.I | re.S,
    )

    target = READMES / f"{slug}.html"
    shell_html = target.read_text(encoding="utf-8")
    mm = re.search(r"(<main\b[^>]*>)(.*?)(</main>)", shell_html, re.S | re.I)
    if not mm:
        raise RuntimeError(f"Shell has no <main>: {target}")
    out = shell_html[:mm.start(2)] + "\n" + body + shell_html[mm.end(2):]
    out, count = re.subn(r"<title>.*?</title>", lambda _: f"<title>{html.escape(title)}</title>",
                         out, count=1, flags=re.S | re.I)
    if not count:
        raise RuntimeError(f"Shell has no <title>: {target}")
    target.write_text(out, encoding="utf-8")
    return target


def slug_for_path(path: Path) -> tuple[str, str]:
    if path.stem in SLUGS:
        slug = path.stem
        return slug, BY_SLUG[slug][0]
    slug, _ = BY_REPO[path.parent.name]
    return slug, path.parent.name


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("md_files", nargs="*", type=Path,
                        help="README.md files to build; slug from file stem or parent repo directory")
    parser.add_argument("--owner-root", type=Path,
                        help="Folder of repo snapshots containing <repo>/README.md")
    parser.add_argument("--only", nargs="*", help="Limit --owner-root builds to these slugs")
    args = parser.parse_args()

    jobs: list[tuple[str, str, str, Path]] = []
    if args.owner_root:
        only = set(args.only) if args.only else None
        for slug, repo, title in MAPPING:
            if only is not None and slug not in only:
                continue
            source = args.owner_root / repo / "README.md"
            if not source.is_file():
                raise RuntimeError(f"README.md is missing: {source}")
            jobs.append((slug, repo, title, source))
    for path in args.md_files:
        if not path.is_file():
            raise RuntimeError(f"Markdown file is missing: {path}")
        slug, repo = slug_for_path(path)
        title = BY_SLUG[slug][1]
        jobs.append((slug, repo, title, path))
    if not jobs:
        parser.error("Provide --owner-root or one or more README.md paths")

    for slug, repo, title, source in jobs:
        target = render_readme(source.read_text(encoding="utf-8"), slug, repo, title)
        print(f"Built {target.relative_to(ROOT)} from {source}")


if __name__ == "__main__":
    main()
