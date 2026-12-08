---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Crates: embed a connector or a gateway | Tunnelward"
description: "Tunnelward is a Rust workspace with one crate per concern: what each crate does, its licence, and where to find it on crates.io and docs.rs."
author: "Sebastien Rousseau"
date: "2026-12-08"
language: "en-GB"
layout: "page"
og_card: "library"
breadcrumb: true
permalink: "https://tunnelward.com/library/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Crates"
headline: "Crates"
lead: "One crate per concern, so the protocol core can be fuzzed and audited on its own."
---

## Embed it

The `tunnelward` binary operates everything, but the connector and the
gateway are libraries too:

```toml
[dependencies]
tunnelward-connector = "0.0.25"   # embed a connector in your service
tunnelward-gateway = "0.0.25"     # embed a gateway in your server
```

`tunnelward-proto` and `tunnelward-crypto` are the wire protocol and the
TLS configuration underneath them. `tunnelward-proto` has one optional
Cargo feature, `io`, which adds its async frame I/O on tokio. The minimum supported Rust version is 1.89.

## Published crates

Twelve workspace crates are on crates.io.

| Crate | Purpose | Licence | Links |
| :--- | :--- | :--- | :--- |
| `tunnelward-proto` | Register frames, limits and error codes | MIT OR Apache-2.0 | [crates.io](https://crates.io/crates/tunnelward-proto) · [docs.rs](https://docs.rs/tunnelward-proto/latest/tunnelward_proto/) |
| `tunnelward-crypto` | rustls configuration with hybrid post-quantum key exchange: X25519MLKEM768 on every TLS hop | MIT OR Apache-2.0 | [crates.io](https://crates.io/crates/tunnelward-crypto) · [docs.rs](https://docs.rs/tunnelward-crypto/latest/tunnelward_crypto/) |
| `tunnelward-identity` | The SPIFFE ID in an X.509-SVID, the SPIFFE Workload API client, and the enrolment CA and signing requests | MIT OR Apache-2.0 | [crates.io](https://crates.io/crates/tunnelward-identity) · [docs.rs](https://docs.rs/tunnelward-identity/latest/tunnelward_identity/) |
| `tunnelward-mcp` | MCP envelope parsing for Streamable HTTP and SSE: the method, id and tool name, read from the request body without its arguments | MIT OR Apache-2.0 | [crates.io](https://crates.io/crates/tunnelward-mcp) · [docs.rs](https://docs.rs/tunnelward-mcp/latest/tunnelward_mcp/) |
| `tunnelward-connector` | Outbound registration and the stdio bridge: the private side, next to the MCP server | MIT OR Apache-2.0 | [crates.io](https://crates.io/crates/tunnelward-connector) · [docs.rs](https://docs.rs/tunnelward-connector/latest/tunnelward_connector/) |
| `tunnelward-conformance` | Protocol checks run against a gateway as a connector (alpha) | MIT OR Apache-2.0 | [crates.io](https://crates.io/crates/tunnelward-conformance) · [docs.rs](https://docs.rs/tunnelward-conformance/latest/tunnelward_conformance/) |
| `tunnelward-attest` | passmcp attestations in DSSE envelopes or Sigstore bundles, checked offline; per-route rules and revocation | GPL-3.0-only | [crates.io](https://crates.io/crates/tunnelward-attest) · [docs.rs](https://docs.rs/tunnelward-attest/latest/tunnelward_attest/) |
| `tunnelward-policy` | Per-tool policy and evidence levels: which agent may make which MCP call | GPL-3.0-only | [crates.io](https://crates.io/crates/tunnelward-policy) · [docs.rs](https://docs.rs/tunnelward-policy/latest/tunnelward_policy/) |
| `tunnelward-audit` | Hash-chained log with signed checkpoints, pseudonyms, signed call receipts, an offline verifier and OCSF export | GPL-3.0-only | [crates.io](https://crates.io/crates/tunnelward-audit) · [docs.rs](https://docs.rs/tunnelward-audit/latest/tunnelward_audit/) |
| `tunnelward-risk` | A 0 to 100 risk score from velocity, tool-sequence drift, canary tools and canary records | GPL-3.0-only | [crates.io](https://crates.io/crates/tunnelward-risk) · [docs.rs](https://docs.rs/tunnelward-risk/latest/tunnelward_risk/) |
| `tunnelward-gateway` | Ingress, routing, admission and the admin API: the public side agents connect to | GPL-3.0-only | [crates.io](https://crates.io/crates/tunnelward-gateway) · [docs.rs](https://docs.rs/tunnelward-gateway/latest/tunnelward_gateway/) |
| `tunnelward` | The `tunnelward` command-line tool | GPL-3.0-only | [crates.io](https://crates.io/crates/tunnelward) · [docs.rs](https://docs.rs/crate/tunnelward/latest) |

## Unpublished crates

| Crate | Purpose | Licence |
| :--- | :--- | :--- |
| `tunnelward-testpki` | Test-only certificates and keys for Tunnelward's tests | MIT OR Apache-2.0 |
| `tunnelward-bench` | Benchmarks of the gateway: added latency, memory per connection, scaling | GPL-3.0-only |
| `xtask` | Developer tasks; `cargo xtask ci` is the single gate | GPL-3.0-only |

## Two licences, split by what you embed

The permissive crates ship inside your services, as the connector
library and the SDKs' base. The GPL-3.0-only crates are the gateway and
tools you run, not embed. The gate fails if a permissive crate depends
on a GPL one (`scripts/licence-boundary.sh`).

## Beyond Rust

The repository also carries SDKs for agents in TypeScript, Java and
.NET. Each verifies a gateway's signed receipts offline (`sdk/*/receipt`,
and `Receipt.Verify` in .NET) and seals tool calls for gateway-blind
mode (experimental; `sdk/*/blind`, and `Blind.SealCall` in .NET). The
TypeScript SDK runs on Node (browsers through kyberlib-wasm, not yet
tested in a browser); the .NET SDK needs .NET 10 on Windows, or on Linux
with OpenSSL 3.5. There is also a Java Testcontainers module
(`sdk/java/testcontainers`, MIT OR Apache-2.0) that starts a gateway
and a connector with a throwaway PKI for integration tests.

## Guarantees

- No `unsafe` code in any published crate (`unsafe_code = "forbid"`).
  The one exception is the counting allocator in the unpublished
  benchmark crate.
- No `unwrap`, `expect` or `panic!` outside tests.

> **API stability.** Pre-0.1.0, any release may change any API, wire
> format or CLI output; the CHANGELOG says what changed. The minimum
> Rust version may rise in any release.

Locally, `cargo doc --workspace --open` builds the API reference for
the whole workspace. See [how it works](/architecture/) for how the
crates fit together.
