"""Convert docs/system_prompt.md into a Google-Docs-importable HTML file.

Drag the resulting .html into Google Drive, then right-click → Open with
Google Docs. Headings, lists, and code blocks all import cleanly.

Run:
    .venv/bin/python scripts/export_system_prompt.py
"""
from __future__ import annotations

from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "docs" / "system_prompt.md"
OUT = ROOT / "docs" / "system_prompt.html"

TITLE = "Owner Activation Coach — system prompt (v1)"

CSS = """
body { font-family: Arial, sans-serif; max-width: 7.5in; margin: 0.75in auto;
       line-height: 1.4; color: #222; }
h1 { font-size: 22pt; }
h2 { font-size: 16pt; margin-top: 1.5em; }
h3 { font-size: 13pt; }
code { font-family: 'Courier New', monospace; font-size: 10.5pt; }
pre { background: #f5f5f5; padding: 12pt; border: 1px solid #ddd;
      white-space: pre-wrap; font-family: 'Courier New', monospace;
      font-size: 10.5pt; line-height: 1.35; }
blockquote { border-left: 3px solid #888; padding-left: 12pt;
             color: #555; margin-left: 0; }
ul { margin-top: 0.3em; }
"""


def main() -> None:
    md_text = SRC.read_text(encoding="utf-8")
    body_html = markdown.markdown(
        md_text,
        extensions=["fenced_code", "tables", "sane_lists"],
    )
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{TITLE}</title>
<style>{CSS}</style>
</head>
<body>
{body_html}
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
