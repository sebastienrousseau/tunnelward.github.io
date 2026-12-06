---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Contributing to Tunnelward | Tunnelward"
description: "How to contribute to Tunnelward: the workflow, commit rules, the Contributor License Agreement and the code rules."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "contributing"
breadcrumb: true
permalink: "https://tunnelward.com/contributing/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Contributing"
headline: "Contributing"
lead: "Contributions are welcome. Here is the workflow, and what every pull request needs."
---

Tunnelward is developed at
[github.com/sebastienrousseau/tunnelward](https://github.com/sebastienrousseau/tunnelward).
The full guide is
[CONTRIBUTING.md](https://github.com/sebastienrousseau/tunnelward/blob/main/CONTRIBUTING.md);
this page summarises it.

## Workflow

1. Fork and clone the repository, and install the tools listed in
   [DEVELOPMENT.md](https://github.com/sebastienrousseau/tunnelward/blob/main/DEVELOPMENT.md)
   (Rust 1.89 or newer, `cargo-deny`, `cargo-vet`, `reuse`, `jq` and
   `rust-code-analysis-cli`).
2. Branch from `main` and open the pull request against `main`.
3. Run `cargo xtask ci` before pushing. CI runs the same command.
4. A bug fix starts with a test that fails without the fix. A behaviour
   change comes with a test and a CHANGELOG entry.

## Commits

- [Conventional Commits](https://www.conventionalcommits.org/) headers of 50
  characters at most.
- Cryptographically signed, with SSH or GPG.
- A [DCO](https://developercertificate.org) sign-off on every commit
  (`git commit -s`), certifying you have the right to contribute the change
  under the licence of the crate it touches.
- Work assisted by an AI tool says so in an `Assisted-by:` trailer.

## Contributor License Agreement

Contributions are accepted under the project's
[Contributor License Agreement](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/cla/README.md),
in addition to the DCO sign-off. You accept it once: on your first pull
request, the CLA bot asks you to comment with the sentence it gives you, and
later pull requests pass without asking again. If your employer owns what you
write, the company signs the corporate CLA once and lists the people allowed to
contribute for it.

You keep the copyright in your contribution. The agreement gives the project a
licence to use it, including under other licences, and a patent licence for
it; this is what lets the project offer a commercial licence for code that
includes yours.

The CLA texts are currently marked as drafts pending legal review, and state
that they are not in force until that notice is removed.

## Code rules

- No `unsafe`; no `unwrap`, `expect` or `panic!` outside tests.
- Functions stay within the complexity ceilings in
  [docs/POLICIES.md](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/POLICIES.md).
- Every public item is documented.
- No new third-party dependency without the maintainer's approval of that
  named dependency: ask before writing the code that needs it.
- A change to the wire protocol, the cryptography, the audit log's format or a
  security property starts as a proposal to the maintainer, then an ADR, before
  the code ([GOVERNANCE.md](https://github.com/sebastienrousseau/tunnelward/blob/main/GOVERNANCE.md)).

## Conduct and security

The project follows its
[Code of Conduct](https://github.com/sebastienrousseau/tunnelward/blob/main/CODE_OF_CONDUCT.md).
Security issues go through private reporting, never a public issue: see
[Contact](/contact/).
