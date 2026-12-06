#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""SEO gate for tunnelward.com, run on the built site (docs/).

Checks what Google Search Console, Bing Webmaster Tools, Ahrefs and WAVE
report on a static site: unique titles (30 to 60 characters) and
descriptions (110 to 160), one h1, no skipped heading level, canonical and
Open Graph tags that match the page, a complete Twitter card, valid JSON-LD, no adjacent links to the same URL,
images with alt, width and height, internal links that resolve without a
redirect, no orphan page, and a sitemap that lists exactly the indexable
pages.
"""
import glob
import html
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOCS = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "docs")
BASE = "https://tunnelward.com/"
META_RE = r'<meta (?:name|property)="{}" content="([^"]*)"'


def meta(page, key):
    m = re.search(META_RE.format(re.escape(key)), page)
    return html.unescape(m.group(1)) if m else None


def url_of(path):
    rel = os.path.relpath(path, DOCS).replace(os.sep, "/")
    return BASE + rel[: -len("index.html")] if rel.endswith("index.html") else BASE + rel


def load_pages():
    pages = {}
    for path in glob.glob(os.path.join(DOCS, "**", "index.html"), recursive=True):
        with open(path, encoding="utf-8") as f:
            pages[url_of(path)] = f.read()
    return pages


def check_lengths(url, page, errs):
    title = html.unescape(re.search(r"<title>(.*?)</title>", page, re.S).group(1))
    desc = meta(page, "description") or ""
    if not 30 <= len(title) <= 60:
        errs.append(f"{url}: title is {len(title)} characters (30 to 60)")
    if not 110 <= len(desc) <= 160:
        errs.append(f"{url}: description is {len(desc)} characters (110 to 160)")
    return title, desc


def check_headings(url, page, errs):
    body = page.split("<footer", 1)[0]
    levels = [int(h) for h in re.findall(r"<h([1-6])[\s>]", body)]
    if levels.count(1) != 1:
        errs.append(f"{url}: {levels.count(1)} h1 elements")
    for prev, cur in zip(levels, levels[1:]):
        if cur > prev + 1:
            errs.append(f"{url}: heading skips from h{prev} to h{cur}")
            break


def check_social(url, page, errs):
    canonical = re.search(r'<link rel="canonical" href="([^"]+)"', page)
    if not canonical or canonical.group(1) != url:
        errs.append(f"{url}: canonical is {canonical.group(1) if canonical else None}")
    if meta(page, "og:url") not in (url, None) or meta(page, "og:url") is None:
        errs.append(f"{url}: og:url is {meta(page, 'og:url')}")
    for key in ("og:title", "og:description", "og:image", "og:type", "twitter:card",
                "twitter:title", "twitter:description", "twitter:image"):
        if not meta(page, key):
            errs.append(f"{url}: missing {key}")


def check_jsonld(url, page, errs):
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        try:
            json.loads(block)
        except ValueError as e:
            errs.append(f"{url}: invalid JSON-LD ({e})")


def check_images(url, page, errs):
    for img in re.findall(r"<img\b[^>]*>", page):
        for attr in ("alt=", "width=", "height="):
            if attr not in img:
                errs.append(f"{url}: image without {attr[:-1]}: {img[:80]}")


def check_redundant_links(url, page, errs):
    """WAVE alert: adjacent links, with no text between them, to the same URL."""
    links = list(re.finditer(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>.*?</a>', page, re.S))
    for prev, cur in zip(links, links[1:]):
        between = re.sub(r"<[^>]+>|[\s.,;:]", "", page[prev.end():cur.start()])
        if prev.group(1) == cur.group(1) and not between:
            errs.append(f"{url}: adjacent links both go to {cur.group(1)}")
            break


def internal_links(page):
    body = re.sub(r'<link\b[^>]*>', "", page)
    for href in re.findall(r'href="([^"#?]+)', body):
        if href.startswith("/") and not href.startswith("//"):
            yield BASE + href[1:]
        elif href.startswith(BASE):
            yield href


def check_links(url, page, pages, errs):
    targets = set()
    for link in internal_links(page):
        if link.endswith("index.html"):
            errs.append(f"{url}: links to {link}")
        elif link.endswith("/") and link not in pages:
            errs.append(f"{url}: broken internal link {link}")
        elif not link.endswith("/") and not os.path.exists(os.path.join(DOCS, link[len(BASE):])):
            errs.append(f"{url}: link {link} is not a file and has no trailing slash")
        targets.add(link)
    return targets


def check_sitemap(pages, indexable, linked, errs):
    with open(os.path.join(DOCS, "sitemap.xml"), encoding="utf-8") as f:
        listed = set(re.findall(r"<loc>([^<]+)</loc>", f.read()))
    for url in sorted(indexable - listed):
        errs.append(f"sitemap: missing {url}")
    for url in sorted(listed - indexable):
        errs.append(f"sitemap: lists {url}, which is not an indexable page")
    for url in sorted(indexable - linked - {BASE}):
        errs.append(f"{url}: orphan page (no internal link to it)")


def check_unique(seen, errs):
    for kind, values in seen.items():
        for value, urls in values.items():
            if len(urls) > 1:
                errs.append(f"duplicate {kind} {value!r} on {', '.join(sorted(urls))}")


def main():
    pages, errs, linked = load_pages(), [], set()
    seen = {"title": {}, "description": {}}
    indexable = {u for u, p in pages.items() if "noindex" not in p}
    for url, page in sorted(pages.items()):
        title, desc = check_lengths(url, page, errs)
        if url in indexable:
            seen["title"].setdefault(title, set()).add(url)
            seen["description"].setdefault(desc, set()).add(url)
        check_headings(url, page, errs)
        check_social(url, page, errs)
        check_jsonld(url, page, errs)
        check_images(url, page, errs)
        check_redundant_links(url, page, errs)
        linked |= check_links(url, page, pages, errs)
    check_unique(seen, errs)
    check_sitemap(pages, indexable, linked, errs)
    for e in errs:
        print("  " + e, file=sys.stderr)
    print(f"seo check: {len(pages)} pages, {len(errs)} problem(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
