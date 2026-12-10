---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Features: tunnel, identity, policy, audit | Tunnelward"
description: "What Tunnelward does today, by theme: the tunnel, connector identity, agent policy, audit evidence and operations, with the release each shipped in."
author: "Sebastien Rousseau"
date: "2026-12-08"
language: "en-GB"
layout: "page"
og_card: "features"
breadcrumb: true
permalink: "https://tunnelward.com/features/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Features"
headline: "Features"
lead: "Services dial out to a gateway, prove what they are, and serve AI agents with no inbound port. This is the current surface, by theme."
---

## What it is for

Tunnelward serves AI agents from behind a firewall. A connector next to
your service dials out to a gateway, proves which workload it is, and
needs no inbound port. The gateway reads each MCP call, decides who may
make it, and records what it allowed.

Each table below gives the release a capability shipped in. Tunnelward
is pre-0.1.0: any release may change any API, wire format or CLI output,
and the project does not recommend production use yet. See
[getting started](/getting-started/) for the reasons it gives.

## The tunnel

| Capability | Shipped in |
| :--- | :--- |
| Register, Accept and Reject frames with a length-prefixed CBOR codec | 0.0.2 |
| TLS 1.3 only; hybrid post-quantum key exchange (X25519MLKEM768) first, optionally hybrid-only; mutual TLS | 0.0.3 |
| Reverse HTTP/2 over the connector's outbound TLS connection | 0.0.4 |
| Routing by domain (exact or `*.` wildcard), longest route and catch-all `*`; a pluggable resolver | 0.0.4, resolver in 0.0.5 |
| Pools, least-loaded of two random picks, capacity per connector, a bounded wait queue with `Retry-After`, and routes kept after connectors leave | 0.0.5 |
| Forwarding to a local HTTP/1.1 server over TCP, TLS with a pinned CA, or a Unix socket; a request hook | 0.0.5, hook in 0.0.6 |
| Several connections to several gateways, DNS discovery, jittered reconnects, lease renewal with no lost request, keep-alive pings | 0.0.6 |
| Agent ingress over HTTP/1.1 and HTTP/2 (TLS, ALPN); streaming responses with backpressure; client address from trusted proxies only, PROXY v1/v2; URL, body, timeout and rate limits | 0.0.7 |
| A stdio bridge: a local stdio MCP server served as Streamable HTTP, one process per session, with `Last-Event-ID` resumption | 0.0.13 |
| Graceful shutdown on SIGTERM or SIGINT: the gateway drains its connections, the connector sends GOAWAY, and both exit 0 | 0.0.23 |

## Connector identity and admission

| Capability | Shipped in |
| :--- | :--- |
| The registered SPIFFE ID must be the one in the connector's X.509-SVID; routes owned by identities; limits on registrations per source, domains per gateway and routes per identity | 0.0.10 |
| SVIDs from the SPIFFE Workload API or from files, rotated without a restart | 0.0.11 |
| Enrolment: a connector with no SVID redeems a one-time token for a short-lived SVID from the gateway's CA, then renews with a new key (`tunnelward enrol ca`, `token`, `revoke`) | 0.0.11 |
| Admission by attestation: a route admits only connectors presenting a passmcp statement signed by a key the gateway trusts, recent enough and with the required checks; revoking a statement drains its connections | 0.0.15 |
| Tool-list guard: the connector reports its MCP server's name, version and tool digest at registration and refuses an `initialize` or `tools/list` answer showing a new or rewritten tool, or another server | 0.0.23 |

## Agents, policy and approval

| Capability | Shipped in |
| :--- | :--- |
| OAuth 2.1 resource server per the MCP authorisation spec: bearer JWTs (ES256, RS256, PS256, EdDSA) checked against each issuer's JWK Set, audience, expiry and scopes; protected-resource metadata (RFC 9728); tokens never passed to connectors | 0.0.11 |
| Provider identification: requests from Anthropic's and OpenAI's published egress ranges tagged from a signed, versioned snapshot; Web Bot Auth signatures (RFC 9421) from listed agents raise the tag to signature level | 0.0.11 |
| Token replay defences: DPoP-bound tokens (RFC 9449), certificate-bound tokens (RFC 8705), and paths that demand bound or single-use tokens | 0.0.12 |
| Shared state: replay caches and rate limits shared by several gateways through a Redis-compatible store | 0.0.12 |
| Tool policy: permit or forbid each MCP call by agent, provider, path, method, tool and evidence level; a denied call never reaches the connector; hot reload and `tunnelward policy test`; idempotency keys on high-impact tools | 0.0.12 |
| Claim mismatches: a `User-Agent` or MCP `clientInfo` naming a provider the gateway did not see is recorded, and policy can forbid such calls | 0.0.13 |
| Risk scoring: every request scored 0 to 100 from velocity, tool-sequence drift, canary tools and canary records; policy can forbid by score, and a canary ends the session | 0.0.16 |
| Control plane (alpha): `tunnelward control` signs tool policies operators publish with OIDC tokens and serves them to gateways over mutual TLS | 0.0.19 |
| Approval of high-impact calls: a person approves exactly that call through MCP's URL elicitation and an OIDC sign-in, and the approved call runs once | 0.0.20 |
| Gateway-blind mode (experimental): an agent seals a tool call's arguments to the connector's key (HPKE with X-Wing); the gateway routes, polices and audits by tool name without reading them | 0.0.22 |
| Policy shadow mode: `shadow` paths forward what the policy would deny and log why (`would_deny`) | 0.0.23 |
| Per-route Web Bot Auth rule: a sensitive route refuses a failing agent signature while the others downgrade it | 0.0.26 |

## Audit and evidence

