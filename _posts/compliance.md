---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Compliance: audit log, receipts, DPIA | Tunnelward"
description: "Tunnelward's audit log, signed call receipts, OCSF export, pseudonymisation, DPIA template and compliance mapping, and what they do not claim."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "compliance"
breadcrumb: true
permalink: "https://tunnelward.com/compliance/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Compliance"
headline: "Audit and compliance"
lead: "Evidence of every call and decision, recorded with personal data minimised, and a mapping an assessor can start from."
---

## What this is not

Using Tunnelward does not make anyone compliant with anything. Each
framework applies to an organisation and its whole system, and
Tunnelward is one component of it. The repository's compliance mapping
says where Tunnelward provides a mechanism a control can rely on;
whether the control is met depends on how it is deployed, configured and
operated, which is the deployer's to show. The mapping has not been
reviewed by an auditor. Tunnelward claims no certification.

## The audit log

With `[audit]`, every request, admin action and connector registration
is written to a hash-chained JSON Lines log.

- **Tamper-evident.** Each line names the hash of the one before.
  Checkpoints are signed every 1,000 lines or 60 seconds with a composite
  ML-DSA-65 + Ed25519 key, and vouch for every line before them.
- **Verifiable offline.** `tunnelward audit verify` checks the log and
  names the first line that was changed, removed or reordered.
- **Registrations included.** Each registration is recorded as accepted,
  refused (with the `TW-R` error id and the reason) or failed, with the
  SPIFFE ID the client certificate proves next to the one the frame
  claims, and the SHA-256 of the attestation an admission used.
- **Names on changes.** The control plane records each policy publish
  and rollback with the operator who made it.

Audit checkpoints are not yet anchored to an outside timestamp authority
(RFC 3161); that is planned for v0.0.38.

## Pseudonymisation and minimisation

What the audit log writes, from the repository's DPIA template:

| Data | As written | Personal data? |
| :-- | :-- | :-- |
| Caller's IP address | HMAC-SHA-256 pseudonym under the operator's key | Pseudonymised |
| Caller's certificate | Pseudonym of its SHA-256 | Pseudonymised |
| OAuth client (`client_id`) | As the token names it | Rarely; it names software |
| Approver or operator (`actor`) | The ID token's `sub` | Yes, an identifier |
| Host, path, method, `User-Agent`, MCP session id | As sent; no query string | Possibly, if a path or agent string names a person |
| Tool arguments, request and response bodies | SHA-256 digests only | No content is kept |
| Status, timings, risk score and signals, decision | As computed | No |

- **Raw addresses** are kept only when `raw_days` is set (1 to 30), in a
  sidecar file pruned daily. By default none are kept.
- **Re-identification** is possible only with the pseudonym key, and only
  for a value you already know: pseudonyms are keyed hashes, not
  encryption.
- **Access.** The log file is created owner-only; the pseudonym key and
  the signing key are separate files.
- **Retention.** The audit log has no built-in expiry, so rotate files by
  policy.

## Signed call receipts

With `receipts = true`, every answer carries a signed `tw-receipt`
naming the request, caller, calls, decision and status.
`tunnelward receipt verify` checks it offline. Signing one takes 90 to
100 µs and adds a 5 KB header, which is why receipts are off by default.
See [benchmarks](/benchmarks/).

## OCSF export to a SIEM

- `tunnelward audit export` writes each entry as an OCSF 1.3.0 event.
- `[audit.export]` sends each entry, as its OCSF event, live to syslog
  (RFC 5424 over TLS, octet-counted) and to OTLP logs. A bounded queue
  drops and counts rather than slow the log, which stays the record.
- A connector registration maps to an OCSF Authentication event (class
  3002).
- The export carries the same fields as the log, pseudonyms included.
  Retention at the SIEM is the SIEM's.

## Data protection impact assessment

[`docs/DPIA.md`](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/DPIA.md)
is a template for the data protection impact assessment (GDPR Article
35) an organisation runs before it puts Tunnelward in front of tools
that AI agents call. The facts about what Tunnelward records come from
the code and its ADRs; everything marked **[controller]** is for the
organisation to decide and fill in. It is a template, not legal advice.

One point it calls out: approval of high-impact calls (`[approval]`)
keeps the call waiting for approval, **with its arguments in full** so
the approver can read them, in the shared state for `ttl_secs` (600 s by
default). Arguments to a high-impact tool often hold personal data.

