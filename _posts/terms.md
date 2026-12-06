---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Terms of use for tunnelward.com | Tunnelward"
description: "Tunnelward is open source under GPL-3.0-only for the gateway and binaries, and MIT OR Apache-2.0 for the SDK crates."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "terms"
breadcrumb: true
permalink: "https://tunnelward.com/terms/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Terms"
headline: "Terms of use"
lead: "Tunnelward is free and open-source software, provided without warranty."
---

## The Tunnelward software

Tunnelward uses two licences, split by what you embed:

- **MIT OR Apache-2.0, at your option:** `tunnelward-proto`,
  `tunnelward-crypto`, `tunnelward-identity`, `tunnelward-mcp`,
  `tunnelward-connector`, `tunnelward-conformance`, `tunnelward-testpki`, and
  the Java Testcontainers module. These ship inside your services.
- **GPL-3.0-only:** `tunnelward-gateway`, `tunnelward-policy`,
  `tunnelward-audit`, `tunnelward-attest`, `tunnelward-risk`, the `tunnelward`
  binary and `xtask`. These are the gateway and tools you run.

The full texts are
[LICENSE-MIT](https://github.com/sebastienrousseau/tunnelward/blob/main/LICENSE-MIT),
[LICENSE-APACHE](https://github.com/sebastienrousseau/tunnelward/blob/main/LICENSE-APACHE)
and
[LICENSE-GPL](https://github.com/sebastienrousseau/tunnelward/blob/main/LICENSE-GPL).
Files name their licence in SPDX headers, and `REUSE.toml` covers the rest.
The Tunnelward logo is a Noun
Project icon used under the maintainer's licence, not under either of these.

The software is provided "as is", without warranty of any kind; see the
licence texts for the full terms. Before 0.1.0, any release may change any
API, wire format or CLI output, and the project says it is not ready for
production use yet.

## This website

The content and code of this website are a separate project from the
software, licensed under Apache-2.0 OR MIT. The site is published by
Sebastien Rousseau.
