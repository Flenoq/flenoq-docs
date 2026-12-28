"""Prefix root-relative HTML URLs for GitHub Pages project sites."""
import re
import sys
from pathlib import Path

base = sys.argv[1].rstrip("/")
if base:
    if not re.fullmatch(r"/[A-Za-z0-9._/-]+", base) or ".." in base:
        raise SystemExit("Invalid Pages base path")
    for page in Path("site").rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        html = re.sub(
            r'((?:href|src)=")/(?!/)',
            lambda match: match.group(1) + base + "/",
            html,
        )
        page.write_text(html, encoding="utf-8")
