"""Checks the built site: every local link and image exists, images have alt text, ids are unique.

    python tools/check.py
"""
from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PAGES = [ROOT / "index.html", ROOT / "404.html", *sorted((ROOT / "projects").glob("*/index.html"))]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs: list[str] = []
        self.ids: list[str] = []
        self.no_alt: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append(a[key])
        if tag == "img" and not a.get("alt"):
            self.no_alt.append(a.get("src", "?"))


def target(page: Path, ref: str) -> Path | None:
    u = urlparse(ref)
    if u.scheme or ref.startswith(("mailto:", "#", "//")):
        return None
    path = u.path
    base = ROOT if path.startswith("/") else page.parent
    t = (base / path.lstrip("/")).resolve()
    return t / "index.html" if path.endswith("/") or t.is_dir() else t


def main() -> int:
    problems = []
    for page in PAGES:
        p = Page()
        p.feed(page.read_text(encoding="utf-8"))
        rel = page.relative_to(ROOT)
        for ref in p.refs:
            t = target(page, ref)
            if t is not None and not t.exists():
                problems.append(f"{rel}: broken link {ref}")
            frag = urlparse(ref).fragment
            if frag and ref.startswith("#") and frag not in p.ids and frag != "main":
                problems.append(f"{rel}: no element with id #{frag}")
        dupes = {i for i in p.ids if p.ids.count(i) > 1}
        problems += [f"{rel}: duplicate id {i}" for i in sorted(dupes)]
        problems += [f"{rel}: image without alt text {s}" for s in p.no_alt]
    # Links such as /#work must point at a section that exists on the home page.
    home = Page()
    home.feed((ROOT / "index.html").read_text(encoding="utf-8"))
    for page in PAGES:
        p = Page()
        p.feed(page.read_text(encoding="utf-8"))
        for ref in p.refs:
            if ref.startswith("/#") and ref[2:] not in home.ids:
                problems.append(f"{page.relative_to(ROOT)}: no section {ref} on the home page")
    # The downloadable resume must still agree with the site.
    sys.path.insert(0, str(ROOT / "tools"))
    import resume
    problems += [f"resume: {p}" for p in resume.problems()]
    for line in problems:
        print(line)
    print(f"Checked {len(PAGES)} pages: {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
