<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Tunnelward Website Runbook

Site: tunnelward.com. Repository: sebastienrousseau/tunnelward.github.io.
Output: `docs/`. Security contact:
https://github.com/sebastienrousseau/tunnelward/security/advisories/new.
Policy: https://github.com/sebastienrousseau/tunnelward/blob/main/SECURITY.md.
Retired paths: none.

## 1. Hosting and deploy

- [x] Workers named by product and type
  (2026-12-29: `tunnelward` is now `tunnelward-site` and `tunnelward-preview` is now
  `tunnelward-site-preview`; earlier entries use the old names.)
- [x] Cloudflare Workers static assets serve `docs/` (owner decision,
  2026-12-06, as the standard requires): `wrangler.jsonc`, with
  `worker/notFound.js` for 404s, deployed by `deploy-cloudflare.yml`
  (preview to workers.dev from `feat/**`, production on the
  `tunnelward.com/*` route from `main`).
- [x] Repository secrets `CLOUDFLARE_API_TOKEN` and
  `CLOUDFLARE_ACCOUNT_ID` set (2026-12-06).
- [x] Production Worker `tunnelward` serving tunnelward.com from v0.0.2
  (#2, 2026-12-06); GitHub Pages, which served v0.0.1, turned off.

## 2. Cloudflare zone

- [x] Apex A (185.199.108-111.153) and AAAA (2606:50c0:8000-8003::153)
  records and `www` CNAME to sebastienrousseau.github.io added
  2026-12-06, as on draftlib.com: the Worker route answers in front of
  them once they are proxied.
- [x] Apex and `www` proxied (2026-12-06).
- [x] Mail lockdown (null MX, DMARC, empty DKIM wildcard) and CAA
  (letsencrypt.org, pki.goog, ssl.com) present (2026-12-06).
- [x] DNSSEC: enabled 2026-12-06 14:32 UTC; Cloudflare Registrar never
  sent the DS record (an off/on re-trigger at 22:41 did not help).
  Cloudflare support case #02473337 synced the registry on 2026-12-07:
  DS `2371 13 2 B385CAE3...` at Verisign, `AD: true` from 1.1.1.1 and
  8.8.8.8 (2026-12-07 18:16 UTC).
- [x] Full (strict), TLS 1.2 minimum with 1.3 on, Always Use HTTPS, HSTS
  (zone and `_headers`), security headers rule (2026-12-06).
- [x] Single redirects, each one 301 hop keeping the query string: `www`
  to the apex, `/index.html` to the directory URL, a missing trailing
  slash added on extensionless paths (2026-12-06, tested live).
- [x] security.txt set in Security Center (2026-12-06), Expires 2027-12-06.
- [x] Bot Fight Mode and AI Labyrinth on (owner decision, 2026-12-06,
  overriding the standard's "off"). Bot Fight Mode injects an inline
  script that differs per request, so (owner decision, 2026-12-06) every
  page's policy allows `'unsafe-inline'` scripts and has no hashes
  (`scripts/post-build.py`: `fix_headers`, `allow_bot_check`). It sets
  the `cf_clearance` cookie; the privacy page says so.

## 3. Build

- [x] ssg 0.0.77 from mise, the latest release (`scripts/check-ssg-pin.py`,
  2026-12-06: pass).
- [x] `make build` and `make audit` pass (2026-12-06).

## 4. Pages and SEO

- [x] One h1, canonical, CSP and skip link on every page (2026-12-06).
- [x] The 404 page carries `noindex, follow` and is out of the sitemap,
  which lists every indexable page (21) in directory form. No offline or
  thank-you page: the site has no service worker and no form.
- [x] axe-core: 22 pages, 0 violations (2026-12-06).
- [x] `scripts/check-seo.py` (in `make build` and CI): unique titles of 30
  to 60 characters and descriptions of 110 to 160, one h1, no skipped
  heading level, canonical, Open Graph and Twitter cards, valid JSON-LD,
  image alt and size, no WAVE redundant links, internal links without
  redirects, no orphan page, sitemap exact: 22 pages, 0 problems
  (2026-12-06).
- [x] Lighthouse (desktop) on all 21 indexable pages, with the
  cloudcdn.pro Tunnelward assets served locally: accessibility, best
  practices and SEO 100 on every page, performance 99 to 100 (2026-12-06).
  Live, v0.0.2 (2026-12-06): best practices 92 on every page, from CSP
  errors on Bot Fight Mode's script; fixed in v0.0.3.
- [x] Live, v0.0.3 (2026-12-06): 19 of 21 pages 100 in all four
  categories. `/` and `/library/` best practices 81: Lighthouse caught
  Bot Fight Mode's script (`/cdn-cgi/challenge-platform/scripts/jsd/main.js`)
  calling two deprecated APIs (Fenced Frames, `StorageType.persistent`).
  Intermittent, and outside the site's control while Bot Fight Mode is on.
  Accepted as a known exception (owner decision, 2026-12-06: keep Bot
  Fight Mode).
  One `/library/` run scored performance 0 (a failed load); its re-run
  scored 100.
- [x] 110 external links, live build: all 200 with no redirect (2026-12-06;
  crates.io checked with an HTML Accept header and its API, GitHub
  sequentially to stay under its rate limit).

## 5. Search consoles

- [x] Google Search Console: domain property verified by DNS TXT, sitemap
  read with status Success and 21 pages discovered; the live URL test
  of `/` fetched it with crawling and indexing allowed (2026-12-06).
- [x] Bing Webmaster Tools: added manually, verified by DNS CNAME, sitemap
  submitted and accepted (2026-12-06).
- [x] Ahrefs: project "Tunnelward" (`*.tunnelward.com/*`), verified by DNS
  TXT, no web analytics, weekly audit (Sundays 22:00 UK). First audit
  2026-12-06: health 100%, AI score 100%, 27 URLs, 0 errors.
- No console was connected to another account (no Google import into
  Bing or Ahrefs, no Domain Connect sign-in to Cloudflare).

## 6. Release

- [x] v0.0.1 (#1, GitHub Pages) and v0.0.2 (#2, Workers) merged
  2026-12-06, signed and signed-off; cloudcdn.pro #252 first.
- [x] v0.0.3 (#3): Bot Fight Mode script allowed by the CSP; privacy page
  names the `cf_clearance` cookie. Merged and deployed 2026-12-06.

## 7. Verification (live domain, after deploy)

Live checks against https://tunnelward.com/, redirect-following off:

- [x] Apex serves `200` with HSTS and the security headers (2026-12-06).
- [x] www, HTTP upgrade, `/index.html`, trailing slash: one `301` each,
  query string kept (2026-12-06).
- [x] Retired paths: none.
- [x] 404: unknown paths and `/404/` answer `404` with the site's page.
- [x] DNSSEC: `AD: true` (2026-12-07).
- [x] Mail lockdown: SPF `v=spf1 -all`, one DMARC record `p=reject;
  sp=reject`, MX `0 .` (2026-12-07).
- [x] `/.well-known/security.txt`: Canonical, Contact, Expires
  2027-12-06, Policy, Preferred-Languages (2026-12-07).
- [x] `/security.txt`: ssg wrote it empty, live since v0.0.1 (200, no
  body). Fixed in v0.0.5 (#5): post-build publishes the committed file at
  both paths and `regression-test.py` fails on an empty or expired one.
  Live after the v0.0.5 deploy: both paths `200`, 272 bytes, identical
  (2026-12-07).
- [x] Sitemap: 21 `<loc>`, each `200`, no redirect, no `noindex`
  (2026-12-07).
- [x] Deployed tree: 53 live files byte-identical to `docs/` on `main`
  (ca735d1 tree), HTML compared with Bot Fight Mode's injected script
  removed (2026-12-07).
- [x] Consoles, no open error (2026-12-07): Google (breadcrumbs 7 valid,
  0 invalid; no manual actions; page indexing still processing), Bing
  (sitemap Success, 21 URLs; no recommendations), Ahrefs (audit 100%,
  0 errors).

## Log

- 2026-12-06: site created from the draftlib.com template, rebranded and
  rewritten from the Tunnelward repository at v0.0.25 (2a4710f).
