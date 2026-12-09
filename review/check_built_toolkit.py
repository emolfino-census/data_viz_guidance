"""Check generated toolkit files and local delivery links after a Jekyll build."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "a" and "href" in values:
            self.urls.append(values["href"])
        if tag == "img" and "src" in values:
            self.urls.append(values["src"])


def main():
    config = (ROOT / "_config.yml").read_text(encoding="utf-8")
    match = re.search(r"^baseurl:\s*['\"]?([^'\"\n]*)", config, re.M)
    baseurl = match.group(1).strip().rstrip("/") if match else ""
    inventory = json.loads((ROOT / "review/page_inventory.json").read_text(encoding="utf-8"))
    outputs = []
    for page in inventory["assigned_pages"]:
        text = (ROOT / page["page"]).read_text(encoding="utf-8")
        permalink = re.search(r"^permalink:\s*(.+)$", text, re.M).group(1).strip().strip("'\"")
        outputs.append(SITE / permalink.lstrip("/"))
    outputs += [SITE / "toolkit-reproduction.html", SITE / "toolkit-readiness.html", SITE / "histogram-r.html", SITE / "toolkit-r.html"]
    checked = 0
    problems = []
    for output in outputs:
        if not output.is_file():
            problems.append("Missing generated page: " + str(output.relative_to(SITE)))
            continue
        parser = Links()
        parser.feed(output.read_text(encoding="utf-8"))
        for url in parser.urls:
            if not url:
                continue
            if "{{" in url or "{%" in url:
                problems.append("Unexpanded template URL: " + str(output.relative_to(SITE)))
                continue
            parsed = urlsplit(url)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            path = unquote(parsed.path)
            if baseurl and path.startswith(baseurl + "/"):
                path = path[len(baseurl):]
            target = SITE / path.lstrip("/") if path.startswith("/") else output.parent / path
            selected = any(part in path for part in (
                "assets/examples/", "visualization_type/assets/", "component/assets/",
                "ACS_Examples_Builder/", "review/", "toolkit-reproduction", "toolkit-readiness", "histogram-r", "toolkit-r"))
            if not selected:
                continue
            checked += 1
            if not target.is_file() and not (target.is_dir() and (target / "index.html").is_file()):
                problems.append(str(output.relative_to(SITE)) + " -> " + url)
    print(json.dumps({"generated_pages": len(outputs), "delivery_links_checked": checked,
                      "problems": problems,
                      "limits": "File existence after build; no visual, screen-reader, API, or participant evaluation"},
                     indent=2))
    if problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
