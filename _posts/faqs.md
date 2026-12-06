---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Frequently asked questions about Tunnelward | Tunnelward"
description: "Common questions about Tunnelward: inbound ports, connector identity, post-quantum TLS, MCP, licences, self-hosting and production readiness."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "faqs"
breadcrumb: true
faqpage: true
permalink: "https://tunnelward.com/faqs/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "FAQ"
headline: "Frequently asked questions"
lead: "What Tunnelward is, how it admits connectors and agents, and where it is not the right tool."
---

## What is Tunnelward?

Tunnelward serves AI agents from behind a firewall: services dial out to
a gateway, prove what they are, and need no inbound port. It is a
gateway and a connector, written in Rust, with one crate per concern so
the protocol core can be fuzzed and audited on its own. See
[how it works](/architecture/) and the [crates](/library/).

## Does my service need an inbound port?

No. The connector dials out to the gateway over TLS and then serves
HTTP/2 on that same connection with the roles reversed, so the service
behind it needs no inbound port.

## How does the gateway know which connector it is talking to?

A connector registers as the SPIFFE ID in its X.509-SVID, over mutual
TLS, and no other; a route belongs to one identity, and another
identity's claim is refused. The SVID can come from the SPIFFE Workload
API or from files, or a connector with no SVID can redeem a one-time
token for a short-lived SVID from the gateway's own CA.

## How are agents authenticated?

With `[agents]` set, the gateway is an OAuth 2.1 resource server per the
MCP authorisation spec. It checks each bearer JWT against its issuer's
JWK Set, audience, expiry and scopes, and never passes the token to a
connector. Tokens can also be bound to a DPoP key or a client
certificate.

## Is it post-quantum?

The key exchange is. Every TLS hop is TLS 1.3 only, with the hybrid
group `X25519MLKEM768` offered first; by default it falls back to
classical groups, and `HybridOnly` removes that fallback. What
Tunnelward signs itself (audit checkpoints, receipts, provider
snapshots, control-plane bundles) uses a composite ML-DSA-65 + Ed25519
key. Certificates are still classical (ECDSA P-256, as SPIRE issues).

## What does it do for MCP?

The gateway parses each MCP call's envelope (method, tool, declared
client) without its arguments. A per-tool policy permits or forbids each
call, and a denied call never reaches the connector. A high-impact tool
can require a person's approval of exactly that call. The connector can
serve a local stdio MCP server as Streamable HTTP, and refuses a tool
list showing a new or rewritten tool before an agent sees it. Routes can
admit only connectors whose MCP server passed passmcp.

## Is Tunnelward ready for production?

Not yet. Timestamp-anchored audit checkpoints are still to come, and
attestations are trusted by key only, not through keyless Sigstore.
Tunnelward is pre-0.1.0: any release may change any API, wire format or
CLI output. See the [roadmap](/roadmap/).

## What licences does it use?

Two, split by what you embed. The crates that ship inside your services
(`tunnelward-proto`, `-crypto`, `-identity`, `-mcp`, `-connector`,
`-conformance`, `-testpki` and the Java Testcontainers module) are MIT
OR Apache-2.0, at your option. The gateway and tools you run
(`tunnelward-gateway`, `-policy`, `-audit`, `-attest`, `-risk`, the
`tunnelward` binary and `xtask`) are GPL-3.0-only. The gate fails if a
permissive crate depends on a GPL one.

## Can I run it myself?

Yes; Tunnelward is self-hosted, and it does not offer a vendor edge to
run the data plane for you. It installs with
`cargo install --locked tunnelward`, as pre-built binaries for Linux,
macOS and Windows on each GitHub Release, as a container image at
`ghcr.io/sebastienrousseau/tunnelward`, or with a Helm chart. See
[getting started](/getting-started/).

## Is it a VPN or an LLM gateway?

Neither. It is not a general-purpose VPN or mesh. For LLM routing,
prompt guardrails or token accounting, use an MCP or LLM gateway such as
agentgateway in front of it. See [comparisons](/comparisons/).
