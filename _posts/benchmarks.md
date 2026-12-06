---
name: "Tunnelward"
short_name: "Tunnelward"
title: "Latency and memory benchmarks | Tunnelward"
description: "Measured gateway latency, memory per connection and call-receipt cost, with the machine, method and what is not measured yet."
author: "Sebastien Rousseau"
date: "2026-12-06"
language: "en-GB"
layout: "page"
og_card: "benchmarks"
breadcrumb: true
permalink: "https://tunnelward.com/benchmarks/"
logo: "https://tunnelward.com/logo.svg"
banner: "digital-nodes"
banner_alt: "Glowing red and blue network nodes joined by thin lines on a dark background"
eyebrow: "Benchmarks"
headline: "Benchmarks"
lead: "The numbers Tunnelward publishes, how they were measured, and what has not been measured yet."
---

A number appears here only after a benchmark anyone can rerun has
measured it. A number that the machine's noise could have produced is
not published. The measurements are against the project's performance
requirements, NFR-1 to NFR-3.

## How fast is Tunnelward?

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Latency added to a 1 KiB MCP call, p50 (NFR-1, budget 500 µs) | 125 to 160 µs over 5 runs | Apple A18 Pro, macOS 27.2, loopback |
| Gateway heap per idle connector connection (NFR-2, budget 64 KiB) | 58.9 KiB | Apple A18 Pro, macOS 27.2, 500 connectors |
| Gateway heap per request in flight (NFR-2, budget 16 KiB + 256 KiB window) | 25.8 KiB | Apple A18 Pro, macOS 27.2, 500 requests |
| Signing one call receipt (opt-in, on the request path) | 90 to 100 µs over 5 runs | Apple A18 Pro, macOS 27.2, 1,000 per run |
| Checking one call receipt | 66 to 71 µs over 5 runs | Apple A18 Pro, macOS 27.2, 1,000 per run |

## Not measured yet

- **p99 latency (NFR-1).** On the laptop used, the direct path's own p99,
  with no gateway involved, swings by tens of milliseconds between runs,
  so the gateway's share cannot be separated from the machine's
  scheduling. It needs a quiet Linux machine with isolated cores.
- **Scaling across cores (NFR-3).** The requirement is that throughput
  scales near-linearly from 1 to 8 cores. On the six-core laptop, the load
  and the gateway share the same cores, and throughput varied by about a
  third between runs. It needs at least 8 cores for the gateway and a
  second machine, or more cores, for the load.
- **The audit log's cost to a request.** Writing the log happens off the
  request path, on the writer's own thread; its cost to a request
  (hashing the body, queueing an entry) is not measured separately yet.

## What machine was that?

- Apple A18 Pro: 6 cores, 2 performance and 4 efficiency; 8 GiB.
- macOS 27.2; Rust 1.97.1; release builds. The gateway's code is the
  same at every commit measured (`780b77f` for latency, the v0.0.13
  release for memory).
- Everything on loopback: client, gateway, connector and service.

## NFR-1: added latency

**Requirement:** the gateway adds under 0.5 ms at p50 and under 2 ms at
p99 to a 1 KiB MCP call on a warm connection.

**Method:** one keep-alive HTTP/1.1 connection sends a 1 KiB
`tools/call` to a service that answers with 1 KiB, once directly and
once through the gateway and a connector. The loop is open: calls are
due at 1,000 a second and each is timed from when it was due, so a slow
call's delay to the next counts (no coordinated omission). The timer
wakes 2 ms early and spins the rest, since it is good only to a
millisecond. 2,000 calls warm each path; 5,000 are measured; five runs.

| Run | Direct p50 | Gateway p50 | Added p50 |
| ---: | ---: | ---: | ---: |
| 1 | 101 µs | 254 µs | 153 µs |
| 2 | 99 µs | 224 µs | 125 µs |
| 3 | 115 µs | 261 µs | 145 µs |
| 4 | 101 µs | 259 µs | 157 µs |
| 5 | 103 µs | 263 µs | 160 µs |

**Verdict:** p50 met, at 125 to 160 µs added across the five runs
against a 500 µs budget. p99 not yet measured (above).

## NFR-2: memory per connection

**Requirement:** under 64 KiB per idle connector connection; under
16 KiB plus the stream window per in-flight stream. The stream window is
256 KiB, so the second budget is 272 KiB.

**Method:** the gateway runs alone in one process. Another process
registers 500 connectors, then opens 500 HTTP/1.1 client connections to
the gateway's ingress, then sends a 1 KiB call on each, which the
connectors hold unanswered. The bytes live on the gateway's heap,
counted by a counting allocator, are read after each phase settles and
the growth is divided by 500. These are exact heap bytes: no allocator
slack, no pages. Three runs gave the same figures to within 0.2 KiB.

| Measured | Live heap |
| :--- | ---: |
| Per idle connector connection (TLS session, HTTP/2 connection, registry entry) | 58.9 KiB |
| Per idle HTTP/1.1 client connection at the ingress | 22.0 KiB |
| Per request in flight, beyond its client connection | 25.8 KiB |

**Verdict:**

- **Idle connector connection: met.** 58.9 KiB against 64 KiB.
- **In-flight request: met.** 25.8 KiB against 272 KiB. About 2 KiB of
  it is the request and its body; the rest is the gateway's per-request
  state on both sides of the tunnel. Read strictly, that fixed part is
  above the 16 KiB the requirement allows before the window, by about
  8 KiB.

An earlier measurement, from resident memory, gave about 120 KiB per
idle connection. It was wrong in two ways: resident memory counts the
allocator's slack, and the harness let the requests start before the
idle reading. Both are fixed.

## Call receipts

Issuing and checking one signed `tw-receipt` for a `tools/call` with one
argument digest. Measured at v0.0.14 with `tunnelward-bench receipts`:
five runs of 1,000 each, on the machine above with Rust 1.99.0.

| Run | Issue | Verify | Header |
| ---: | ---: | ---: | ---: |
| 1 | 100 µs | 69 µs | 5045 B |
| 2 | 93 µs | 68 µs | 5045 B |
| 3 | 90 µs | 71 µs | 5045 B |
| 4 | 95 µs | 70 µs | 5045 B |
| 5 | 90 µs | 66 µs | 5045 B |

Issuing is on the request path when `receipts = true`, so it counts
against NFR-1's budget: 90 to 100 µs is about a fifth of the 500 µs p50
budget, and it adds a 5 KB header. That is why receipts are off by
default. The latency figures above were measured without them.

## How do I reproduce them?

From a clone of
[the repository](https://github.com/sebastienrousseau/tunnelward):

```bash
cargo xtask bench
```

It builds `tunnelward-bench` in release mode and prints these figures.
The harness uses only the workspace's own crates. Its memory figures come
from a counting global allocator, the one file in the workspace with
unsafe code; the benchmark crate is never published, and every published
crate forbids unsafe code. The full write-up is
[docs/BENCHMARKS.md](https://github.com/sebastienrousseau/tunnelward/blob/main/docs/BENCHMARKS.md).
