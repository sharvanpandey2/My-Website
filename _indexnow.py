# -*- coding: utf-8 -*-
"""Tell Bing (and other IndexNow engines) that pages on sroneconsultancy.com changed.

Run AFTER the change is pushed and live, from the repo root:

    python _indexnow.py                 # submits every URL in sitemap.xml
    python _indexnow.py /some-page/     # submits only the paths given

The key file 5ccee4419e9a965f4c0f18dd6c809805.txt at the site root proves we own the
domain. Do not delete it. Google does not use IndexNow; Search Console covers Google.
The leading underscore keeps this script off the public site (Jekyll skips it).
"""
import io
import json
import os
import re
import sys
import urllib.request

SITE = "https://sroneconsultancy.com"
HOST = "sroneconsultancy.com"
KEY = "5ccee4419e9a965f4c0f18dd6c809805"
HERE = os.path.dirname(os.path.abspath(__file__))


def urls():
    if len(sys.argv) > 1:
        return [SITE + "/" + p.lstrip("/") for p in sys.argv[1:]]
    sm = io.open(os.path.join(HERE, "sitemap.xml"), encoding="utf-8").read()
    return re.findall(r"<loc>(.*?)</loc>", sm)


def main():
    body = json.dumps({"host": HOST, "key": KEY,
                       "keyLocation": "%s/%s.txt" % (SITE, KEY),
                       "urlList": urls()}).encode("utf-8")
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("HTTP", r.status, "- accepted (200 = done, 202 = key check pending)")
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode("utf-8", "replace")[:300])
        sys.exit(1)
    for u in json.loads(body)["urlList"]:
        print("  ", u)


if __name__ == "__main__":
    main()