## Compliance mapping

[`docs/compliance/MAPPING.md`](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/compliance/MAPPING.md)
(version 1, for Tunnelward 0.0.24) maps Tunnelward's controls, with the
evidence for each, to four frameworks: Regulation (EU) 2022/2554 (DORA)
at article level, ISO/IEC 27001:2022 Annex A, NIST SP 800-53 Rev. 5, and
the AICPA 2017 Trust Services Criteria used for SOC 2. A reviewed
version 2 is planned.

| Tunnelward control | DORA | ISO/IEC 27001:2022 | NIST SP 800-53 r5 | SOC 2 |
| :--- | :--- | :--- | :--- | :--- |
| No inbound port | Art. 9 | 8.20, 8.21, 8.22 | SC-7, AC-17 | CC6.6 |
| Connector identity | Art. 9 | 5.16, 5.17, 8.5 | IA-3, IA-5, IA-9 | CC6.1 |
| Route ownership | Art. 9 | 5.15, 8.3 | AC-3, AC-4 | CC6.1 |
| Short-lived credentials and enrolment | Art. 9 | 5.17, 5.18 | IA-5 | CC6.2, CC6.3 |
| Agent authentication | Art. 9 | 5.17, 8.5 | IA-8, IA-9, SC-23 | CC6.1 |
| Per-tool policy | Art. 9 | 5.15, 5.18, 8.3 | AC-3, AC-6 | CC6.1, CC6.3 |
| Approval of high-impact calls | Art. 9 | 5.15, 8.2 | AC-3(2) | CC6.1 |
| Idempotency keys on high-impact tools | Art. 9 | 8.26 | none | CC8.1 |
| Encryption in transit | Art. 9 | 8.24 | SC-8, SC-12, SC-13 | CC6.7 |
| Gateway-blind mode (experimental) | Art. 9 | 8.24, 8.12 | SC-8 | CC6.7 |
| Tamper-evident audit log | Art. 10, Art. 17 | 8.15, 5.28 | AU-2, AU-3, AU-9, AU-10, AU-12 | CC7.2 |
| Monitoring and alerting | Art. 10 | 8.16 | SI-4, AU-6 | CC7.2, CC7.3 |
| Admission by attestation | Art. 28 | 5.19, 5.21, 8.29 | SR-4, SI-7 | CC7.1, CC9.2 |
| Tool-list guard | Art. 9 | 8.26, 8.32 | SI-7, CM-3 | CC7.1, CC8.1 |
| Resource limits | Art. 9 | 8.6 | SC-5 | A1.1 |
| Graceful operation | Art. 11 | 8.14 | CP-10, SC-5 | A1.2 |
| Privacy by design | Art. 9 | 5.34, 8.11 | AU-3 | P4.1 |
| Supply chain of Tunnelward itself | Art. 28 | 5.21, 8.8, 8.25, 8.28 | SR-3, SR-4, SR-11, SA-11, CM-14 | CC7.1, CC8.1 |
| Cryptographic inventory | Art. 8 | 5.9, 8.24 | CM-8, SC-13 | CC6.1 |

The evidence column, naming the ADR and test behind each control, is in
the mapping itself.

### What the deployer provides

The controls assume the deployment does its part. Among others:

- Keys and certificates kept on protected hosts (or an HSM), and rotated.
- The OAuth issuer, its users and their scopes managed (joiners, movers,
  leavers).
- The audit log retained, backed up and reviewed, and its public key
  kept where an investigator can trust it.
- Policy and route owners reviewed, and changes to them approved.
- The gateway's availability: redundancy, DDoS protection, monitoring.
- Incident response, for which the audit log and receipts are evidence.

### Known gaps

No certificate revocation lists or OCSP (short-lived SVIDs instead);
audit checkpoints not yet anchored to an outside timestamp authority; no
checks yet on tool metadata or results beyond the tool-list guard; no
delegated (on-behalf-of) identity yet. Each is on the
[roadmap](/roadmap/).

## Cryptographic inventory

`tunnelward crypto report` lists each connector connection's TLS
version, key exchange, cipher suite and certificate key, and counts the
hybrid post-quantum ones.

## SBOM and provenance

Each GitHub Release carries checksums, a CycloneDX SBOM and SLSA build
provenance, and the container image carries the crate SBOM as a signed
attestation. See [security](/security/) for how to verify them.
