---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Examples: tunnels, identity, policy, audit | Tunnelward"
description: "Task-by-task Tunnelward examples from the user manual: a first tunnel, connector identity, route owners, attestation, tool policy tests, audit and receipts."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "examples"
breadcrumb: true
permalink: "https://tunnelward.com/examples/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Examples"
headline: "Examples"
lead: "Common tasks, each taken from the Tunnelward user manual: the commands and files to run them."
---

## A first tunnel

```bash
python3 -m http.server 8080 &              # any local HTTP service
tunnelward dev --to http://127.0.0.1:8080  # gateway and connector, one process
curl http://127.0.0.1:8000/                # a request through the tunnel
```

Flags worth adding to `tunnelward dev`:

- `--route mcp/echo` claims one route instead of every path (`*`).
- `--admin 127.0.0.1:9000` serves the admin API: try
  `curl 127.0.0.1:9000/inventory`.
- `--audit audit.key` writes an audit log beside the key, with receipts
  (make the key with `tunnelward audit keygen --out audit.key`).

## Run a gateway and a connector from their files

```bash
tunnelward config check tunnelward.toml   # every problem, or "ok"
tunnelward gateway --config tunnelward.toml
```

```bash
tunnelward config check connector.toml
tunnelward connector --config connector.toml
```

On Kubernetes, the Helm chart writes `[listen]`, `[tls]`, `[ingress]`
and `[admin]` from its values and appends the rest of the file from
`config`:

```bash
helm install tunnelward oci://ghcr.io/sebastienrousseau/charts/tunnelward \
  --set tls.connectorsSecret=gateway-tls --set admin.tokenSecret.name=gateway-admin
```

## Give a connector an identity without SPIRE

A connector needs an X.509-SVID. With neither SPIRE nor certificate
files, it can enrol with the gateway's own CA. Once, on the gateway:

```bash
tunnelward enrol ca --cert enrol-ca.crt --key enrol-ca.key
```

Add `[enrolment]` to the gateway's file. Then, for each connector:

```bash
tunnelward enrol token --config tunnelward.toml \
  --spiffe-id spiffe://example.org/ns/prod/sa/payments
```

The token is single-use and expires (an hour by default). Give it to the
connector as `[identity.enrol] token_file`, or in
`TUNNELWARD_ENROL_TOKEN`. The connector makes its own key, enrols, and
renews its SVID before it expires. `tunnelward enrol revoke --config <gateway file> --spiffe-id <id>`
stops renewals; the SVID lapses within one lifetime.

## Pin a route to one identity

Without owners, a route belongs to whichever identity claims it first.
Pin it in the gateway's file:

```toml
[[connectors.owners]]
route = "mcp/payments"
identities = ["spiffe://example.org/ns/prod/sa/payments"]
```

## Admit only tested servers

With `[attestation]` on the gateway, a route admits only connectors that
send a passmcp statement signed by a key you trust. Check a statement
offline against the gateway's rule for a route:

```bash
tunnelward attest verify --config tunnelward.toml --route mcp/payments passmcp.bundle.json
```

## Test a tool policy before deploying it

Write the calls you expect, and the decision for each:

```toml
# cases.toml
[[case]]
name = "claude may read balances"
agent = "claude"
path = "/mcp/payments"
method = "tools/call"
tool = "read_balance"
evidence = "network"
expect = "allow"

[[case]]
name = "nobody transfers without cryptographic evidence"
path = "/mcp/payments"
method = "tools/call"
tool = "transfer"
evidence = "network"
expect = "deny"
```

```bash
tunnelward policy test --policy policy.toml cases.toml
```

It fails on any decision that is not the one expected, so it can run in
CI beside the policy.

## Turn on the audit log and check it

```bash
tunnelward audit keygen --out audit.key   # audit.key, audit.key.pub, audit.key.pseudonym
```

```toml
[audit]
path = "audit.jsonl"
key = "audit.key"
checkpoint_every = 1000   # a signed checkpoint after this many lines
checkpoint_secs = 60      # or after this long
receipts = false          # true: a signed receipt on every answer
```

Check the chain, the order and every checkpoint's signature:

```bash
tunnelward audit verify --key audit.key.pub audit.jsonl
```

After a key rotation, pass both public keys, comma-separated.

## Check a call receipt

With `receipts = true`, every answer carries a `tw-receipt` that anyone
can check without the log:

```bash
tunnelward receipt verify --key audit.key.pub <receipt>
```

## Send the log to a SIEM

```bash
tunnelward audit export audit.jsonl
```

This writes the entries as OCSF 1.3.0 events. `[audit.export]` sends
them live as they are written: over TLS, or in the clear only to loopback.

## Find out why something failed

```bash
tunnelward config check <file>        # every problem in the file
tunnelward doctor --config <file>     # the machine, the file, its listeners
curl -H "Authorization: Bearer $TUNNELWARD_ADMIN_TOKEN" \
  http://127.0.0.1:9090/inventory?redaction=internal
```

Every refusal carries a stable error id; see the
[documentation](/documentation/) for the scheme.

## Take a host out of service

To patch the host of some connectors without failing requests, turn
them dark through the admin API (`POST /dark?peer=<ip>&on=true`), wait
for their requests to finish, stop them, then turn the peer back
(`on=false`) once they are replaced. Or drain them directly
(`POST /drain?peer=<ip>`).

More, by task, in the
[user manual](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/manual/README.md).
