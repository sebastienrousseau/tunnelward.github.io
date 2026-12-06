---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Documentation: CLI, configuration, admin API | Tunnelward"
description: "Tunnelward reference: every CLI command, the gateway, connector and control plane configuration sections, the admin API, error ids, and the user manual."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
toc: true
og_card: "documentation"
breadcrumb: true
permalink: "https://tunnelward.com/documentation/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Docs"
headline: "Documentation"
lead: "Every command, every configuration section and every error id, with links to the manual chapter and source file that document each."
---

Tunnelward lets a service behind a firewall dial out to a gateway, prove
what it is, and serve AI agents with no inbound port. This page is the
map: it lists what exists and links to where each part is documented in
full.

Each configuration key is documented once, at the top of the source
file that reads it, so the manual and the code cannot disagree. The
tables below link to those files.

New to Tunnelward? Start with [getting started](/getting-started/) and
[how it works](/architecture/).

## User manual

The manual is organised by task:

1. [Concepts](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/01-concepts.md): gateway, connector, routes, identity.
2. [Install and a first tunnel](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/02-first-tunnel.md).
3. [Running a gateway](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/03-gateway.md).
4. [Connectors and their identity](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/04-connectors.md).
5. [Agents, tool policy and approval](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/05-agents-and-policy.md).
6. [The audit log and evidence](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/06-audit.md).
7. [Operations](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/07-operations.md): drain, dark mode, reloads, metrics, upgrades.
8. [Troubleshooting](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/08-troubleshooting.md).

Migration guides: [from Cranker](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/migration/from-cranker.md)
and [from Cloudflare Tunnel](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/migration/from-cloudflare-tunnel.md).

## Command-line reference

`tunnelward --help` prints every command; `tunnelward --version` (or
`-V`) prints the version. A usage error exits with code 2.

| Command | What it does |
| :--- | :--- |
| `dev --to <http://host:port> [--listen <addr>] [--route <route>] [--admin <addr>] [--audit <key>]` | Run a gateway and a connector in front of a local service. Defaults: `--listen 127.0.0.1:8000`, `--route *`. `--audit` logs to `audit.jsonl` beside the key, with receipts |
| `gateway --config <file>` | Run a gateway from its TOML file |
| `connector --config <file>` | Run a connector in front of a local service, from its TOML file |
| `config check <file>` | Check a gateway's or a connector's file and list every problem |
| `doctor [--config <file>]` | Check this machine and, given a file, its configuration |
| `operator [--namespace <ns>] [--server <url> --token-file <f> --ca <f>]` | Keep `TunnelwardGateway` resources running in Kubernetes (alpha; in a pod it uses its service account) |
| `blind keygen --out <file>` | Make a connector's gateway-blind key (experimental); the public key goes to `<file>.pub` |
| `crypto report --admin <addr>` | List each connector connection's TLS version, key exchange, cipher suite and key, from a gateway's admin API (token from `TUNNELWARD_ADMIN_TOKEN`) |
| `providers keygen --out <file>` | Make a composite ML-DSA-65 + Ed25519 key for signing provider snapshots |
| `providers build --out <file> [--version <n>]` | Fetch providers' published egress ranges into a snapshot |
| `providers sign --key <file> <snapshot>` | Sign a snapshot; writes `<snapshot>.sig` |
| `enrol ca --cert <file> --key <file> [--name <cn>] [--days <n>]` | Make the CA a gateway issues connector SVIDs from (defaults: `--name "Tunnelward enrolment CA"`, `--days 3650`) |
| `enrol token --config <gateway file> --spiffe-id <id> [--ttl-secs <n>]` | Print a one-time token that enrols `<id>` (default 3600 s) |
| `enrol revoke --config <gateway file> --spiffe-id <id>` | Stop `<id>`'s renewals; its SVID lapses when it expires |
| `policy test --policy <file> <cases>` | Run the calls in `<cases>` against a tool policy; fail on any decision that is not the one expected |
| `audit keygen --out <file>` | Make the audit log's signing key (`<file>.pub`) and pseudonym key (`<file>.pseudonym`) |
| `audit verify --key <file.pub>[,<file.pub>...] <log>` | Check an audit log offline: chain, order and checkpoints |
| `audit export <log>` | Write the log's entries as OCSF 1.3.0 events (JSON Lines) |
| `receipt verify --key <file.pub> <receipt \| file \| ->` | Check a `tw-receipt` offline and print what it says |
| `attest verify (--key <file.pub>[,...] \| --config <gateway file> --route <route>) <bundle>` | Check a passmcp attestation offline: its signature, or the gateway's admission decision for the route |
| `conformance --gateway <host:port> --server-name <name> --ca <file> --cert <file> --key <file> [--route <route>] [--timeout-secs <n>] [--format text\|json]` | Run the conformance kit (alpha) against a gateway as a connector; fail unless every check passes |
| `control --config <file>` | Run the control plane (alpha): operators publish tool policies with OIDC tokens, gateways with `[control]` pull them signed |
| `control keygen --out <file>` | Make the key that signs policy bundles; gateways trust `<file>.pub` |

