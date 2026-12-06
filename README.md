<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# tunnelward.com

The website for [Tunnelward](https://github.com/sebastienrousseau/tunnelward):
serve AI agents from behind a firewall. Services dial out to a gateway, prove
what they are, and need no inbound port.

Every statement on the site is taken from the Tunnelward repository; a page
that cannot cite the repository for a claim does not make it.

## Build

```bash
mise install      # ssg, pinned in mise.toml
make build        # ssg build, post-build fixes, content check -> docs/
make audit        # contrast and regression checks
```

`docs/` is committed and is what Cloudflare Workers serves, as static assets
(`wrangler.jsonc`). `.github/workflows/deploy-cloudflare.yml` deploys a
preview to workers.dev from a `feat/**` branch and production, on the
`tunnelward.com/*` route, from `main`. `worker/notFound.js` answers a
missing path with the 404 page and a 404 status.

## Images

Every image (logo, icons, banners and social cards) is served from
cloudcdn.pro, never from this repository. The Tunnelward set lives in the
cloudcdn.pro repository under `clients/tunnelward/v1/`.
`python3 scripts/gen-og.py` regenerates the social cards there
(`CLOUDCDN_REPO` points at that checkout).

## Layout

| Path | What it holds |
| :--- | :--- |
| `_posts/` | One Markdown file per page |
| `_layouts/` | `base`, `page` and `index` templates, header, footer, styles |
| `scripts/` | Post-build, content gate, social cards, CI checks |
| `docs/` | The built site (generated: do not edit) |
| `WEBSITE-RUNBOOK.md` | This site's checklist under the website standard |

## Licence

The website is released under Apache-2.0 or MIT, at your option. Tunnelward
itself has its own licences; see its repository.
