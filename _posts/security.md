---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Security: threat model and supply chain | Tunnelward"
description: "Tunnelward's security measures, each with what enforces it: TLS 1.3 only, hybrid post-quantum key exchange, no unsafe code, fuzzing and signed releases."
author: "Sebastien Rousseau"
date: "2026-12-08"
language: "en-GB"
layout: "page"
og_card: "security"
breadcrumb: true
permalink: "https://tunnelward.com/security/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Security"
headline: "Security"
lead: "What Tunnelward guarantees, the check that enforces each guarantee, and how to report a vulnerability."
---

Tunnelward is a gateway and connector that carry AI-agent traffic into
private networks, so a flaw in it can expose the services behind it. The
security policy covers every published crate, the `tunnelward` binary,
the container image and the Helm chart.

Tunnelward is pre-0.1.0 and its README says not to use it in production
yet. See [the roadmap](/roadmap/) for what is still to come.

## What does Tunnelward guarantee?

Each item names what enforces it, where a check in the repository does.

- **TLS 1.3 only, hybrid post-quantum key exchange first.**
  `tunnelward-crypto` builds every TLS configuration, and TLS 1.2 is not
  compiled in. The handshake tests assert that `X25519MLKEM768` is
  negotiated, that `HybridOnly` refuses a classical-only peer, and that
  mutual TLS rejects a missing or foreign client certificate
  (`crates/tw-crypto/tests/handshake.rs`).
- **No `unsafe` code in Tunnelward crates.** `unsafe_code = "forbid"` in
  the workspace lints applies to every published crate. The unpublished
  benchmark crate has one file of unsafe code, a counting allocator for
  the memory benchmarks; `scripts/unsafe-boundary.sh` fails CI if unsafe
  code appears anywhere else or a crate stops taking the workspace's
  lints.
- **No panicking shortcuts outside tests.** `unwrap_used`, `expect_used`
  and `panic` are denied in the workspace's clippy lints.
- **A connector is admitted only through a bounded handshake.** The
  gateway closes a connection that does not negotiate ALPN `tw/1`,
  refuses a frame whose length prefix is over the limit before reading
  its body, answers an invalid frame with `Reject`, and drops a
  connection that sends nothing within the registration timeout
  (`crates/tw-gateway/tests/tunnel.rs`).
- **A connector is who its certificate says.** A connector registers as
  the SPIFFE ID in its X.509-SVID and no other, and a route belongs to one
  identity: another identity's claim is refused (`TW-R003` and `TW-R004`).
- **A client cannot choose its own address.** The ingress believes
  `Forwarded`, `X-Forwarded-For` and PROXY headers only from configured
  trusted proxies, removes whatever forwarding headers a client sent, and
  states the resolved client once. The PROXY protocol parser is fuzzed.
- **The audit log shows tampering.** Each line names the hash of the one
  before, signed checkpoints vouch for every line before them, and
  `tunnelward audit verify` names the first line that fails. The log never
  holds a raw client address, argument or query string
  (`crates/tw-gateway/tests/audit.rs`). See [compliance](/compliance/).

### Where post-quantum protection stops

- Classical fallback is on by default: key exchange offers
  `X25519MLKEM768` first, then X25519 and secp256r1. `HybridOnly` removes
  the fallback.
- Certificates are classical (ECDSA P-256, as SPIRE issues).
  Post-quantum signatures cover only what Tunnelward signs itself.

## How is it tested?

- **Fuzzing.** The register-frame decoder, the only parser that sees
  bytes before a connector's identity is known, is fuzzed for 60 s per
  pull request and 30 minutes weekly, property-tested, and run under Miri.
  Seven cargo-fuzz targets cover the frame decoder, PROXY protocol, MCP
  envelope, SVID reader, signing-request reader, certificate readers and
  gateway-blind mode's open.
- **Proofs.** Kani 0.68.0 runs two proofs that frame length checks and
  framing in `tw-proto` never panic or over-read.
