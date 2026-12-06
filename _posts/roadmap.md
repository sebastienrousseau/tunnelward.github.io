---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Roadmap: what comes before 0.1.0 | Tunnelward"
description: "What is planned for Tunnelward after the current release, in order: readiness, then tool trust and delegated identity, then later work."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "roadmap"
breadcrumb: true
permalink: "https://tunnelward.com/roadmap/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Roadmap"
headline: "Roadmap"
lead: "What is planned after the current release, in order, by release number rather than date."
---

The roadmap lists what is planned, in order. Plans change; the
[changelog](/changelog/) records what shipped. Each release adds 0.0.1
to the version, and the roadmap gives release numbers, not dates.

## Readiness

The roadmap's readiness phase runs from v0.0.25 to v0.0.30. It lists a
.NET SDK (connector and gateway-blind helper) and signed-receipt
verification in every SDK under v0.0.25; the CHANGELOG's entry for the
0.0.25 release does not include them.

- **v0.0.26: supply chain.** Builds reproduced by a second builder, SLSA
  Build Level 3, OpenVEX statements, `security.txt`.
- **v0.0.27: identity integrations.** SPIRE, cert-manager and Vault, and
  tested OAuth guides for Entra ID, Okta and Keycloak.
- **v0.0.28: operations.** The Kubernetes Gateway API, Splunk and
  Sentinel content, a multi-region reference architecture, version-skew
  tests, SLOs and runbooks.
- **v0.0.29: developer experience.** A five-minute quickstart, an
  examples repository, packages for common package managers.
- **v0.0.30.** The console's accessibility audit, audit search and
  receipt export for disputes, conformance kit 1.0, a bug bounty.

## Tool trust and delegated identity

From a review of the research on MCP security: enforcement belongs
outside the model, so each of these is a deterministic check at the
gateway or connector.

- **v0.0.31.** Tool-metadata checks at registration (hidden
  instructions, URLs, encoded content, hidden Unicode), with a published
  false-positive rate; tool names normalised, and the same tool name on
  two routes refused.
- **v0.0.32.** The same checks on tool results.
- **v0.0.33.** Delegated identity: an agent acting for a user (OAuth
  token exchange, RFC 8693), user and service personas, the agent never
  exceeding its user; per-identity rate limits.
- **v0.0.34.** The connector attaches downstream credentials itself, so
  agents never hold them; agents see only the tools they may call.
- **v0.0.35.** Attestations that name the tool set, signing keys scoped
  to routes and sensitivity levels, sensitivity labels on tools.
- **v0.0.36.** Connector-signed answers in call receipts; external
  timestamps on audit checkpoints; a cryptographic bill of materials.

Several of these close gaps the [threat model](/security/) names today:
tool poisoning and squatting (v0.0.31), injection through results
(v0.0.32), delegation confusion (v0.0.33), credential exposure (v0.0.34),
attestations that cannot pin the tool set (v0.0.35), and tampering by a
compromised gateway and unanchored audit checkpoints (v0.0.36).

## Later

No release number is given for these:

- a gateway in a confidential-computing enclave, attested to connectors;
- post-quantum certificates once the standards and SPIRE support them;
- continuous re-attestation;
- approvers signing with their own hardware key;
- revocation pushed through OpenID Shared Signals;
- MCP's 2026-07-28 revision once clients adopt it;
- formal models of the register handshake and gateway-blind mode;
- a second maintainer from another organisation.

## Before 0.1.0

Until 0.1.0, any release may change any API, wire format or CLI output,
and only the latest release is supported. From 0.1.0, some releases will
be long-term support lines, with fixes for security vulnerabilities and
for defects that break their documented behaviour for 12 months. How an
LTS fix is numbered is to be decided before 0.1.0.

The full file is
[ROADMAP.md](https://github.com/sebastienrousseau/tunnelward/blob/main/ROADMAP.md).