## Gateway configuration

`tunnelward gateway --config tunnelward.toml` reads one TOML file. Its
format, every key with its default, is at the top of
[`config.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/config.rs).
A gateway needs `[listen]` and `[tls]`; every other section, `[ingress]`,
`[connectors]` and `[admin]` included, has defaults.

| Section | What it sets | Documented in |
| :--- | :--- | :--- |
| `[listen]` | `connectors`, `ingress`, optional `admin`, and `drain_secs` (how long requests get to finish on SIGTERM or SIGINT) | [`config.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/config.rs) |
| `[tls]` | The connector listener's certificate and key, `client_ca` (the roots connector SVIDs chain to), and `reload_secs` | `config.rs` |
| `[ingress]`, `[[ingress.cors]]` | The agents' TLS certificate (plain HTTP without one), `client_certificates`, `trusted_proxies`, `proxy_protocol`, and CORS rules per path | `config.rs` |
| `[connectors]`, `[[connectors.owners]]` | Source addresses connectors may dial from (`allow`), `lease_secs`, and route owners | `config.rs` |
| `[admin]` | `token_env`, the variable holding the admin token, required unless the admin listener is on loopback | `config.rs` |
| `[agents]`, `[[agents.issuers]]`, `[[agents.paths]]` | OAuth bearer tokens agents must present; per path, `sender_constrained` and `single_use` | [`agents.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/agents.rs) |
| `[providers]`, `[[providers.signers]]` | The signed provider snapshot requests are tagged with, and the agents whose Web Bot Auth signatures are verified | [`providers.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/providers.rs), [`signers.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/signers.rs) |
| `[enrolment]` | The enrolment CA, the token store and `svid_ttl_secs` | [`enrol.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/enrol.rs) |
| `[state]` | A Redis-protocol store several gateways share for replay, idempotency and rate checks | [`state.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/state.rs) |
| `[policy]` | `file`, the tool policy, read again when it changes | [`policy.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/policy.rs) |
| `[control]` | Pull the policy from the control plane instead of `[policy]` | [`control/pull.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/control/pull.rs) |
| `[approval]` | A person approves each high-impact call; needs `[agents]` | [`approval.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/approval.rs) |
| `[audit]` | The audit log: path, key, checkpoints, `raw_days` and `receipts` | [`audit.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/audit.rs) |
| `[audit.export]`, `.syslog`, `.otlp` | Each audit entry as an OCSF event to a SIEM over syslog, OTLP logs, or both | [`export.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/export.rs) |
| `[attestation]`, `[[attestation.routes]]` | Trusted signing keys, the revocation file, and routes that admit only attested connectors | [`attest.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/attest.rs) |
| `[risk]` | The risk score's windows, limits, weights and canaries | [`observe.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/observe.rs) |
| `[telemetry]` | OTLP spans to a collector | `observe.rs` |

