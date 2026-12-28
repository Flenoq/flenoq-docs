"""Check bilingual section coverage and local links in the combined static build."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
errors = []


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        self.links.extend(value for key, value in attrs if key in {"href", "src"} and value)


for section in ("cli", "guides", "product", "console"):
    es = {p.name for p in (ROOT / "docs" / section).glob("*.md")}
    en = {p.name for p in (ROOT / "docs-en" / section).glob("*.md")}
    if es != en or not en:
        errors.append(f"{section} translations differ: es={es - en}, en={en - es}")

# Shared guides must point to the concept and both interface-specific paths.
for root in ("docs", "docs-en"):
    for guide in (ROOT / root / "guides").glob("*.md"):
        if guide.name == "index.md":
            continue
        content = guide.read_text(encoding="utf-8")
        for section in ("product", "console", "cli"):
            if f"../{section}/" not in content:
                errors.append(f"{guide.relative_to(ROOT)}: missing {section} link")
        if "```" in content:
            errors.append(f"{guide.relative_to(ROOT)}: put interface commands in the CLI section")


for page in SITE.rglob("*.html"):
    parser = Links()
    parser.feed(page.read_text(encoding="utf-8"))
    for link in parser.links:
        url = urlsplit(link)
        if url.scheme or url.netloc or not url.path:
            continue
        path = unquote(url.path)
        target = (SITE / path.lstrip("/") if path.startswith("/") else page.parent / path).resolve()
        if target.is_dir():
            target /= "index.html"
        if not target.is_file():
            errors.append(f"{page.relative_to(SITE)}: {link}")

for home in (SITE / "index.html", SITE / "es/index.html"):
    if home.is_file():
        html = home.read_text(encoding="utf-8")
        if "github.com/Flenoq" not in html or "Made with" in html:
            errors.append(f"{home.relative_to(SITE)}: invalid footer")

if not (SITE / "es/index.html").is_file() or not (SITE / "index.html").is_file():
    errors.append("Missing language build")
if errors:
    raise SystemExit("\n".join(errors))
print("Bilingual section coverage and local links verified.")