| Capability | Shipped in |
| :--- | :--- |
| Provider snapshots signed with a composite ML-DSA-65 + Ed25519 key; both halves must verify; ML-DSA-65 checked against NIST ACVP vectors | 0.0.12 |
| A hash-chained JSON Lines audit log of every request and admin action, with composite ML-DSA-65 + Ed25519 signed checkpoints; client addresses and certificates as keyed-hash pseudonyms, arguments and results as digests; export to OCSF 1.3.0 | 0.0.14 |
| Connector registrations in the audit log, accepted or refused, with the identity the certificate proves and the attestation it was admitted with | 0.0.18 |
| Call receipts: an opt-in signed `tw-receipt` on every answer, checked offline with `tunnelward receipt verify` | 0.0.14 |
| SIEM export: each audit entry as its OCSF event, live, to syslog (RFC 5424 over TLS) and OTLP logs, through a bounded queue that drops and counts rather than slow the log | 0.0.20 |
| Crypto inventory: `tunnelward crypto report` lists each connector connection's TLS version, key exchange, cipher suite and certificate key | 0.0.20 |
| Receipt verifiers in the SDKs: TypeScript (Node 24.7 or later) and Java (JDK 25 or later) check a `tw-receipt` offline, both halves of the composite signature | 0.0.26 |
| A .NET SDK (.NET 10, no NuGet dependency): receipt verification and the agent side of gateway-blind mode; ML-DSA and ML-KEM from the platform, Ed25519 and X25519 checked against aws-lc | 0.0.27 |

## Operations

| Capability | Shipped in |
| :--- | :--- |
| `tunnelward --version` and `--help` | 0.0.1 |
| Drain by connector, route or address with a deadline; graceful connector shutdown; a connector source allowlist | 0.0.6 |
| An admin API on its own listener (health, readiness, inventory with redaction, metrics, drain); `tunnelward dev`, `gateway`, `config check` and `doctor`; stable error ids | 0.0.8 |
| MCP envelope parsing (method, tool, declared client); a request id on every request; declared User-Agent and `traceparent` recorded | 0.0.9 |
| Dark mode per connector, route or address; certificates reloaded from disk without a restart; `tunnelward connector`; CORS per path | 0.0.9 |
| Benchmarks of added latency, memory per connection and scaling, with method and caveats (`cargo xtask bench`) | 0.0.13 |
| RED metrics per route on `/metrics` and a Grafana dashboard; a span per request as OTLP/HTTP JSON, with no OpenTelemetry SDK | 0.0.16 |
| Conformance kit (alpha): `tunnelward conformance` runs six protocol checks against a gateway as a connector, as text or JSON | 0.0.17 |
| A Helm chart for the gateway (non-root, read-only root, Secrets for TLS and the admin token, optional ServiceMonitor), published as a signed OCI chart | 0.0.17 |
| A Java Testcontainers module that starts a gateway and a connector with a throwaway PKI | 0.0.17 |
| Kubernetes operator (alpha): `tunnelward operator` keeps `TunnelwardGateway` resources running, and leaves the running gateway as it is when a change fails its checks | 0.0.21 |
| Each release carries its signed SLSA provenance as an asset, so a binary is checked with `gh attestation verify --bundle` | 0.0.24 |
| Supply-chain evidence: an OpenVEX document per release, the release signing keys published, and a release build that carries no builder path and is rebuilt by a second builder before publishing | 0.0.28 |
| Connector certificates from SPIRE, Vault or OpenBao, or cert-manager, the first three tested against the real servers; agents' tokens from Keycloak, Entra ID and Okta | 0.0.29 |
| Release binaries built and attested in an isolated workflow: SLSA Build Level 3 | 0.0.29 |
| Kubernetes Gateway API routes in the Helm chart, tested with cert-manager on a real cluster; Splunk and Microsoft Sentinel alerts on the audit events | 0.0.30 |
| Upgrades one release apart tested both ways; a reference architecture for several regions | 0.0.30 |
| A five-minute quickstart and examples, run as written on every change; `tunnelward dev` in front of a stdio MCP server | 0.0.31 |
| deb and rpm packages, a Nix flake, and AUR, Homebrew and winget files | 0.0.31 |
| Audit search and dispute bundles anyone can check offline; a read-only console checked against WCAG 2.2 AA | 0.0.32 |
| Conformance kit 1.0: permanent check ids and a versioned report | 0.0.32 |
| Tool checks: a server whose tools hide instructions for the model is refused, with measured rates published | 0.0.33 |
| A tool name served on one route only, so one server cannot shadow another's tool | 0.0.33 |
| Result checks: a tool result carrying instructions for the model is withheld before the agent reads it, with measured rates and misses published | 0.0.34 |
| Delegated identity: tools that act for a person refuse a token a client got for itself; token-exchange chains in policy and audit; a rate limit per OAuth client | 0.0.35 |
| Result findings in the signed audit log, never the text; the result checks measured on text they were not tuned on, misses included | 0.0.36 |
| Tool lists hold only the tools the caller may call; the connector holds the downstream key, from a file, Vault or OpenBao, so agents never do | 0.0.37 |
| Answers signed by the connector and checked offline by the SDKs; MCP 2026-07-28 through the gateway and the connector, its headers held to the body | 0.0.38 |
| Reload and rotate without a restart: `POST /policy/reload` and `POST /keys/rotate` on the admin API, both audited | 0.0.26 |
| `tunnelward man`, shell completions for bash, zsh, fish and PowerShell, and `make install` | 0.0.26 |
| SLOs, seven Prometheus alerts in the Helm chart and a runbook for each | 0.0.26 |

## What it is not

Tunnelward is not an LLM router, prompt guardrail or token accountant,
nor a general-purpose VPN or mesh. It is self-hosted: no vendor edge
runs the data plane for you.

Next: [how it works](/architecture/), or the [crates](/library/) behind
each of these.
