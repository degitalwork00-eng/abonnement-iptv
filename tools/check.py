#!/usr/bin/env python3
"""Local SEO / structure checks on the generated site."""
import csv
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return f" {s.strip()} "


class Vis(HTMLParser):
    SKIP = {"script", "style", "svg", "head"}

    def __init__(self):
        super().__init__()
        self.stack, self.text, self.heads, self.links, self.imgs = [], [], [], [], []
        self.chrome = 0
        self.cur_h = None

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ("header", "footer") and ("hdr" in a.get("class", "") or "ftr" in a.get("class", "")):
            self.chrome += 1
            self.stack.append(("chrome", tag))
            return
        if tag in ("div",) and ("wa-pop" in a.get("class", "") or "sticky" in a.get("class", "")):
            self.chrome += 1
            self.stack.append(("chrome", tag))
            return
        if tag in self.SKIP:
            self.stack.append(("skip", tag))
            return
        self.stack.append(("n", tag))
        if re.fullmatch(r"h[1-6]", tag):
            self.cur_h = [int(tag[1]), ""]
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "img":
            self.imgs.append(a)

    def handle_endtag(self, tag):
        while self.stack:
            kind, t = self.stack.pop()
            if kind == "chrome":
                self.chrome -= 1
            if t == tag:
                break
        if re.fullmatch(r"h[1-6]", tag) and self.cur_h:
            self.heads.append(tuple(self.cur_h))
            self.cur_h = None

    def handle_startendtag(self, tag, a):
        self.handle_starttag(tag, a)
        if tag not in ("img", "br", "meta", "link", "source", "use", "path", "circle", "rect"):
            return
        # void: pop what we pushed
        if self.stack:
            kind, t = self.stack.pop()
            if kind == "chrome":
                self.chrome -= 1

    def handle_data(self, d):
        if any(k == "skip" for k, _ in self.stack) or self.chrome > 0:
            return
        self.text.append(d)
        if self.cur_h is not None:
            self.cur_h[1] += d


VOID = {"img", "br", "meta", "link", "source", "input", "hr"}


def parse(html):
    p = Vis()
    # make void elements self-closing for the parser bookkeeping
    p.feed(re.sub(r"<(img|br|meta|link|source|input|hr)\b([^>]*?)/?>", r"<\1\2/>", html))
    return p


def page_file(url):
    if url == "/":
        return ROOT / "index.html"
    return ROOT / url.strip("/") / "index.html"


def main():
    rows = list(csv.DictReader(open(ROOT / "keywords.csv", encoding="utf-8")))
    by_url = {}
    for r in rows:
        by_url.setdefault(r["url"], []).append(r)
    errors = 0
    all_urls = set()
    for f in ROOT.rglob("index.html"):
        if any(p in f.parts for p in ("tools", "content", "node_modules", ".git")):
            continue
        rel = "/" + str(f.parent.relative_to(ROOT)).replace("\\", "/") + "/"
        all_urls.add("/" if rel == "/./" else rel)
    print(f"{'URL':38} {'focus':32} vis title meta  secondary")
    for url in sorted(all_urls):
        html = page_file(url).read_text(encoding="utf-8")
        p = parse(html)
        vis = norm(" ".join(p.text))
        title = re.search(r"<title>(.*?)</title>", html).group(1)
        desc = re.search(r'<meta name="description" content="(.*?)"', html).group(1)
        h1s = [h for h in p.heads if h[0] == 1]
        if len(h1s) != 1:
            print(f"  !! {url}: {len(h1s)} H1"); errors += 1
        prev = 1
        for lvl, txt in p.heads:
            if lvl > prev + 1:
                print(f"  !! {url}: heading skip h{prev}->h{lvl} '{txt.strip()[:40]}'"); errors += 1
            prev = lvl
        for href in p.links:
            if href.startswith("/") and not href.startswith("//"):
                path = href.split("#")[0]
                if path in ("",):
                    continue
                target = ROOT / path.lstrip("/")
                if not (target.exists() or (target / "index.html").exists()):
                    print(f"  !! {url}: broken link {href}"); errors += 1
        for im in p.imgs:
            if not (ROOT / im["src"].lstrip("/")).exists():
                print(f"  !! {url}: missing img {im['src']}"); errors += 1
        body_only = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", html, flags=re.S)
        for k in ("{{", "}}", "{channels}", "{vod}", "{uptime}", "{quality}"):
            if k in body_only:
                print(f"  !! {url}: unrendered '{k}'"); errors += 1
        kw = by_url.get(url, [])
        prim = [r for r in kw if r["role"] == "primary"]
        if prim:
            fk = norm(prim[0]["keyword"])
            c, ct, cd = vis.count(fk), norm(title).count(fk), norm(desc).count(fk)
            sec = ", ".join(f"{r['keyword']}={vis.count(norm(r['keyword']))}" for r in kw if r["role"] != "primary")
            flag = "  !! >5" if c > 5 else ("  !! 0" if c == 0 else "")
            if c > 5:
                errors += 1
            h1 = norm(h1s[0][1]) if h1s else ""
            note = "" if fk in h1 else "  (focus not in H1)"
            print(f"{url:38} {prim[0]['keyword']:32} {c:3} {ct:5} {cd:4}  {sec}{flag}{note}")
        else:
            print(f"{url:38} {'-':32}")
    print("errors:", errors)
    return errors


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
