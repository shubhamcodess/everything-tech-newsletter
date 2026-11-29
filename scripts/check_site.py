"""Checks a built v2 site in dist/ before it ships. No network.

    python scripts/check_site.py [--url https://example.com/]

Fails (exit 1) on: an internal link or asset that points at nothing, a page with
leftover template code, no <title> or no canonical link, duplicate ids on a page,
a story card without its full-story template, or a feed / sitemap / JSON file that
doesn't parse. --url must match the address the site was built for (default the
same as scripts/site_v2.py).
"""
import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse
from xml.etree import ElementTree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.title, self.canonical, self.templates, self.stories = [], [], False, False, set(), set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])
        if a.get("id"):
            self.ids.append(a["id"])
            if tag == "template":
                self.templates.add(a["id"])
            if tag == "article" and re.fullmatch(r"s-\d+", a["id"]):
                self.stories.add(a["id"])
        if tag == "title":
            self.title = True
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = True


def target(base, path_from, link):
    """The file in dist/ a link resolves to, or None for links that leave the site."""
    u = urlparse(link)
    if u.scheme in ("http", "https", "mailto") or link.startswith("//"):
        return None
    if not u.path:  # "#s-4" or "?t=AI"
        return None
    path = unquote(u.path)
    if path.startswith("/"):
        if not path.startswith(base):
            return "OUTSIDE BASE"
        rel = path[len(base):]
    else:
        rel = os.path.normpath(os.path.join(os.path.dirname(path_from), path))
    full = os.path.join(DIST, rel)
    if os.path.isdir(full) or rel.endswith("/") or rel == "":
        full = os.path.join(full, "index.html")
    elif not os.path.splitext(full)[1]:
        full = os.path.join(full, "index.html")
    return full


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=os.environ.get("ET_SITE_URL") or "http://localhost:8000/")
    args = ap.parse_args()
    base = urlparse(args.url.rstrip("/") + "/").path or "/"
    if not os.path.isdir(DIST):
        sys.exit("dist/ is missing: run python scripts/site_v2.py first")

    errors, pages, links = [], 0, 0
    for d, _, files in os.walk(DIST):
        for f in files:
            full = os.path.join(d, f)
            rel = os.path.relpath(full, DIST)
            if f.endswith(".html"):
                pages += 1
                text = open(full, encoding="utf-8").read()
                if re.search(r"\{\{|\{%|%\}", text):
                    errors.append(f"{rel}: leftover template code")
                p = Page()
                p.feed(text)
                if not p.title:
                    errors.append(f"{rel}: no <title>")
                if not p.canonical:
                    errors.append(f"{rel}: no canonical link")
                dupes = {i for i in p.ids if p.ids.count(i) > 1}
                if dupes:
                    errors.append(f"{rel}: duplicate ids {sorted(dupes)[:5]}")
                missing = {s for s in p.stories if f"full-{s}" not in p.templates}
                if missing:
                    errors.append(f"{rel}: stories without a full-story template {sorted(missing)}")
                for link in set(p.links):
                    t = target(base, rel, link)
                    if t is None:
                        continue
                    links += 1
                    if t == "OUTSIDE BASE" or not os.path.exists(t):
                        errors.append(f"{rel}: broken link {link}")
            elif f.endswith(".xml"):
                try:
                    ElementTree.parse(full)
                except ElementTree.ParseError as exc:
                    errors.append(f"{rel}: bad XML ({exc})")
            elif f.endswith(".json"):
                try:
                    json.load(open(full))
                except ValueError as exc:
                    errors.append(f"{rel}: bad JSON ({exc})")

    for e in errors[:60]:
        print("  ✗", e)
    if len(errors) > 60:
        print(f"  … and {len(errors) - 60} more")
    print(f"{pages} pages, {links} internal links checked: " + ("OK" if not errors else f"{len(errors)} problem(s)"))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
