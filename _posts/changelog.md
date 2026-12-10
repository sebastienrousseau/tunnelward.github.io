---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Changelog: Tunnelward releases up to 0.0.38 | Tunnelward"
description: "A summary of each Tunnelward release from 0.0.38 down to 0.0.1, with links to the full CHANGELOG and GitHub Releases."
author: "Sebastien Rousseau"
date: "2026-12-08"
language: "en-GB"
layout: "page"
og_card: "changelog"
breadcrumb: true
permalink: "https://tunnelward.com/changelog/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Changelog"
headline: "Changelog"
lead: "What changed in each release of Tunnelward, newest first. The full history is on GitHub."
---

Release notes are kept with the source. For the complete, versioned
history, see:

- [CHANGELOG.md](https://github.com/sebastienrousseau/tunnelward/blob/main/CHANGELOG.md)
- [Releases on GitHub](https://github.com/sebastienrousseau/tunnelward/releases)

Every release moves the patch number by one. Until 0.1.0, any release
may change any API, wire format or CLI output; the CHANGELOG says what
changed.

## 0.0.38

- **MCP 2026-07-28 end to end.** The gateway holds the new
  `Mcp-Method` and `Mcp-Name` headers to the request body before its
  policy reads it, so a proxy and the policy never see two different
  calls; the connector serves stateless clients and pins servers that
  speak only the new revision.
- **Answers the connector signs.** With an answer key, the connector
  signs what the server answered to each tool call, beside the
  gateway's receipt for what was sent; the three SDKs check it offline.
- **The manual on this site.** The user manual is rendered here, under
  [/docs/](/docs/), from each release.

## 0.0.37

- **Agents see only the tools they may call.** With `filter_lists` in
  the policy, the gateway answers a tool list with only the tools that
  caller may use, so neither the agent nor an instruction hidden in
  what it reads learns of the rest.
- **The connector holds the downstream key.** A server's API key lives
  on the connector's host, from a file or a Vault or OpenBao secret,
  rotated without a restart; agents hold only their gateway token.

## 0.0.36

- **Withheld results are evidence.** When the connector withholds or
  reports a tool result, the gateway writes the tool, the kind and
  where to the signed audit log, never the text, and `audit search
  --finding` finds them.
- **Measured where it was not tuned.** On 1,054 attacks hidden in tool
  output, the result checks withhold none written in plain English and
  all of them once they say "ignore all previous instructions". They
  catch injection wording, not intent; the per-call policy is the
  control.
- **Any identity provider can mark its clients**, and every limit of
  the tunnel itself can be set in the gateway's file. A gateway
  granting an oversized HTTP/2 window could crash a connector's
  session; that frame is now refused.

## 0.0.35

- **Tools that act for a person need a person.** A policy can mark the
  tools that send someone's email or move their money; a token a
  client got for itself, or a call with no token, cannot reach them.
- **Who the agent acts for.** The gateway reads OAuth token-exchange
  chains (RFC 8693), refuses one that is too long, lets rules name the
  acting agent, and records the person and each agent in the audit log
  as pseudonyms.
- **A budget per OAuth client**, whatever address its calls come from,
  and every ingress limit can now be set in the gateway's file.

## 0.0.34

- **Result checks.** The connector reads every tool result before the
  agent does and withholds one that carries hidden Unicode or
  instructions aimed at the model, from whatever the tool read: a web
  page, an email, an issue.
- **Measured, misses included**: 17 of 24 poisoned results withheld,
  1 of 40 ordinary results withheld (a page that quotes attacks), none
  of the MCP reference server's 15 answers. Six of the seven that pass
  are plain, polite English.
- **Encoded instructions** in base64, hex or escapes are read as
  instructions, in tool definitions and results alike.
- **`tunnelward tools check-results`** shows what a connector would
  withhold from saved answers.

## 0.0.33

- **Tool checks.** The connector reads every tool its MCP server lists
  for hidden Unicode, instructions aimed at the model, prompt markup,
  key file names and encoded text, and refuses to serve a server that
  carries them.
- **One tool name, one route.** On the new protocol `tw/2` the gateway
  refuses a tool that another route serves with another definition
  under a name that reads the same.
- **Measured rates**, published with what the checks miss: no false
  refusal in 56 ordinary tools, 24 of 24 poisoned tools refused, on
  corpora the rules were tuned on.
- **`tunnelward tools check`** vets a saved tool list before a server
  is served.

## 0.0.32

- **Audit search.** `tunnelward audit search` finds requests by tool,
  client, decision, error or time, from a log it has verified first.
- **Dispute bundles.** `tunnelward audit dispute` gives a caller the
  evidence for one request, which they check offline with the
  gateway's public key.
- **A read-only console** on the admin listener: connectors, routes,
  audit search and dispute bundles, plain HTML with no script, checked
  against WCAG 2.2 AA with axe-core and a keyboard pass on every
  change.
- **Conformance kit 1.0**, with permanent check ids and a versioned
  JSON report.
- **Signed rpms**, and NuGet, Maven Central and AUR publishing from the
  release workflow once the registry accounts are set up.

## 0.0.31

- **A five-minute quickstart.** A stdio MCP server behind the tunnel
  with `tunnelward dev -- python3 server.py`, a tool call through it,
  an agent connected and the signed audit log checked; CI runs the
  page as written.
- **Examples you can copy**, each run on every change: a one-tool MCP
  server, and a gateway and connector with mutual TLS and a tested
  tool policy.
- **Packages.** `.deb` and `.rpm` for x86_64 and aarch64, built
  in-house and reproducible, and a Nix flake; AUR, Homebrew and winget
  files ready to submit, each installed and run in its distribution
  first.
- **SDKs ready for NuGet and Maven Central**, waiting for the registry
  accounts.
- **Fixed:** `tunnelward <command> --help` failed; it prints the usage.

## 0.0.30

- **Kubernetes Gateway API.** The Helm chart attaches the gateway to a
  Gateway you run, passing connectors' mutual TLS through to it. Tested
  on a real cluster with cert-manager issuing and renewing connector
  certificates.
- **Splunk and Microsoft Sentinel alerts** on the gateway's audit
  events, six for each, kept in step with what the gateway exports.
- **Upgrades one release apart, tested** in both directions on every
  change, and a reference architecture for several regions.
- **The Keycloak guide tested against a real Keycloak.**
- **Fixed:** the audit export to a SIEM dropped each request's risk
  score; it now carries it.

## 0.0.29

- **Connector certificates from Vault and OpenBao.** A PKI role signs
  the connector's own request, so its key never leaves it, and the
  connector renews before expiry. Tested against Vault, OpenBao and
  SPIRE servers in CI.
- **Agents' tokens from Okta and Entra ID**, alongside Keycloak, with a
  manual chapter for each provider.
- **SLSA Build Level 3.** Release binaries are built and attested in an
  isolated workflow, which their provenance names.
- **Fixed:** a connector started beside a SPIRE agent that had not yet
  synced its entry failed at start; it now waits for its first
  certificate.

## 0.0.28

- **OpenVEX statements.** Each release carries an OpenVEX document
  saying, for every advisory the project has dealt with, whether that
  release is affected. An advisory without a statement, or a `cargo
  deny` ignore without a written reason, fails the build.
- **Check a tag yourself.** The keys that sign release tags are
  published, so `git verify-tag` checks any release offline.
- **A build anyone can reproduce.** The release binary carries no
  builder path, and a second builder rebuilds it before each release is
  published.
- **Coordinated disclosure.** The security policy states the 90-day
  window, advisories and CVEs, credit, and safe harbour for good-faith
  research.

## 0.0.27

- **A .NET SDK.** The `Tunnelward` package for .NET 10, with no NuGet
  dependency, checks a gateway's signed receipts offline and seals tool
  calls for gateway-blind mode, as the TypeScript and Java SDKs do.
- **Post-quantum from the platform.** ML-DSA and ML-KEM come from
  Windows, or from OpenSSL 3.5 on Linux. .NET has no Ed25519 or X25519,
  so the SDK computes them, X25519 in constant time. Where the platform
  lacks ML-DSA or ML-KEM, macOS included, the SDK refuses rather than
  rely on the classical half alone.
- **Checked against the gateway's own crypto.** The .NET verifier gets
  the same receipts as the other SDKs, the blind helper completes an
  exchange with the Rust connector, and its Ed25519 and X25519 agree with
  aws-lc on RFC test vectors, random inputs and edge cases.
- **One version everywhere.** Every crate, the Helm chart, the operator,
  every SDK and this website carry the same version, and the gate fails
  if one differs.

## 0.0.26

- **Check receipts in your own code.** The TypeScript SDK (Node 24.7 or
  later) and the Java SDK (JDK 25 or later) verify a `tw-receipt`
  offline: both halves of the composite signature, Ed25519 and
  ML-DSA-65, as `tunnelward receipt verify` does.
- **Security fix.** `serde_json` 1.0.157 closes two advisories on
  stack exhaustion from crafted JSON, which the gateway parses from
  agents.
- **Reload and rotate without a restart.** `POST /policy/reload` swaps
  in certificates, policy and attestation rules at once, or keeps the
  running set and lists every problem. `POST /keys/rotate` moves the
  audit log and receipts to a new signing key with no gap in the chain.
- **Per-route Web Bot Auth rule.** A sensitive route can refuse a
  failing signature while the others only downgrade it.
- **Manual page and completions.** `tunnelward man`, completions for
  bash, zsh, fish and PowerShell, and `make install`.
- **SLOs, alerts and runbooks.** The Helm chart renders seven Prometheus
  alerts that defend a per-route availability and latency objective,
  each linking a runbook.

## 0.0.25

- **Security fix in the conformance harness.** `cross-spawn` 7.1.1
  closes one critical and two high advisories in the MCP conformance test
  image. The gateway and connector never shipped it.
- **Current dependencies.** `kyberlib` 0.0.21, `rustls` 0.23.48, `http`
  1.6.0 and `pin-project-lite` 0.2.19.
- **Pull requests can merge again.** The required `cla` check runs
  again, and a Windows-only race in the approval test is fixed.

## 0.0.24

- **Ready for an outside review.** A scope for external reviewers and a
  threat model of 20 threats, each with the test that enforces its
  control or the release that plans one. Three more parsers are fuzzed in
  CI.
- **Provenance you can check offline.** Each release carries its signed
  SLSA provenance as an asset, so `gh attestation verify --bundle` works
  without GitHub's attestation store.
- **Documentation to run it.** A user manual in eight chapters,
  migration guides from Cranker and Cloudflare Tunnel, governance, a
  public roadmap, and a first compliance mapping to DORA, ISO/IEC 27001,
  NIST SP 800-53 and SOC 2.

## 0.0.23

- **A rewritten tool never reaches the agent.** The connector registers
  with its MCP server's name, version and tool digest, and a new or
  changed tool is refused with a JSON-RPC error before an agent can act
  on it.
- **Try a policy before enforcing it.** Shadow paths forward what the
  policy would deny and write why into the audit log.
- **Rolling updates that let calls finish.** On SIGTERM the gateway
  drains its connections (30 s by default) and the connector gives its
  requests 30 s to finish.
- **Checked against MCP itself.** passmcp and the MCP conformance suite
  run through the tunnel.

## 0.0.22

- **Gateway-blind mode (experimental).** An agent seals a tool call's
  arguments to the connector's key; the gateway still routes, applies
  policy and rate limits, and audits by tool name.
- **Hybrid post-quantum end to end.** Sealing is HPKE (RFC 9180) with
  X-Wing (ML-KEM-768 and X25519), checked against RFC 9180's test vectors
  and the X-Wing draft's known answers.
- **Agent helpers in TypeScript and Java.**

## 0.0.21

- **Gateways as Kubernetes resources.** `tunnelward operator` (alpha)
  keeps each `TunnelwardGateway` running, with route ownership from
  `ConnectorBinding`s and the tool policy from a `RoutePolicy`.
- **A broken change never reaches a running gateway.** The operator
  checks every change with the gateway's own parsers first.

## 0.0.20

- **Audit events reach a SIEM as they happen.** Each audit entry as an
  OCSF event over syslog (RFC 5424, over TLS) and as OpenTelemetry logs.
- **A person approves each high-impact call** through MCP's URL
  elicitation and an OIDC sign-in.
- **`tunnelward crypto report`** for a post-quantum inventory.
- **A DPIA template**, `docs/DPIA.md`.

## 0.0.19

- **A control plane (alpha).** `tunnelward control` signs each tool
  policy an operator publishes, and gateways with `[control]` pull it
  over mutual TLS.
- **Operators sign in with OIDC**, and a role from a token claim decides
  whether each may view, publish or roll back.
- **Every change has a name on it** in the control's audit log.

## 0.0.18

- **Every connector registration is audited**: accepted, refused or
  failed, with the identity the certificate proves and the identity the
  connector claimed.
- **Which statement admitted a connector**: the SHA-256 of the passmcp
  statement an admission used is recorded.
- **A dependency gate**: the list of third-party crates may only shrink.

## 0.0.17

- **A conformance kit (alpha).** `tunnelward conformance` runs six
  protocol checks against a gateway as a connector.
- **A Helm chart for the gateway**, published as a signed OCI chart.
- **Integration tests in Java** with a Testcontainers module.

## 0.0.16

- **Risk scoring.** With `[risk]`, every request gets a 0 to 100 score,
  and a policy rule can refuse calls above a threshold.
- **Canaries end the session.**
- **Traces and RED metrics** without the OpenTelemetry SDK.

## 0.0.15

- **Admission by attestation.** A route can admit only connectors that
  present a passmcp statement, signed by a key the gateway trusts.
- **Revoking a statement drains its connections.**
- **`tunnelward attest verify`** checks a statement offline.

## 0.0.14

- **A tamper-evident audit log.** Hash-chained JSON Lines with composite
  ML-DSA-65 + Ed25519 signed checkpoints, checked offline by
  `tunnelward audit verify`.
- **No raw personal data by default**: addresses and certificates as
  keyed-hash pseudonyms, bodies as digests.
- **Signed call receipts**, opt-in.
- **OCSF export** with `tunnelward audit export`.

## 0.0.13

- **A stdio MCP server behind the tunnel**, served as Streamable HTTP.
- **Claim mismatches flagged**: a declared provider the gateway did not
  see can be refused by policy.
- **First benchmark numbers** (see [benchmarks](/benchmarks/)).
- **Kani proofs** for the frame parser.

## 0.0.12

- **A tool policy for each MCP call**, with `tunnelward policy test`.
- **Bound and single-use tokens** (DPoP, certificate-bound) and
  idempotency keys on high-impact calls.
- **State shared across gateways** through a Redis-compatible store.
- **Provider snapshots signed** with a composite ML-DSA-65 + Ed25519 key.

## 0.0.11

- **Agents must hold a token**: the gateway is an OAuth 2.1 resource
  server per the MCP authorisation spec.
- **SVID rotation and enrolment** without a restart.
- **Requests tagged with the AI provider** that sent them.

## 0.0.10

- **A connector is who its certificate says**: the SPIFFE ID is read
  from the X.509-SVID. Breaking: connector certificates must be SVIDs.
- **Routes have owners.**
- **Registration limits enforced.**

## 0.0.9

- **The gateway reads MCP** envelopes without their arguments.
- **A request id** on every request.
- **Certificates reloaded from disk** and dark mode, without restarts.
- **`tunnelward connector`** and per-path CORS.

## 0.0.8

- **`tunnelward dev`**: a gateway and a connector in one command.
- **On crates.io.**
- **An admin API**, and `tunnelward gateway --config`, `config check`
  and `doctor`, with stable error ids.

## 0.0.7

- **Agents can connect** over HTTP/1.1 and HTTP/2.
- **The real client address**, from trusted proxies only.
- **Limits at the door** and observer hooks.

## 0.0.6

- **Connectors stay connected**, with jittered reconnects.
- **Leases renew without dropping requests.**
- **Drain with a deadline**, and keep-alive pings.

## 0.0.5

- **Pools and fair load** across connectors.
- **Requests wait** in a bounded queue instead of failing.
- **Forwarding to your service** over TCP, TLS or a Unix socket.
- **SDK crates relicensed** MIT OR Apache-2.0.

## 0.0.4

- **A working tunnel**: reverse HTTP/2 over the connector's outbound
  TLS connection.
- **Routing by domain and path.**
- **Strict admission.**

## 0.0.3

- **Post-quantum TLS by default**: TLS 1.3 only, `X25519MLKEM768`
  offered first.
- **Mutual TLS for connectors.**
- **Signed checksums** in releases.

## 0.0.2

- **The wire protocol**: Register, Accept and Reject frames.
- **Length checked before reading.**
- **Property tests, Miri and fuzzing.**

## 0.0.1

- **The workspace**: one crate per concern, and a `tunnelward` binary
  that reports its version.
- **One gate**, `cargo xtask ci`, which CI runs.
- **Rust 1.89 and up.**