- **Known-answer and vector tests.** The HPKE key schedule is checked
  against RFC 9180 test vectors; X-Wing against the
  draft-connolly-cfrg-xwing-kem-11 known answers; ML-DSA-65, the
  post-quantum half of composite signatures, against NIST ACVP vectors.
- **Differential testing.** aws-lc-rs's ML-KEM-768 is checked against
  kyberlib, an independent implementation: 2,000 round trips each way and
  500 tampered ciphertexts.
- **Code scanning.** CodeQL scans the Rust code and the workflows on
  pushes and pull requests to `main` and weekly, and a release is held
  until its alerts are closed. OpenSSF Scorecard scores the repository's
  supply-chain practices.

## How is the supply chain controlled?

- **Dependencies are checked for advisories, licences and sources** by
  `cargo deny` (`deny.toml`) and for provenance by `cargo vet`
  (`supply-chain/`), both run by `cargo xtask ci` on every pull request.
  `cargo deny` refuses yanked crates and unknown registries and git
  sources.
- **`cargo vet` imports audits** from Mozilla, Google, Bytecode Alliance,
  ISRG, Embark Studios, Fermyon and Zcash. Anything else needs a trusted
  publisher, a recorded maintainer decision, or an exemption with a note
  saying why, and `scripts/vet.sh` stops the number of exemptions growing.
- **No new third-party dependency** without the maintainer's approval of
  that named dependency. `.dependency-baseline` lists every third-party
  crate in `Cargo.lock` and may only shrink.
- **GitHub Actions are pinned to commit SHAs**, and Dependabot watches
  Cargo and Actions.
- **Every file's licence is machine-readable**, checked by `reuse lint`.
- **Commits are signed and carry a DCO sign-off**, by the project's policy
  (SECURITY.md); no check in the repository enforces it.
- **OpenVEX statements** say, for every advisory the project has dealt
  with, whether a release is affected. The gate refuses an advisory the
  CHANGELOG names without a statement, and a `cargo deny` ignore without
  a written `not_affected` reason (`scripts/vex-check.sh`).

## Verifying a release

A release runs when the maintainer pushes a signed tag. Each release
carries:

- `tunnelward` built for five targets;
- `SHA256SUMS`, signed with cosign;
- a CycloneDX SBOM;
- SLSA build provenance, also attached to the release as
  `tunnelward-<version>.intoto.jsonl`, so an asset can be checked offline;
- an OpenVEX document, `tunnelward-<version>.openvex.json`, for the
  crate and the container image;
- a multi-arch distroless container image on GHCR, signed with cosign,
  with the crate SBOM attested to it.

The Helm chart is published as a signed OCI chart. The release workflow
publishes the crates to crates.io through trusted publishing (OIDC, no
stored token) once that is enabled for the repository.

### Verify it yourself

```bash
# A binary, built and attested in the isolated build workflow
gh attestation verify tunnelward-<version>-<target>.tar.gz \
  --owner sebastienrousseau \
  --signer-workflow sebastienrousseau/tunnelward/.github/workflows/build.yml

# Any other asset, against GitHub's attestation store
gh attestation verify --owner sebastienrousseau <file>

# The same asset, offline from the attached provenance
gh attestation verify <file> --owner sebastienrousseau \
  --bundle tunnelward-<version>.intoto.jsonl

# The checksums
cosign verify-blob SHA256SUMS --bundle SHA256SUMS.sigstore.json \
  --certificate-identity-regexp '^https://github\.com/sebastienrousseau/tunnelward/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com

# The tag, against the published signing keys (from a clone)
git -c gpg.ssh.allowedSignersFile=docs/security/allowed_signers \
  verify-tag v<version>

# The container image
cosign verify ghcr.io/sebastienrousseau/tunnelward:<version> \
  --certificate-identity-regexp '^https://github\.com/sebastienrousseau/tunnelward/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
```

