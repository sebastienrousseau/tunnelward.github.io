---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Comparisons and migration guides | Tunnelward"
description: "Tunnelward's own column with the test behind each cell, migration guides from Cranker and Cloudflare Tunnel, and when not to use it."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "comparisons"
breadcrumb: true
permalink: "https://tunnelward.com/comparisons/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Comparisons"
headline: "How Tunnelward compares"
lead: "Tunnelward's side, backed by its tests; the migration guides; and the cases where something else fits better."
---

## Why there is no comparison matrix yet

A comparison with other tunnels and MCP gateways (ngrok, Cloudflare
Tunnel, agentgateway and others) needs a sourced claim about each
product, and the project writes none until it has one. That comparison
is not written yet.

What can be shown is Tunnelward's own column, with the test that shows
each cell. The tunnel has carried traffic since 0.0.4.

| Project | Inbound port needed | Connector identity checked | Admission by attestation | Self-hosted |
| :--- | :---: | :---: | :---: | :---: |
| **Tunnelward** | No: connectors dial out (`tests/tunnel.rs`) | Yes: SPIFFE ID from the SVID (`tests/ownership.rs`) | Yes: a signed passmcp statement per route (`tests/attestation.rs`) | Yes |

## Migrating from Cranker

Cranker and Tunnelward solve the same first problem the same way: a
service behind a firewall dials out to a router, and clients reach it
through the router with no inbound port. The guide maps a Cranker
deployment (`cranker-connector` and `mu-cranker-router`) onto
Tunnelward. Its facts about Cranker are from Cranker's sources as of
2026-11-28; check them against the version you run.

Where Tunnelward differs:

| Aspect | Tunnelward |
| :--- | :--- |
| Connector | A separate process beside your service (`tunnelward connector`), or the `tunnelward-connector` Rust crate embedded |
| Gateway | A ready binary (`tunnelward gateway --config`), a container image and a Helm chart; or the `tunnelward-gateway` crate embedded |
| Transport | HTTP/2 with reversed roles over one TLS 1.3 connection per socket |
| Connector authentication | Required: mutual TLS with an X.509-SVID; the gateway checks the SPIFFE ID in the verified certificate against what the connector claims |
| Route ownership | A route belongs to the identity holding it, or to the identities `[[connectors.owners]]` names |
| Encryption | TLS 1.3 only, hybrid post-quantum key exchange (X25519MLKEM768) offered first on every TLS hop |
| MCP | Parses MCP calls: per-tool policy, audit log, attestation of the server, tool-list guard |

Cranker's protocol is not spoken: a Cranker connector cannot register
with a Tunnelward gateway, nor the reverse. The guide runs both side by
side and moves routes one at a time.

What you give up today: there is no Java connector library, so a Java
service runs the connector beside it, not in its JVM; `routes_keep_time`
and `max_wait` are set in code, not yet in the gateway's TOML file; and
the gateway's observer hooks, the equivalent of Cranker's
`ProxyListener`, are in Rust only.

Read the full guide:
[from-cranker.md](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/migration/from-cranker.md).

## Migrating from Cloudflare Tunnel

Both let a service with no inbound port be reached from outside: a small
process next to the service dials out, and requests come back over that
connection. The difference is who runs the other end. With Tunnelward,
the connector connects to a gateway you run, and nothing outside your
infrastructure sits in the path. The guide's facts about Cloudflare
Tunnel are from Cloudflare's documentation and `cloudflared`'s source as
of 2026-11-28; check them against the version you run.

The guide suggests moving to Tunnelward when the MCP servers are
internal and the traffic must stay on infrastructure you control, or when
you need per-tool policy, workload identity and an audit trail at the
tunnel itself. It suggests staying on Cloudflare Tunnel if you want
Cloudflare's edge (its CDN, WAF and global anycast) in front of a public
site.

What you gain: no third party in the request path, workload identity and
route ownership instead of a shared tunnel token, post-quantum key
exchange on every TLS hop, and, for MCP servers, per-tool policy, approval, a
signed audit log you hold, admission by passmcp attestation and the
tool-list guard.

What you give up: Tunnelward does not cache, does not filter web attacks
in front of a public site, and has no global anycast network; you run
the gateway, its availability and its DDoS protection. Tunnelward
carries HTTP only, not SSH, raw TCP or private-network traffic.

Read the full guide:
[from-cloudflare-tunnel.md](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/migration/from-cloudflare-tunnel.md).

## When not to use Tunnelward

- **In production, yet.** Timestamp-anchored audit checkpoints are still
  to come, and attestations are trusted by key only, not through keyless
  Sigstore.
- **For LLM routing, prompt guardrails or token accounting.** Use an MCP
  or LLM gateway such as agentgateway in front of it.
- **As a general-purpose VPN or mesh.**
- **If you want a vendor edge to run the data plane for you.** Tunnelward
  is self-hosted.

See the [roadmap](/roadmap/) for what is planned, and
[security](/security/) for the threat model and its known gaps.
