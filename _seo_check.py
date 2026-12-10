# -*- coding: utf-8 -*-
"""Verification sweep for the SR-ONE site. Exits non-zero on any failure.

Checks each page has exactly one h1, a title, a meta description, a canonical, valid
JSON-LD, that every internal link resolves to a file on disk, and that every sitemap URL
has a page behind it. Run from the repo root:  python _seo_check.py
"""
import glob
import io
import json
import os
import re
import sys

PAGES = ["index.html"] + sorted(
    p.replace(os.sep, "/") for p in glob.glob(os.path.join("*", "index.html"))
) + ["404.html"]

fails = []

for f in PAGES:
    s = io.open(f, encoding="utf-8").read()
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(r'<meta name="description" content="(.*?)">', s, re.S)
    c = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)

    if not t:
        fails.append(f + ": no title")
    if not d:
        fails.append(f + ": no meta description")
    if f != "404.html" and not c:
        fails.append(f + ": no canonical")
    if len(h1) != 1:
        fails.append("%s: %d h1 tags, expected exactly 1" % (f, len(h1)))

    types = []
    for b in ld:
        try:
            o = json.loads(b)
        except Exception as e:
            fails.append("%s: invalid JSON-LD (%s)" % (f, e))
            continue
        types += [x.get("@type") for x in o.get("@graph", [])] or [o.get("@type")]

    tl = len(t.group(1).replace("&amp;", "&")) if t else 0
    dl = len(d.group(1)) if d else 0
    if tl > 62:
        fails.append("%s: title is %d characters; Google truncates near 60" % (f, tl))
    if dl > 160:
        fails.append("%s: description is %d characters; Google truncates near 155"
                     % (f, dl))
    print("%-34s  title %2d  desc %3d  h1 %d  schema %s"
          % (f, tl, dl, len(h1), ",".join(x for x in types if x) or "-"))

print()

for f in PAGES:
    base = os.path.dirname(f)
    s = io.open(f, encoding="utf-8").read()
    for h in sorted(set(re.findall(r'href="([^"]+)"', s))):
        if h.startswith(("http", "mailto:", "tel:", "data:", "#")):
            continue
        rel = h.split("#")[0].split("?")[0]
        if not rel:
            continue
        tgt = os.path.normpath(os.path.join("" if rel.startswith("/") else base,
                                            rel.lstrip("/")))
        if rel.endswith("/"):
            tgt = os.path.join(tgt, "index.html")
        if not os.path.exists(tgt):
            fails.append("%s: dead link %r (looked for %s)" % (f, h, tgt))

sm = io.open("sitemap.xml", encoding="utf-8").read()
locs = re.findall(r"<loc>https://sroneconsultancy\.com/([^<]*)</loc>", sm)
for loc in locs:
    tgt = os.path.join(loc, "index.html") if loc else "index.html"
    if not os.path.exists(tgt):
        fails.append("sitemap: %r has no page behind it" % loc)
if len(locs) != len(PAGES) - 1:   # 404.html is deliberately not in the sitemap
    fails.append("sitemap lists %d urls but there are %d indexable pages"
                 % (len(locs), len(PAGES) - 1))

print("=" * 72)
if fails:
    for x in fails:
        print("FAIL  " + x)
    print("=" * 72)
    print("TOTAL: %d failure(s)" % len(fails))
else:
    print("PASS  %d pages. One h1 each, titles and descriptions inside Google's display"
          % len(PAGES))
    print("      limits, canonicals present, JSON-LD valid, every internal link")
    print("      resolves, sitemap matches the pages on disk.")
sys.exit(1 if fails else 0)
