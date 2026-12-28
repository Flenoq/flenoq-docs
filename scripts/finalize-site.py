"""Fix the Spanish 404 page's root-relative URLs for its /es/ mount."""
import re
from pathlib import Path

page = Path(__file__).resolve().parents[1] / "site/es/404.html"
html = page.read_text(encoding="utf-8")


def mount(tag):
    text = tag.group()
    if 'hreflang="en"' in text:
        return text
    return re.sub(r'(href|src)="/(?!es(?:/|"))', r'\1="/es/', text)


page.write_text(re.sub(r"<[^>]+>", mount, html), encoding="utf-8")
