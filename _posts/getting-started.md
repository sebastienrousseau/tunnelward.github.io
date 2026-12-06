---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Getting started: install and run a tunnel | Tunnelward"
description: "Install Tunnelward with cargo, a release binary, the container image or the Helm chart, then put a tunnel in front of a local service with tunnelward dev."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "getting-started"
breadcrumb: true
permalink: "https://tunnelward.com/getting-started/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Getting started"
headline: "Getting started"
lead: "Install the tunnelward binary and run a gateway and a connector in front of a local service, in one process."
---

> **Before you start.** Tunnelward is pre-0.1.0 and not for production
> yet: timestamp-anchored audit checkpoints are still to come, and
> attestations are trusted by key only, not through keyless Sigstore.
> Any release may change any API, wire format or CLI output.

## How do I install it?

From crates.io (Rust 1.89 or newer):

```bash
cargo install --locked tunnelward
```

Or pick another route:

- **Release binaries.** Pre-built binaries for Linux (static musl,
  x86_64 and aarch64), macOS and Windows are on each
  [GitHub Release](https://github.com/sebastienrousseau/tunnelward/releases),
  with `SHA256SUMS`, its Sigstore bundle, an SBOM and SLSA provenance.
- **Container image.** `ghcr.io/sebastienrousseau/tunnelward`, signed
  with cosign, its crate SBOM attested.
- **Kubernetes.** The Helm chart at
  `oci://ghcr.io/sebastienrousseau/charts/tunnelward`.

## How do I check what I downloaded?

For a release binary, check the checksums and provenance before running
it:

```bash
cosign verify-blob SHA256SUMS --bundle SHA256SUMS.sigstore.json \
  --certificate-identity-regexp '^https://github\.com/sebastienrousseau/tunnelward/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
sha256sum --check --ignore-missing SHA256SUMS
gh attestation verify tunnelward-<version>-<target>.tar.gz --owner sebastienrousseau   # .zip on Windows
```

Then `tunnelward doctor` checks the machine: that the clock is sane and
that `X25519MLKEM768` is offered first, and, given `--config`, the file
and whether its listeners are free.

## How do I put a tunnel in front of a service?

```bash
python3 -m http.server 8080 &              # any local HTTP service
tunnelward dev --to http://127.0.0.1:8080  # gateway and connector, one process
curl http://127.0.0.1:8000/                # an agent's request, through the tunnel
```

`tunnelward dev` runs a gateway and a connector together, with
throwaway certificates made at startup, and every listener stays on
loopback. The connector still dials the gateway over mutual TLS with
post-quantum key exchange, as a real deployment does.

Useful flags:

- `--route mcp/echo` claims one route instead of every path (`*`).
- `--admin 127.0.0.1:9000` serves the admin API: try
  `curl 127.0.0.1:9000/inventory`, or `/metrics`.
- `--audit audit.key` writes an audit log beside the key, with receipts.
  Make the key first with `tunnelward audit keygen --out audit.key`.

## How do I move to a real deployment?

For a real deployment, the gateway and each connector run from their
own TOML files. Check a file before you use it:

```bash
tunnelward config check tunnelward.toml   # every problem, or "ok"
tunnelward gateway --config tunnelward.toml
```

```bash
tunnelward config check connector.toml
tunnelward connector --config connector.toml
```

Next: the [documentation](/documentation/) for every command and
configuration section, the [examples](/examples/) for common tasks, or
[how it works](/architecture/).