On Kubernetes, the Helm chart writes `[listen]`, `[tls]`, `[ingress]`
and `[admin]` from its values and appends the rest from `config`;
[`values.yaml`](https://github.com/sebastienrousseau/tunnelward/blob/main/deploy/helm/tunnelward/values.yaml)
documents each value.

## Tool policy file

`[policy] file` names a separate TOML file, documented at the top of
[`policy.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/policy.rs):
`default` (`deny` or `allow`), `baseline`, `high_impact` tools, `shadow`
paths, and `[[rules]]` that permit or forbid by `agents`, `providers`,
`paths`, `methods`, `tools`, `evidence`, `risk` and `mismatch`. Forbid
wins over permit.

## Connector configuration

`tunnelward connector --config connector.toml` reads its own file,
documented at the top of
[`connector.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/connector.rs).

| Section | What it sets | Documented in |
| :--- | :--- | :--- |
| `[gateway]` | The gateway's `address` (looked up again every minute), `server_name` and `ca` | `connector.rs` |
| `[identity]`, `[identity.enrol]` | `spiffe_id`, and where the SVID comes from: `cert` and `key` files, `workload_api`, or enrolment with the gateway | `connector.rs` |
| `[register]` | The `routes` and `domains` it claims, `capacity`, and an optional passmcp `attestation` | `connector.rs` |
| `[register.describe]` | Report the MCP server and guard its tools; `on_change = "block"` or `"reregister"` | `connector.rs` |
| `[target]` | `url` (HTTP or `unix:`), or `stdio` with `env`, `max_sessions` and `idle_secs` | [`backend.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/backend.rs) |
| `[blind]` | Gateway-blind mode (experimental; needs `experimental = true`) | [`blind.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/blind.rs) |

## Control plane configuration

`tunnelward control --config control.toml` (alpha) reads the file
documented at the top of
[`control/file.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/control/file.rs):
`[listen]` (`api` for operators, `fleet` for gateways), `[tls]`,
`[operators]`, `[roles]`, `[store]`, and an optional `[audit]`.
Operators use the API in
[`control/api.rs`](https://github.com/sebastienrousseau/tunnelward/blob/main/crates/tw-cli/src/control/api.rs).

## Admin API

On `[listen] admin`, with `Authorization: Bearer <token>` unless it is on
loopback:

| Request | Answer |
| :--- | :--- |
| `GET /healthz` | 200 while the process runs |
| `GET /readyz` | 200 once connectors can register, else 503 |
| `GET /inventory` | Connectors, routes and counters as JSON; `?redaction=internal` shows addresses |
| `GET /metrics` | The same counters for Prometheus |
| `POST /drain?connector=<hex>` (or `route=`, `peer=`) | Drains the matching connections; `&deadline_ms=` cuts what is still running after it |
| `POST /dark?peer=<ip>&on=true` (or `connector=`, `route=`) | The matching connections stay connected but get no new requests |
| `GET /dark` | What is dark |

[`deploy/grafana/tunnelward.json`](https://github.com/sebastienrousseau/tunnelward/blob/main/deploy/grafana/tunnelward.json)
is a Grafana dashboard for the metrics.

## What reloads without a restart

- TLS certificates and keys (`[tls]`, `[ingress]`), every `reload_secs`.
- The policy file (`[policy] file`), when it changes.
- The attestation revocation list (`[attestation] revoked`), when it
  changes; it drains the connections it revokes.
- A connector's SVID files (`[identity] cert`, `key`), and SPIRE's
  rotations.

Most other settings are read at start. Some are re-read on their own
schedule: a connector's `[register] attestation` at every registration,
the provider snapshot every 5 minutes, JWKS from `jwks_uri` every 10
minutes, and newer bundles from `[control]`.

## Error ids

Every error Tunnelward reports has a stable id. An id never changes
meaning; a new error takes a new id. The gateway's ingress puts the id
in a `tw-error` response header and in the body, with a link to the
catalogue.

| Prefix | Raised by | Ids |
| :--- | :--- | :--- |
| `TW-R` | The gateway, refusing a registration (sent to the connector in a `Reject` frame) | `TW-R001` to `TW-R011` |
| `TW-A` | The gateway, admitting a connector connection | `TW-A001` to `TW-A006` |
| `TW-S` | The gateway, sending a request through a connector | `TW-S001` to `TW-S004` |
| `TW-I` | The gateway's agent ingress, refusing a request | `TW-I001` to `TW-I013` |
| `TW-P` | The tool policy, idempotency keys and approvals | `TW-P001` to `TW-P008` |
| `TW-C` | The connector | `TW-C001` to `TW-C009` |

Each id is explained in the
[error catalogue](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/errors.md),
and the [troubleshooting chapter](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/08-troubleshooting.md)
lists the usual cause of the common ones.

## API reference

The Rust API of each published crate is on docs.rs, starting with
[`tunnelward-connector`](https://docs.rs/tunnelward-connector/latest/tunnelward_connector/) and
[`tunnelward-gateway`](https://docs.rs/tunnelward-gateway/latest/tunnelward_gateway/). The
[crates](/library/) page lists them all. Locally,
`cargo doc --workspace --open` builds the whole workspace.

## Design, security and policy

- [Architecture decision records](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/adr/README.md): one file per decision someone will later question.
- [Threat model](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/security/THREAT-MODEL.md) and [external review scope](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/security/REVIEW-SCOPE.md).
- [Data protection impact assessment template](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/DPIA.md), stating what each part records.
- [Compliance mapping](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/compliance/MAPPING.md) to DORA, ISO/IEC 27001:2022, NIST SP 800-53 Rev. 5 and the SOC 2 criteria. It is not a compliance claim and has not been reviewed by an auditor.
- [Policies](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/POLICIES.md), including the minimum Rust version and support.
- [SECURITY.md](https://github.com/sebastienrousseau/tunnelward/blob/main/SECURITY.md) for reporting a vulnerability.

## Stability

Pre-0.1.0, any release may change any API, wire format or CLI output;
the [changelog](/changelog/) says what changed. Each release moves the
patch number by one. The minimum Rust version, now 1.89, may rise in
any release, and the changelog names the reason.
