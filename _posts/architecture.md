---
name: "Tunnelward"
short_name: "Tunnelward"
title: "How it works: connectors, gateway, identity | Tunnelward"
description: "How Tunnelward works: connectors dial out over mutual TLS with hybrid post-quantum key exchange, prove a SPIFFE identity, and serve policed MCP calls."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "architecture"
breadcrumb: true
permalink: "https://tunnelward.com/architecture/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "How it works"
headline: "How Tunnelward works"
lead: "A connector dials out, proves which workload it is, and serves the requests the gateway admits, checks and records."
---

## Two parts

```text
AI agent ──▶ ingress ┐                 ┌ connector listener ◀── connector ──▶ target
                     └──── gateway ────┘   (dialled out over       (next to    (HTTP service,
                                            mutual TLS 1.3)         the service) Unix socket
                                                                                 or stdio MCP)
```

**The gateway** is the one public part. It has an ingress listener, where
agents send requests, and a connector listener, where connectors dial
in. It decides who may call what, writes the audit log, and passes each
admitted request to a connector.

**The connector** is a small process next to the service it fronts, the
target. It dials out to the gateway, so the service needs no inbound
port, and serves the requests that come back over that connection. The
target is an HTTP service (on loopback, over a Unix socket, or over TCP
or TLS elsewhere), or an MCP server over stdio that the connector starts for each session.

## The connection

The connector opens TLS 1.3 to the gateway with its own certificate
(mutual TLS) and ALPN `tw/1`, and sends one length-prefixed register
frame saying which routes and domains it serves. The gateway answers
with one Accept or Reject. On acceptance both sides switch the same
connection to HTTP/2 with the roles reversed: the gateway sends
requests, the connector answers (ADR 0001).

Every TLS hop is TLS 1.3 only and offers the hybrid post-quantum group
`X25519MLKEM768` first, on the connector hop and on agents' connections
(ADR 0002). Every post-quantum mechanism is hybrid with a classical
one, so a flaw in either alone does not break confidentiality or
authenticity.

## Identity

A connector's certificate is an X.509-SVID carrying a SPIFFE ID such as
`spiffe://example.org/ns/prod/sa/payments`. The gateway reads the ID
from the certificate it verified and refuses a register frame naming
any other. SVIDs come from SPIRE (the Workload API), from files, or
from the gateway's own enrolment CA, which issues a short-lived SVID
for a one-time token.

## Routing

A route is a path prefix such as `mcp/payments`; it serves
`/mcp/payments` and everything under it, on whole path segments. The
longest matching route wins, and `*` is the catch-all. A connector may
also claim domains, so the request's host chooses too.

A route belongs to the identity that holds it, or to the identities the
gateway's file names as its owners: another identity's claim is
refused. Connectors with the same routes share the traffic; each
connection takes up to its `capacity` requests at a time, and requests
wait a short while, in arrival order, when all are busy. When the last
connector leaves, its routes are kept for a while, so requests get 503
(try again) rather than 404 (no such route).

## Admission by attestation

A route can admit only connectors that present a passmcp attestation: a
signed statement that passmcp tested the server the connector fronts,
recent enough and with the checks the route requires. The gateway reads
a DSSE envelope, bare or inside a Sigstore bundle, and trusts the
public keys its configuration lists (ADR 0009). Keyless Sigstore is not
supported. A digest added to the revocation file drains the
connections admitted with that statement.

The connector can also pin its MCP server's tool list. It reports the
server's name, version and tools when it registers, and replaces any
later `initialize` or `tools/list` answer showing a new or changed
tool, or another server, with a JSON-RPC error before an agent sees it
(ADR 0017).

## Agents and policy

The gateway reads MCP's JSON-RPC envelope: which method, which tool.
That is what per-tool policy, approval, the audit log's tool names and
the risk score work on.

- **Agents' tokens.** With `[agents]`, the gateway is an MCP resource
  server: every request needs an OAuth bearer token from a listed
  issuer, for this gateway, with the required scopes. The token is
  removed before the request goes to the connector.
- **Evidence.** Each caller's identity has an evidence level:
  `declared`, `network` or `cryptographic`. Requests from AI providers'
  published egress ranges are tagged with the provider.
- **Tool policy.** Rules permit or forbid calls by agent, provider,
  path, MCP method, tool, evidence level, risk score, and whether the
  request's self-description disagrees with what the gateway saw.
  Forbid wins; when no rule matches, `default` applies, and it is
  `deny` unless the file says otherwise.
- **High-impact tools** need cryptographic evidence and an
  `Idempotency-Key`, and with `[approval]` a person approves exactly
  that call (ADR 0014).

## Risk

Every request is scored 0 to 100 from four signals (ADR 0011): velocity
per client, tool and IP prefix; tool-sequence drift; canary tools; and
canary records. Policy can forbid by score. A canary refuses the call
and ends the session.

## Audit and evidence

The audit log records every request, every admin action and every
connector registration, accepted or refused, as JSON Lines. Each line
carries the hash of the one before it, and signed checkpoints cover the
chain, so a removed, reordered or edited line is found by anyone with
the public key, offline (ADR 0008). Checkpoints and receipts are signed
with a composite ML-DSA-65 and Ed25519 key: both signatures must verify
(ADR 0007). Client addresses and certificates are kept as keyed-hash
pseudonyms, and arguments and results as digests.

## Leases

An accepted connection holds a lease, an hour by default. Before it
ends, the connector opens a successor, then the old connection finishes
its requests. Registration re-checks identity and attestation every
time, which is how renewed SVIDs take effect (ADR 0005). A change to the
revocation file takes effect at once: the gateway drains connections
admitted with a revoked statement.

## Gateway-blind mode (experimental)

For the most sensitive tools, an agent can seal a call's arguments to
the connector's key with HPKE and X-Wing, a hybrid post-quantum KEM. The
gateway still routes, polices and audits by tool name, but relays the
arguments without reading them (ADR 0016). Policy on who may call which
tool still applies; policy on the arguments cannot.

## Where it lives in the code

The concerns above map to [crates](/library/): `tunnelward-proto` for
the register frames, `tunnelward-crypto` for TLS, `tunnelward-identity`
for SVIDs, `tunnelward-attest` for admission, `tunnelward-policy` and
`tunnelward-risk` for decisions, `tunnelward-audit` for the log, and
`tunnelward-gateway` and `tunnelward-connector` for the two sides. Each
design decision has an
[architecture decision record](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/adr/README.md).
