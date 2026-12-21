"""Replace Mermaid diagram blocks with rendered PNG images for Word/PDF builds.

Run this on a temporary staged Markdown copy, never on a source repo file.
It renders each ``mermaid`` fence (and plain fences whose first line starts with
flowchart, graph, sequenceDiagram or erDiagram) to PNG with the headless
Mermaid CLI and replaces the block with an image sized for a Word page.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from community_diagrams import (  # noqa: E402
    _CLOSING,
    _FENCE,
    _HEADING,
    _MERMAID,
    _escape_alt,
    _render,
    _sanitize_mermaid,
    _write,
)

DEFAULT_WIDTH_IN = 6.5
_PLAIN_DIAGRAM_START = re.compile(
    r"^\s*(?:flowchart|graph|sequenceDiagram|erDiagram)\b"
)
_FLOWCHART_START = re.compile(r"^\s*(?:flowchart|graph)\b")


def _alt_text(heading: str, ordinal: int) -> str:
    heading = " ".join(heading.split())
    return f"{heading} diagram" if heading else f"Diagram {ordinal}"


def prepare_docx_diagrams(
    markdown: str,
    slug: str,
    images: Path,
    temporary: Path,
    cli: str,
    browser: str | None,
    width_in: float = DEFAULT_WIDTH_IN,
) -> tuple[str, list[Path]]:
    """Return Markdown with each diagram block replaced by a PNG image line."""
    lines = markdown.splitlines(keepends=True)
    out: list[str] = []
    generated: list[Path] = []
    heading = ""
    ordinal = 0
    in_other_fence = False
    i = 0

    while i < len(lines):
        line = lines[i]
        noeol = line.rstrip("\r\n")
        eol = "\r\n" if line.endswith("\r\n") else "\n" if line.endswith("\n") else ""

        if in_other_fence:
            out.append(line)
            if _CLOSING.match(noeol):
                in_other_fence = False
            i += 1
            continue

        match = _HEADING.match(noeol)
        if match:
            heading = match.group(2).strip()

        labeled = bool(_MERMAID.match(noeol))
        plain_diagram = (
            not labeled
            and bool(_FENCE.match(noeol))
            and i + 1 < len(lines)
            and bool(_PLAIN_DIAGRAM_START.match(lines[i + 1].rstrip("\r\n")))
        )
        if labeled or plain_diagram:
            j = i + 1
            block: list[str] = []
            while j < len(lines) and not _CLOSING.match(lines[j].rstrip("\r\n")):
                block.append(lines[j])
                j += 1
            if j >= len(lines):
                out.extend(lines[i:])
                break

            ordinal += 1
            stem = f"{slug}-{ordinal}"
            images.mkdir(parents=True, exist_ok=True)
            temporary.mkdir(parents=True, exist_ok=True)
            mmd = temporary / f"{stem}.mmd"
            block_text = "".join(block)
            if block and _FLOWCHART_START.match(block[0]):
                block_text = _sanitize_mermaid(block_text)
            _write(mmd, block_text)
            png_path = images / f"{stem}.png"
            _render(
                mmd,
                temporary / f"{stem}.svg",
                png_path,
                temporary,
                stem,
                cli,
                browser,
                formats=("png",),
            )
            generated.append(png_path)

            caption = _escape_alt(_alt_text(heading, ordinal))
            out.append(
                f"![{caption}](<{png_path.resolve().as_posix()}>)"
                f"{{width={width_in:g}in}}{eol}"
            )
            i = j + 1
            continue

        if _FENCE.match(noeol):
            in_other_fence = True

        out.append(line)
        i += 1

    if ordinal == 0:
        return markdown, []
    return "".join(out), generated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Staged Markdown input")
    parser.add_argument("output", type=Path, help="Markdown output with PNG images")
    parser.add_argument("--slug", required=True, help="Stem prefix for rendered PNGs")
    parser.add_argument("--images", type=Path, required=True, help="Directory for rendered PNGs")
    parser.add_argument("--mermaid-cli", default=shutil.which("mmdc"),
                        help="Mermaid CLI executable or .js path (default: mmdc on PATH)")
    parser.add_argument("--mermaid-browser", default=None,
                        help="Optional browser executable for Mermaid CLI")
    parser.add_argument("--width", type=float, default=DEFAULT_WIDTH_IN,
                        help="Image width in inches (default: 6.5)")
    args = parser.parse_args(argv)
    markdown = args.source.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="mermaid-for-docx-") as temporary:
        converted, generated = prepare_docx_diagrams(
            markdown,
            args.slug,
            args.images,
            Path(temporary),
            args.mermaid_cli or "",
            args.mermaid_browser,
            width_in=args.width,
        )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as fh:
        fh.write(converted)
    print(f"Rendered {len(generated)} diagram(s) for {args.slug}:")
    for path in generated:
        print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
