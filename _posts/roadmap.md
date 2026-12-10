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

The readiness phase ran from v0.0.29 to v0.0.32. Signed-receipt
verification in the TypeScript and Java SDKs shipped in 0.0.26, the
.NET SDK in 0.0.27, the supply-chain work (OpenVEX, published signing
keys, a reproducible release build) in 0.0.28, and the identity
integrations (SPIRE, Vault, OpenBao, cert-manager, guides for
Keycloak, Entra ID and Okta) with SLSA Build Level 3 in 0.0.29, and
operations (the Kubernetes Gateway API, Splunk and Sentinel alerts,
version-skew tests, a multi-region reference architecture) in 0.0.30,
and developer experience (the five-minute quickstart, examples, deb,
rpm, Nix, AUR, Homebrew and winget packages, and the SDKs ready for
NuGet and Maven Central) in 0.0.31, and audit search, dispute
bundles, a read-only console checked against WCAG 2.2 AA, conformance
kit 1.0 and registry publishing in 0.0.32.

## Tool trust and delegated identity

From a review of the research on MCP security: enforcement belongs
outside the model, so each of these is a deterministic check at the
gateway or connector.

- **v0.0.33 (shipped).** Tool-metadata checks at registration (hidden
  instructions, URLs, encoded content, hidden Unicode), with a published
  false-positive rate; tool names normalised, and the same tool name on
  two routes refused.
- **v0.0.34 (shipped).** The same checks on tool results.
- **v0.0.35 (shipped).** Delegated identity: an agent acting for a
  user (OAuth token exchange, RFC 8693), tools for a user refused to a
  client acting for itself, and a rate limit per OAuth client.
- **v0.0.36 (shipped).** Result findings in the audit log, and the
  result checks measured on text they were not tuned on.
- **v0.0.37 (shipped).** The connector holds the downstream key, so
  agents never do; agents see only the tools they may call.
- **v0.0.38 (shipped).** Answers the connector signs, beside the
  gateway's receipts; signing keys scoped to routes; MCP's 2026-07-28
  revision through the gateway and the connector.
- **When what they need exists.** Attestations that name the tool set
  and sensitivity labels on tools wait for a passmcp release that names
  each tool's digest; external timestamps on audit checkpoints wait for
  the choice of a timestamp authority; a cryptographic bill of
  materials.

Several of these close gaps the [threat model](/security/) names today:
tool poisoning and squatting (v0.0.33), injection through results
(v0.0.34), delegation confusion (v0.0.35), credential exposure (v0.0.37),
and tampering by a compromised gateway with the answers it passes on
(v0.0.38); attestations that cannot pin the tool set and unanchored
audit checkpoints remain.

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
