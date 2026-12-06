#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Content-integrity gate for tunnelward.com.

Scans the built site (docs/ by default) and fails on: leftovers of the
template this site was made from, the em dash (WEBSITE-STANDARD), any image
or icon not served from cloudcdn.pro, an email address, a double-scheme URL
or a meta keywords tag.
"""
import glob
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCAN_DIR = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "docs")

ALL_FILES = [
    (re.compile(r"draftlib|sebastienrousseau/draft\b|pkg\.go\.dev|/grounding/", re.I), "template leftover"),
    (re.compile("—|&mdash;"), "em dash"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+\b(?<!\.png)(?<!\.svg)"), "email address"),
]
HTML_ONLY = [
    (re.compile(r"https?://[^\s\"'<>]*https?://"), "double-scheme URL"),
    (re.compile(r'<meta[^>]+name=["\']keywords["\']', re.I), "meta keywords tag"),
    (re.compile(r'<img[^>]+src="(?!https://cloudcdn\.pro/)', re.I), "image not on cloudcdn.pro"),
    (re.compile(r'<link[^>]+rel="(?:icon|apple-touch-icon)"[^>]+href="(?!https://cloudcdn\.pro/)', re.I),
     "icon not on cloudcdn.pro"),
    (re.compile(r'(?:og|twitter):image"[^>]+content="(?!https://cloudcdn\.pro/)', re.I),
     "social card not on cloudcdn.pro"),
]


def scanned_files():
    files = glob.glob(os.path.join(SCAN_DIR, "**", "*.html"), recursive=True)
    for pattern in ("llms*.txt", "search-index.json", "manifest.json", "sitemap.xml"):
        files += glob.glob(os.path.join(SCAN_DIR, pattern))
    return files


def problems_in(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    rules = ALL_FILES + (HTML_ONLY if path.endswith(".html") else [])
    rel = os.path.relpath(path, ROOT)
    return [f"{rel}: {label}" for rx, label in rules if rx.search(text)]


def main():
    if not os.path.isdir(SCAN_DIR):
        print(f"content check: no such directory {SCAN_DIR}", file=sys.stderr)
        return 1
    files = scanned_files()
    problems = sorted({p for path in files for p in problems_in(path)})
    if problems:
        print("Content-integrity gate FAILED:", file=sys.stderr)
        for p in problems:
            print("  " + p, file=sys.stderr)
        return 1
    print(f"content check: OK ({len(files)} files scanned)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
