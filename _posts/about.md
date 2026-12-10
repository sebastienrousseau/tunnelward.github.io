---
name: "Tunnelward"
short_name: "Tunnelward"
title: "About Tunnelward and its maintainer | Tunnelward"
description: "Tunnelward is an open-core gateway and connector that let services behind a firewall serve AI agents, maintained by Sebastien Rousseau."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "about"
breadcrumb: true
permalink: "https://tunnelward.com/about/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "About"
headline: "About Tunnelward"
lead: "A self-hosted gateway and connector for serving AI agents from behind a firewall."
---

Tunnelward is a Rust gateway and connector that let a service behind a
firewall serve AI agents without an inbound port. The service's connector
dials out to the gateway, proves which workload it is, and carries agents'
requests over that connection, with hybrid post-quantum key exchange on every TLS hop and
an audit trail that can be verified offline.

It is part of the Satellion suite, alongside passmcp, which writes the
attestations Tunnelward checks.

## Project facts

| Fact | Detail |
| :--- | :--- |
| **Crates** | 12 published on crates.io ([the crates](/library/)) |
| **Language** | Rust, 2024 edition |
| **Minimum Rust version** | 1.89 |
| **Licences** | GPL-3.0-only for the gateway and the binary; MIT OR Apache-2.0 for the connector and SDK crates |
| **Latest release** | [0.0.38](https://crates.io/crates/tunnelward/0.0.38), 10 December 2026 |
| **Status** | Pre-0.1.0: not yet for production |
| **Source** | [github.com/sebastienrousseau/tunnelward](https://github.com/sebastienrousseau/tunnelward) |
| **Security policy** | [SECURITY.md](https://github.com/sebastienrousseau/tunnelward/blob/main/SECURITY.md) |

## Who builds Tunnelward?

Tunnelward has one maintainer,
[Sebastien Rousseau](https://github.com/sebastienrousseau), who reviews and
merges every change and cuts every release. A second maintainer from another
organisation is a goal on the project's roadmap. How decisions are made is set
out in
[GOVERNANCE.md](https://github.com/sebastienrousseau/tunnelward/blob/main/GOVERNANCE.md).

## How is it licensed?

Tunnelward is open core, with two licences split by what you embed:

| Crates | Licence |
| :--- | :--- |
| `tunnelward-proto`, `tunnelward-crypto`, `tunnelward-identity`, `tunnelward-mcp`, `tunnelward-connector`, `tunnelward-conformance`, `tunnelward-testpki`, and the Java Testcontainers module | MIT OR Apache-2.0, at your option |
| `tunnelward-gateway`, `tunnelward-policy`, `tunnelward-audit`, `tunnelward-attest`, `tunnelward-risk`, the `tunnelward` binary, `xtask` | GPL-3.0-only |

Contributions are to be accepted under a Contributor License Agreement; its
texts are drafts pending legal review and not yet in force. It would let the project
also offer the code under a commercial licence that funds the open core. Security features stay in
the open crates: post-quantum TLS, mutual TLS, route ownership, policy and the
audit log are never moved behind the commercial licence.

This website is a separate project, licensed under Apache-2.0 OR MIT.

## Where next?

- **Source:** [github.com/sebastienrousseau/tunnelward](https://github.com/sebastienrousseau/tunnelward)
- **Author:** [sebastienrousseau.com](https://sebastienrousseau.com/)
- **Status and plans:** [roadmap](/roadmap/), [changelog](/changelog/)
