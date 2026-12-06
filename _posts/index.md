---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Tunnelward: serve AI agents from behind a firewall"
description: "Serve AI agents from behind a firewall: services dial out to a gateway, prove what they are, and need no inbound port."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "index"
og_card: "home"
software_app: true
permalink: "https://tunnelward.com/"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Tunnelward"
headline: "Serve AI agents from behind a firewall"
lead: "Services dial out to a gateway, prove what they are, and need no inbound port."
---

## Why does Tunnelward exist?

Tunnelward lets an MCP server or internal tool behind a firewall serve AI
agents with no inbound port. A connector next to the service dials out to a
gateway you run, and agents' requests travel back down that outbound
connection as reverse HTTP/2.

## What does it do?

- **Post-quantum on every TLS hop.** TLS 1.3 only, with the hybrid
  `X25519MLKEM768` key exchange offered first, and mutual TLS between
  connector and gateway.
- **Proven connector identity.** A connector registers as the SPIFFE ID in
  its X.509-SVID and no other, and each route belongs to one identity.
- **Admission by attestation.** A route can admit only connectors that
  present a signed passmcp statement about one of its targets.
- **Per-tool policy.** Each MCP call is permitted or forbidden by agent,
  provider, path, method, tool and evidence level; a denied call never
  reaches the connector.
- **An audit trail you can check offline.** A hash-chained log with signed
  checkpoints, verified with `tunnelward audit verify`.

## How do I try it?

```bash
python3 -m http.server 8080 &              # any local HTTP service
tunnelward dev --to http://127.0.0.1:8080  # gateway and connector, one process
curl http://127.0.0.1:8000/                # an agent's request, through the tunnel
```

`tunnelward dev` runs a gateway and a connector in one process, over the
same mutual TLS with post-quantum key exchange that a real deployment uses,
with every listener on loopback. See [Getting started](/getting-started/).

## Is it ready for production?

Tunnelward is at 0.0.25 and is not ready for production yet: timestamp-anchored
audit checkpoints are still to come, and attestations are trusted by key only,
not through keyless Sigstore. Before 0.1.0, any release may change any API,
wire format or CLI output. It is self-hosted. See the [roadmap](/roadmap/) and
the [changelog](/changelog/).
