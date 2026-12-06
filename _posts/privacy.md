---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Privacy: what tunnelward.com collects | Tunnelward"
description: "The Tunnelward website runs no analytics; its one cookie is Cloudflare's bot check. Tunnelward itself is self-hosted on infrastructure you operate."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "privacy"
breadcrumb: true
permalink: "https://tunnelward.com/privacy/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Privacy"
headline: "Privacy"
lead: "No analytics on this site, and one security cookie. Tunnelward runs on your infrastructure, under your control."
---

## This website

This site runs no analytics or tracking scripts. Its Content-Security-Policy
lets scripts load only from the site itself. Its own scripts apply your theme
and run the navigation menu and the theme toggle; the site generator adds the
site search.

- **Theme preference.** If you press the theme toggle, your choice (`light` or
  `dark`) is saved in your browser's local storage under the key `theme`, so
  the next page opens in the same theme. Nothing is saved until you press it,
  and the value never leaves your browser. Clearing this site's data in your
  browser removes it.
- **Search.** Site search runs in your browser. Its Content-Security-Policy
  allows scripts to fetch only from this site, so a search sends nothing
  elsewhere.
- **Bot check.** Cloudflare, which serves the site, adds a short script to
  each page that checks whether a browser or an automated client is making
  the request. It sends its result to Cloudflare under this site's address
  (`/cdn-cgi/challenge-platform/`) and stores it in one cookie,
  `cf_clearance`, which your browser keeps for a year and scripts cannot
  read. It is there to block abusive traffic, not to track you.
- **No forms.** The site has no forms and posts nothing.
- **Hosting.** Pages are served by Cloudflare Workers, and
  every image (logo, icons, banners and social cards) by cloudcdn.pro. Like
  any web host, these services receive the requests your browser makes to
  them. Fonts and scripts are self-hosted.

## The Tunnelward software

Tunnelward is self-hosted: the gateway, its connectors, the audit log and any
store or SIEM it exports to run on infrastructure you operate, and the
organisation that runs it decides what is kept.

By default the audit log holds client addresses and certificates only as
keyed-hash pseudonyms, and tool arguments and results only as SHA-256 digests,
with no query strings. Raw client addresses are kept only if you opt in, in a
separate file, for at most 30 days.

The repository includes a
[data protection impact assessment template](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/DPIA.md)
that states what each part records.
