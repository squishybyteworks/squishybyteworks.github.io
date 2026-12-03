#!/usr/bin/env python3
"""Writes redirect pages so old squishybyteworks.github.io addresses go to squishybyteworks.com.

The app sites that used to be served from GitHub Pages are private repos now. Run: python3 build.py
"""
import pathlib

SITE = "https://squishybyteworks.com/"
ROOT = pathlib.Path(__file__).resolve().parent

# old path on squishybyteworks.github.io -> page on squishybyteworks.com
REDIRECTS = {
    "index.html": "",
    "404.html": "",
    "whats-for-dinner-site/index.html": "dinner.html",
    "whats-for-dinner-site/help.html": "dinner-support.html",
    "whats-for-dinner-site/support.html": "dinner-support.html",
    "whats-for-dinner-site/privacy.html": "dinner-privacy.html",
    "aquarium-manager-site/index.html": "aquarium.html",
    "aquarium-manager-site/support.html": "aquarium-support.html",
    "aquarium-manager-site/privacy.html": "aquarium-privacy.html",
    "shapescan-site/index.html": "shapescan.html",
    "shapescan-site/support.html": "shapescan-support.html",
    "shapescan-site/privacy.html": "shapescan-privacy.html",
    "tool-deal-finder-site/index.html": "tooldeals-support.html",
    "tool-deal-finder-site/support.html": "tooldeals-support.html",
    "tool-deal-finder-site/privacy.html": "tooldeals-privacy.html",
}

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>This page has moved</title>
<link rel="canonical" href="{url}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={url}">
<script>location.replace("{url}" + location.hash)</script>
</head>
<body style="font:17px/1.6 -apple-system,system-ui,sans-serif;max-width:640px;margin:40px auto;padding:0 16px">
<p>This page has moved to <a href="{url}">{url}</a>.</p>
</body></html>
"""

for path, target in REDIRECTS.items():
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PAGE.format(url=SITE + target))
print(f"wrote {len(REDIRECTS)} pages")
