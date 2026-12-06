<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Tunnelward Website Runbook

Site: tunnelward.com. Repository: sebastienrousseau/tunnelward.github.io.
Output: `docs/`. Security contact:
https://github.com/sebastienrousseau/tunnelward/security/advisories/new.
Policy: https://github.com/sebastienrousseau/tunnelward/blob/main/SECURITY.md.
Retired paths: none.

## 1. Hosting and deploy

- [x] Cloudflare Workers static assets serve `docs/` (owner decision,
  2026-12-06, as the standard requires): `wrangler.jsonc`, with
  `worker/notFound.js` for 404s, deployed by `deploy-cloudflare.yml`
  (preview to workers.dev from `feat/**`, production on the
  `tunnelward.com/*` route from `main`).
- [ ] Repository secrets `CLOUDFLARE_API_TOKEN` and
  `CLOUDFLARE_ACCOUNT_ID` set.
- [ ] Production Worker serving tunnelward.com; GitHub Pages, which
  served v0.0.1, turned off.

## 2. Cloudflare zone

- [x] Apex A (185.199.108-111.153) and AAAA (2606:50c0:8000-8003::153)
  records and `www` CNAME to sebastienrousseau.github.io added
  2026-12-06, as on draftlib.com: the Worker route answers in front of
  them once they are proxied.
- [ ] Apex and `www` proxied, after the production Worker is deployed.
- [x] Mail lockdown (null MX, DMARC, empty DKIM wildcard) and CAA
  (letsencrypt.org, pki.goog, ssl.com) present (2026-12-06).
- [ ] DNSSEC: enabled 2026-12-06, status pending; Cloudflare Registrar
  publishes the DS record. Pass when `dns.google` returns `AD: true`.
- [ ] Full (strict), TLS 1.3, HSTS, redirects (www, `/index.html`, trailing
  slash), security headers rule.
- [x] security.txt set in Security Center (2026-12-06), Expires 2027-12-06.
- [x] Bot Fight Mode and AI Labyrinth on (owner decision, 2026-12-06,
  overriding the standard's "off").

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
  Re-run against the live domain once cloudcdn.pro serves the assets.
- [x] 88 external links: all 200 with no redirect, except the three
  cloudcdn.pro Tunnelward assets awaiting the cloudcdn.pro release
  (2026-12-06).

## 5. Search consoles

- [ ] Google Search Console, Bing Webmaster Tools, Ahrefs: verify by DNS,
  submit `https://tunnelward.com/sitemap.xml`.

## 6. Release

- [ ] `feat/v0.0.1` pull request into `main` (#1), signed and signed-off;
  merged after cloudcdn.pro #252.

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD section 7, against
  https://tunnelward.com/.

## Log

- 2026-12-06: site created from the draftlib.com template, rebranded and
  rewritten from the Tunnelward repository at v0.0.25 (2a4710f).
