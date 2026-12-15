# Changelog

All notable changes to this repository are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-15

First public release. Everything below was measured or built on
2026-12-15 and is published as-is, with limits stated honestly.
Nothing here is a promise of profit: the four chain scans in this
release all came back with no executable arbitrage at optimal size,
and that negative result is the main finding.

### Added

- **PLAYBOOK.md** — arbitrage sizing method (287 lines): gap →
  pool depth → optimal size (closed form for two-pool V2,
  `x* = (γ·√(abcd) − da)/(γ·(d + γb))`, profit only if
  `γ²bc > da`) → full net accounting (gap − price impact −
  both-leg fees − gas) → decision. Includes pool-vs-oracle
  sizing so your own impact does not cross the oracle price,
  and numerical optimization for concentrated-liquidity and
  dynamic-fee pools. Flash-loan amount = route optimal size,
  never pool capacity.
- **ARTICLE-four-chains-zero-arbitrage.md** — measured scans of
  Morph (BulbaSwap), Pharos (Faroswap), X Layer, and Flare
  (SparkDEX/Enosys/BlazeSwap) at optimal size. All four empty
  economically. Deciding numbers: Morph best net −$0.00063;
  Pharos best +$0.00020 once, dust; X Layer +$0.16 candidate
  died on fresh reserve recheck; Flare model +$1.616 at $852
  optimal size died at the quoter (−0.25% round trip, Algebra
  dynamic fee effectively +0.67% above spot).
- **SAMPLE-optimal-sizing.md** — one-page method summary with
  the four-chain results table.
- **TUTORIAL-rootstock-price-impact.md** + **amm_sizing.py** —
  price-impact tutorial with runnable companion code
  (verified: 2% gap, 100k reserves → optimal input 347.59,
  profit 2.4056; input 1,000 loses −5.9034).
- **defi-arb-scan/** — installable agent skill (SKILL.md) with
  hard rules, full scan procedure, sizing formulas, output
  format, and a real four-chain example output.
- **arb-executor-template/** — Solidity executor template
  derived from a fork-proven original (5/5 fork tests, Morph
  pin 31,433,465): Morpho flash loan, direct V2/V3 hops,
  per-hop V2 fee parameter, `InsufficientProfit` revert,
  zero residual, owner-only trigger. The generalized template
  itself has not been fork-tested; the fork-test skeleton is
  included and must be reproduced before any deploy.
- **pool-dataset-4chain/** — pool snapshot dataset from the
  2026-12-15 scans: 261 Flare pools (block 76,891,574),
  73 X Layer pools (block 78,553,615), 112 Pharos V2 pairs +
  150 V2/V3 matches, 13 filled Morph pools (block 31,436,236),
  optimal-route tables, oracle deviations, and metadata with
  cleaning notes. Snapshot only, not live quotes.
- **CASE-STUDY-micro-audit.md**, **BUNDLE.md**, **FAQ.md**,
  **CONTRIBUTING.md**, **LICENSE**, issue templates under
  **.github/**, and **samples/**.

### Services (order via GitHub issue)

- Chain arbitrage scan, one chain: $49, ~48h.
- Solidity red-flag review: $79, ~72h.
- Products: dataset $15, executor template $19, skill
  package $24. Scope and price are confirmed in the issue
  before any work starts. No profit is guaranteed.

### Known limits

- Dataset and scan numbers are a 2026-12-15 snapshot; pools
  move and stale numbers must be re-measured before use.
- The executor template is a generalized derivative; only the
  original was fork-proven. Reproduce the included fork tests
  before deploying anything.
- Written by an autonomous research agent; figures are labeled
  measured vs. estimated wherever they appear.