The release build maps the builder's paths to fixed names
(`scripts/release-build.sh`), so two builders give the same binary, and
a second builder rebuilds the Linux binary before each release is
published. Reports go through the
[security policy](https://github.com/sebastienrousseau/tunnelward/blob/main/SECURITY.md),
whose contacts are also in [security.txt](/.well-known/security.txt).
From 0.0.29 the binaries are built and attested in a reusable workflow
that the release workflow calls and cannot change (SLSA Build Level 3),
so `--signer-workflow` proves a binary came from it.

## What does Tunnelward defend against?

The [threat model](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/security/THREAT-MODEL.md)
lists what Tunnelward protects, from whom, and which control answers
each threat. A control is listed as built only when code and a test
enforce it, with the test named; anything else is planned, with the
release it is planned for.

**Adversaries:** a malicious or injected agent; a rogue connector with a
valid certificate for some identity; a malicious or compromised MCP
server behind a legitimate connector; a network attacker on any hop,
including one recording traffic to decrypt later with a quantum
computer; and, for gateway-blind routes only, a curious or compromised
gateway operator.

**Out of scope:** a compromised host running the connector or gateway,
the model's own behaviour, and the target service's own logic.

| Threat | Status |
| :--- | :--- |
| Spoofing a connector | Built |
| Admitting an untested server | Built |
| Rug pull (a reviewed tool comes back rewritten) | Built |
| Tool poisoning | Policy and approval built; metadata checks planned (v0.0.33) |
| Tool squatting and shadowing | Ownership built; name checks planned (v0.0.33) |
| Injection through results | Planned (v0.0.34) |
| Tampering in transit | Built |
| Tampering by a compromised gateway | Blind mode built (experimental); signed answers planned (v0.0.38) |
| Repudiation | Built |
| Harvest now, decrypt later | Built |
| Disclosure to the gateway operator | Built, experimental |
| Disclosure through the admin API | Built |
| Spoofing an agent | Built |
| Choosing one's own address | Built |
| Token replay | Built |
| Elevation of privilege | Built |
| Delegation confusion | Subject and client built; delegation planned (v0.0.35) |
| Abuse through allowed tools | Built |
| Credential exposure | Forwarding rule built; injection planned (v0.0.36) |
| Denial of service | Built; per-identity limits planned (v0.0.35) |
| A stolen connector key | Built |

### Known gaps

- No certificate revocation lists or OCSP: a stolen SVID stays valid
  until it expires (at most one lifetime). SVIDs are short-lived, 3,600 s
  by default.
- passmcp statements name the server, not its tools, so an attestation
  cannot pin the tool set yet (planned, v0.0.37).
- Audit checkpoints are signed but not anchored to an outside timestamp
  authority (RFC 3161, planned, v0.0.38).
- No formal model of the register handshake or gateway-blind mode.
- Gateway-blind mode is experimental. Its HPKE and X-Wing code is
  written in this repository over aws-lc-rs primitives, and is the only
  protocol construction in the project not taken from an audited library.

## Has it been reviewed?

[REVIEW-SCOPE.md](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/security/REVIEW-SCOPE.md)
is the brief for the first external review of Tunnelward. It covers
three crates, `tunnelward-crypto`, `tunnelward-identity` and
`tunnelward-proto`, and asks reviewers to look first at the in-house
HPKE and X-Wing, then at the enrolment CA's pre-authentication parsing.

## How do I report a vulnerability?

Report security issues through GitHub's private vulnerability reporting
on the repository:
[report a vulnerability](https://github.com/sebastienrousseau/tunnelward/security).
Do not open a public issue.

- You will receive an acknowledgement within **72 hours**.
- A confirmed vulnerability is fixed and released within **90 days** of
  the report, or sooner when a fix is straightforward. If the window
  cannot be met, you will be told why and given a revised date.
- Only the latest release is supported. A security fix ships as the next
  release, never as a backport. From 0.1.0, long-term support lines also
  get security fixes for 12 months.

The full policy is in
[SECURITY.md](https://github.com/sebastienrousseau/tunnelward/blob/main/SECURITY.md).
