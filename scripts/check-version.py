#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""One version for Tunnelward and its website.

The site is versioned with Tunnelward itself: VERSION, the Makefile's
header, the about page's latest release and the changelog's newest entry
must all name the same version. A release that moves one and not the
others fails here.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def first(pattern, rel):
    found = re.search(pattern, read(rel), re.M)
    return found.group(1) if found else None


def main():
    version = read("VERSION").strip()
    found = {
        "Makefile header": first(r"^# Semantic Version: v(\S+)$", "Makefile"),
        "about page, latest release": first(r"\*\*Latest release\*\* \| \[([^\]]+)\]", "_posts/about.md"),
        "about page, crates.io link": first(r"\*\*Latest release\*\* \|[^|]*crates/tunnelward/([^)\s]+)\)", "_posts/about.md"),
        "changelog, newest entry": first(r"^## (\d+\.\d+\.\d+)$", "_posts/changelog.md"),
        "changelog title": first(r'^title: "Changelog: Tunnelward releases up to (\S+) ', "_posts/changelog.md"),
    }
    wrong = [f"{where} is {got or 'missing'}, not {version}" for where, got in found.items() if got != version]
    for line in wrong:
        print(f"version check: {line}", file=sys.stderr)
    if not wrong:
        print(f"version check: OK ({version} everywhere)")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
