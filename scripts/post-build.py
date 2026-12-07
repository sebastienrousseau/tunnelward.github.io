# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Post-build for tunnelward.com: every fix the generator does not make.

The site in docs/ is served by Cloudflare Workers static assets
(wrangler.jsonc); worker/notFound.js answers 404s.

Runs from `make build`, after `ssg build` wrote public/. Idempotent: running
it twice gives the same docs/ tree (WEBSITE-STANDARD section 3).
"""

import glob
import html
import json
import os
import re
import shutil
import uuid

OUTPUT_DIR = "public"
DOCS_DIR = "docs"
DOMAIN = "tunnelward.com"
BASE_URL = f"https://{DOMAIN}"
LASTMOD = "2026-12-06"
DEV_HOSTS = ("http://127.0.0.1:8000", "http://localhost:8000")
# Outputs the site must not publish: there is no news section; the
# generator's caches, its header files for other platforms (.ssg) and its
# empty CNAME are not content. Workers static assets apply the _headers
# file the generator writes.
UNPUBLISHED = (".ssg", "CNAME", "news-sitemap.xml", ".meta", ".ssg-cache", ".ssg-plugin-cache.json")
# Site-wide files the generator also writes into every page directory.
PER_PAGE_STRAYS = ("manifest.json", "robots.txt", "rss.xml", "sitemap.xml", "news-sitemap.xml")
THEME = "#0b0e14"
BLOCK_TAGS = ("<div", "<section", "<details", "<table")
HTML_TAG_RE = re.compile(
    r"&lt;/?(section|div|details|summary|table|thead|tbody|tr|th|td|form|"
    r"label|input|textarea|button|svg|circle|line|path|polyline|kbd|"
    r"span class|h2|h3|h4|p class|a class|img class).*?&gt;",
    re.DOTALL,
)
ENTITIES = (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&#39;", "'"), ("&#x27;", "'"))

LLMS_TXT = f"""# Tunnelward
> Serve AI agents from behind a firewall: services dial out to a gateway, prove what they are, and need no inbound port.

Tunnelward is a self-hosted Rust gateway and connector, pre-0.1.0 and not yet for production. Source: https://github.com/sebastienrousseau/tunnelward

## Install
- Cargo: `cargo install --locked tunnelward`
- Release binaries: https://github.com/sebastienrousseau/tunnelward/releases
- Container image: `ghcr.io/sebastienrousseau/tunnelward`

## Core resources
- Homepage: {BASE_URL}/
- How it works: {BASE_URL}/architecture/
- Getting started: {BASE_URL}/getting-started/
- Documentation: {BASE_URL}/documentation/
- Features: {BASE_URL}/features/
- Crates: {BASE_URL}/library/
- Examples: {BASE_URL}/examples/
- Security: {BASE_URL}/security/
- Compliance: {BASE_URL}/compliance/
- FAQ: {BASE_URL}/faqs/
"""


def copy_tree(src, dst):
    """Mirror src into dst, replacing what is there."""
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def page_url(rel_path):
    """Canonical directory-form URL for an HTML file, relative to the root."""
    rel = rel_path.replace(os.sep, "/")
    if rel == "index.html":
        return f"{BASE_URL}/"
    if rel.endswith("/index.html"):
        return f"{BASE_URL}/{rel[: -len('index.html')]}"
    return f"{BASE_URL}/{rel}"


def is_noindex(path):
    with open(path, encoding="utf-8") as f:
        return re.search(r'<meta name="robots" content="noindex', f.read()) is not None


def indexable_urls(root):
    """Directory-form URLs of every page that does not opt out of indexing."""
    urls = set()
    for html_file in glob.glob(f"{root}/**/*.html", recursive=True):
        rel = os.path.relpath(html_file, root)
        if rel == "404.html" or is_noindex(html_file):
            continue
        urls.add(page_url(rel))
    return sorted(urls)


def sitemap_xml(urls):
    entries = "".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{LASTMOD}</lastmod>\n  </url>\n"
        for u in urls
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}</urlset>\n"
    )


def write_text(root, name, text):
    with open(os.path.join(root, name), "w", encoding="utf-8") as f:
        f.write(text)


def fix_manifest(root):
    """The manifest plugin emits null colours, which browsers reject."""
    path = os.path.join(root, "manifest.json")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        manifest = json.load(f)
    for key in ("theme_color", "background_color"):
        if not isinstance(manifest.get(key), str):
            manifest[key] = THEME
    with open(path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)


def fix_sbom(root):
    """The generator stamps the SBOM with the build time and a random
    serial, so every rebuild differs. Pin the time to LASTMOD and derive
    the serial from the content, so the same site gives the same file."""
    path = os.path.join(root, "sbom.cdx.json")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        sbom = json.load(f)
    sbom.setdefault("metadata", {})["timestamp"] = f"{LASTMOD}T00:00:00Z"
    sbom.pop("serialNumber", None)
    digest = json.dumps(sbom, sort_keys=True)
    sbom["serialNumber"] = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, BASE_URL + digest)}"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(sbom, f, indent=2)


def fix_headers(root):
    """Cloudflare's bot check (Bot Fight Mode, owner decision 2026-12-06)
    injects an inline script that changes on every request, so no hash can
    allow it. Allow inline scripts in the site-wide policy and drop ssg's
    per-page policies: a hash in a policy makes browsers ignore
    'unsafe-inline', and every policy sent must allow the script."""
    path = os.path.join(root, "_headers")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        blocks = f.read().split("\n\n")
    kept = [b for b in blocks if not re.match(r"/\S*\n  Content-Security-Policy: [^\n]*'sha256-", b)]
    text = "\n\n".join(kept).replace("script-src 'self';", "script-src 'self' 'unsafe-inline';")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.rstrip("\n") + "\n")


def replace_dev_hosts(text):
    for host in DEV_HOSTS:
        text = text.replace(host, BASE_URL)
    return text


def unwrap_html_block(match):
    """Markdown-escaped raw HTML inside a code block becomes HTML again."""
    inner = match.group(1)
    return inner if any(t in inner for t in BLOCK_TAGS) else match.group(0)


def unescape_tag(match):
    tag = match.group(0)
    for ent, val in ENTITIES:
        tag = tag.replace(ent, val)
    return tag


def restore_raw_html(content):
    for pattern in (
        r'<pre><code><span class="text plain">(.*?)</span></code></pre>',
        r'<pre><code class="language-html">(.*?)</code></pre>',
        r"<pre><code>(.*?)</code></pre>",
    ):
        content = re.sub(pattern, unwrap_html_block, content, flags=re.DOTALL)
    return HTML_TAG_RE.sub(unescape_tag, content)


def slugify(text):
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"


def add_heading_ids(body):
    """Deep-link ids on h2 to h4 that have none, unique within the page."""
    seen = {}

    def add_id(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if re.search(r"\sid=", attrs):
            return m.group(0)
        base = slugify(inner)
        seen[base] = seen.get(base, 0) + 1
        sid = base if seen[base] == 1 else f"{base}-{seen[base]}"
        return f'<{tag}{attrs} id="{sid}">{inner}</{tag}>'

    return re.sub(r"<(h[234])((?:\s+[^>]*)?)>(.*?)</\1>", add_id, body, flags=re.DOTALL)


def fill_toc(body):
    if "<!--TOC-->" not in body:
        return body
    h2s = re.findall(r'<h2[^>]*\sid="([^"]+)"[^>]*>(.*?)</h2>', body, flags=re.DOTALL)
    items = "".join(
        f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", t).strip()}</a></li>' for i, t in h2s
    )
    return body.replace("<!--TOC-->", f'<ol class="toc-list">{items}</ol>', 1)


def fix_headings(content):
    """Ids and the table of contents, above the footer only."""
    body, sep, foot = content.partition("<footer")
    if not sep:
        return content
    return fill_toc(add_heading_ids(body)) + sep + foot


def fix_accessibility(content):
    # Every <pre> can scroll, so each takes focus (axe: scrollable-region-focusable).
    content = re.sub(r"<pre(?![^>]*\btabindex=)", '<pre tabindex="0"', content)
    # ssg labels every table region alike (axe: landmark-unique); number them.
    count = {"n": 0}

    def number(_m):
        count["n"] += 1
        return f'aria-label="Table {count["n"]}, scrollable horizontally"'

    return re.sub(r'aria-label="Table, scrollable horizontally"', number, content)


def allow_bot_check(content):
    """ssg strips 'unsafe-inline' from the meta policy; put it back for
    Cloudflare's bot check (see fix_headers)."""
    return re.sub(
        r'(http-equiv="Content-Security-Policy"\s+content="[^"]*?script-src \'self\')(;)',
        r"\1 'unsafe-inline'\2",
        content,
        count=1,
    )


def fix_html(path):
    with open(path, encoding="utf-8") as f:
        content = f.read()
    content = replace_dev_hosts(content)
    content = restore_raw_html(content)
    content = fix_headings(content)
    content = fix_accessibility(content)
    content = allow_bot_check(content)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def fix_feeds(root):
    for pattern in ("**/*.xml", "**/*.json", "**/*.txt"):
        for path in glob.glob(f"{root}/{pattern}", recursive=True):
            with open(path, encoding="utf-8") as f:
                text = f.read()
            fixed = replace_dev_hosts(text)
            if fixed != text:
                write_text(os.path.dirname(path), os.path.basename(path), fixed)


def remove_path(path):
    if os.path.isdir(path):
        shutil.rmtree(path)
    elif os.path.exists(path):
        os.remove(path)


def remove_unpublished(root):
    for name in UNPUBLISHED:
        remove_path(os.path.join(root, name))
    for page_dir in glob.glob(f"{root}/*/"):
        for name in PER_PAGE_STRAYS:
            remove_path(os.path.join(page_dir, name))


def publish_security_txt(root):
    """ssg writes an empty security.txt. Publish the committed one at both
    RFC 9116 paths; it matches what the zone's Security Center serves."""
    with open(os.path.join(".well-known", "security.txt"), encoding="utf-8") as f:
        text = f.read()
    os.makedirs(os.path.join(root, ".well-known"), exist_ok=True)
    write_text(root, "security.txt", text)
    write_text(os.path.join(root, ".well-known"), "security.txt", text)


def post_build():
    for path in glob.glob(f"{OUTPUT_DIR}/**/*.html", recursive=True):
        fix_html(path)
    fix_feeds(OUTPUT_DIR)
    fix_manifest(OUTPUT_DIR)
    fix_sbom(OUTPUT_DIR)
    fix_headers(OUTPUT_DIR)
    remove_unpublished(OUTPUT_DIR)
    urls = indexable_urls(OUTPUT_DIR)
    write_text(OUTPUT_DIR, "sitemap.xml", sitemap_xml(urls))
    write_text(OUTPUT_DIR, "llms.txt", LLMS_TXT)
    publish_security_txt(OUTPUT_DIR)
    copy_tree(OUTPUT_DIR, DOCS_DIR)
    print(f"Post-build complete ({len(urls)} indexable URLs).")


if __name__ == "__main__":
    post_build()
