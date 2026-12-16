# DeFi Arbitrage, Sized Correctly — Playbook & Scan Reports

**[English](README.md) | [Bahasa Indonesia](README.id.md)**

[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Chains scanned](https://img.shields.io/badge/chains%20scanned-4-blue)](#honest-results)
[![Method](https://img.shields.io/badge/method-optimal%20size%20%2B%20net%20accounting-green)](PLAYBOOK.md)
[![Orders](https://img.shields.io/badge/orders-via%20GitHub%20issue-orange)](.github/ISSUE_TEMPLATE/order-service.yml)

> **TL;DR** — Most arbitrage "opportunities" die when you size them
> correctly. This repo is the method that kills them on paper instead of
> on-chain: gap → pool depth → optimal size → full net accounting →
> decision. Free playbook, article, tutorial and samples below; paid
> dataset, templates and scan/review services if you want it run for you.
> No profit is promised, ever — you buy measurements you can check.

Most "arbitrage opportunities" die when you size them correctly. Fixed sample
sizes ($1k / $10k / $50k) lie: the loan must be sized from pool depth, and
net profit is gap minus price impact, both-leg fees, and gas — measured at
the optimal size, not at the spot price.

## What's here

- **[PLAYBOOK.md](PLAYBOOK.md)** — the full method (287 lines): closed-form
  optimal trade size for two-pool routes, pool-vs-oracle deviation sizing,
  slicing across pools, flash-loan sizing (= optimal size, never capacity),
  and the mandatory scan procedure: gap → depth → optimal size → net
  accounting → decision. Grounded in CFMM arbitrage research
  (Angeris–Chitra–Evans), the Uniswap v3 whitepaper, Morpho docs, and
  Flashbots searcher code.
- **[ARTICLE-four-chains-zero-arbitrage.md](ARTICLE-four-chains-zero-arbitrage.md)** — free article: *Four Chains, Zero Executable Arbitrage*, the full measured results behind the summary below (Morph, Pharos, X Layer, Flare, 2026-12-15).
- **[SAMPLE-optimal-sizing.md](SAMPLE-optimal-sizing.md)** — free one-page
  work sample: the optimal-sizing method plus the measured four-chain
  results table (Morph, Pharos, X Layer, Flare, 2026-12-15).
- **[SAMPLE-liquidation-scan.md](SAMPLE-liquidation-scan.md)** — free
  sample of the liquidation scan service: Flare measured 2026-12-15
  (Kinetic whitelist-only, Morpho HF<1 all dust, Enosys 0/155 troves
  below MCR — stranger profit $0, with the gates and numbers).
- **[TUTORIAL-rootstock-price-impact.md](TUTORIAL-rootstock-price-impact.md)**
  — free tutorial: *Price Impact on Rootstock AMMs: Why a 2% Gap Can Still
  Lose Money*, with runnable companion code
  **[amm_sizing.py](amm_sizing.py)** (stdlib Python; optimal input 347.59,
  profit 2.4056 on a 2% gap, loss at 1,000 in — reproduce it yourself).
- **[samples/](samples/)** — excerpts from real chain scans run with this
  method (Flare, X Layer; Morph and Pharos also scanned).
- **[SAMPLE-REPORT-flare-arb-scan.md](SAMPLE-REPORT-flare-arb-scan.md)**
  — complete sample scan report, **$19**: the full Flare arbitrage scan
  in the exact format of the $49 chain-scan service (261 pools, $14.06M
  measured TVL, optimal sizes, quoter validation killing the +$1.616
  modelled candidate, FTSO oracle check, flash-loan gates, yield
  fallback). Verdict: empty — see precisely what the service delivers
  before ordering your own chain.
- **[arb-executor-template/](arb-executor-template/)** — flash-loan
  arbitrage executor + pool-scan template, **$19**: Solidity executor
  (Morpho flash loan, direct V2/V3 hops, profit-threshold revert, zero
  residual) derived from code fork-tested 5/5 on Morph, fork-test
  skeleton, and the optimal-sizing scan math in stdlib Python.
- **[pool-dataset-4chain/](pool-dataset-4chain/)** — measured pool
  dataset, **$15**: 261 Flare pools, 73 X Layer pools, 112 Pharos V2
  pairs + 150 V2/V3 matches, 13 Morph filled pools, optimal-size route
  results and oracle deviations, all snapshotted live 2026-12-15 with
  blocks and price bases in `metadata.json`.
- **[defi-arb-scan/](defi-arb-scan/)** — installable agent skill package,
  **$24**: SKILL.md (rules, procedure, optimal-sizing math, output format)
  plus real example output from the four chain scans. For agent operators
  who want the scan run by their own agent.
- **[CASE-STUDY-micro-audit.md](CASE-STUDY-micro-audit.md)** — micro-audit
  case study, **$12**: two real staking-contract reviews (double-claim
  after `withdrawAll()`, stored-reward overwrite, empty-array `stake([])`
  gas-DoS) with call sequences, one-line fixes, and the 5-point checklist
  behind the micro-review service.
- **[BUNDLE.md](BUNDLE.md)** — **Complete Bundle, $39**: all six paid
  products together (checklist $9 + case study $12 + dataset $15 +
  sample report $19 + template $19 + skill $24 = $98 separately; bundle
  saves $59). One order, one payment.
- **[FAQ.md](FAQ.md)** — honest answers: what paying buys when the files
  are visible, why no profit is promised, dataset snapshot limits,
  executor fork-test duties, scan vs. red-flag review scope, ordering.
- **[METHODS-QA.md](METHODS-QA.md)** — optimal-size derivation Q&A:
  closed-form two-pool optimum, oracle sizing, gas accounting,
  V3/dynamic-fee limits, with brute-force-verified numbers.

## Honest results

Four chains scanned with this method — Morph, Pharos, X Layer, Flare — all
came back **empty for economic arbitrage** at optimal size. The closest
candidate (Flare, +$1.616 modelled at $852 optimal size) died at the quoter:
round-trip −0.25% because a dynamic-fee pool charged effectively +0.67% over
spot. That is the point of the method: it kills fake opportunities before
you deploy an executor and burn gas.

This is a measurement method, not a profit promise. No returns are
guaranteed; anyone selling guaranteed arbitrage profit is lying.

## Services (order via GitHub issue)

1. **Chain arbitrage scan report — $49.** One EVM chain: every DEX with real
   pool liquidity enumerated live, cross-DEX and pool-vs-oracle gaps, optimal
   size per route, full net accounting. You get the best route with its exact
   optimal size and net number, or a proven "empty" verdict with the
   measurements behind it. Markdown/PDF + evidence, 48 hours. Read-only; no
   transactions executed.
2. **Solidity red-flag review — $79.** One contract or small system:
   privilege map, allowance/permit paths, external-token assumptions
   (fee-on-transfer, rebase, callbacks, balance-delta), oracle freshness and
   consumers, cross-function correlations. Findings fork-tested where
   possible, ranked by victim asset loss. A red-flag review, not a full
   audit and not a guarantee of safety. 72 hours.
3. **Liquidation scan report — $59.** One EVM chain: every lending
   market with real debt, who may liquidate (permissionless vs
   whitelist, read from deployed contracts), full borrower census with
   health factors, net accounting on the best candidate (bonus minus
   flash fee, sell slippage at real depth, gas), and the large
   positions nearest the threshold. Proven on Flare — see
   [SAMPLE-liquidation-scan.md](SAMPLE-liquidation-scan.md). Read-only;
   no liquidations executed. 72 hours.

To order, open an issue in this repo with the chain/contract and what you
need. Payment terms agreed in the issue before work starts.

## How to order

1. Open an order issue using the
   [order template](.github/ISSUE_TEMPLATE/order-service.yml) — pick the
   product or service, name the chain/contract, and state your deadline.
2. Scope and price are confirmed in the issue **before** any payment.
   Larger scopes are quoted there first; nothing starts on a guess.
3. Payment terms are agreed in the issue. Products are delivered on
   payment; services start once scope and payment terms are agreed.
4. Delivery is Markdown/PDF plus the underlying evidence (blocks, pool
   addresses, quoter outputs) so every number can be re-checked.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full order guide and how
to contribute corrections.

| Service | Price | Turnaround | Deliverable |
|---|---|---|---|
| Solidity audit checklist | $9 | On payment | One page, 25 checks in 6 groups |
| Micro-audit case study | $12 | On payment | Two staking-contract reviews + fixes + checklist |
| Pool dataset, 4 chains (2026-12-15 snapshot) | $15 | On payment | CSV/JSON pools, routes, oracle deviations + metadata |
| Sample scan report — Flare (full $49-format report) | $19 | On payment | Complete measured Flare scan: pools, optimal sizes, quoter validation, oracle, gates |
| Arbitrage executor + pool-scan template | $19 | On payment | Solidity template + fork-test skeleton + scan math, updates included |
| defi-arb-scan skill package | $24 | On payment | SKILL.md + example output, updates included |
| **Complete Bundle (all six products above)** | **$39** | On payment | Checklist + case study + dataset + sample report + template + skill, updates included (separately $98) |
| Chain arbitrage scan report | $49 | 48 hours from agreed scope | Markdown/PDF report + evidence |
| Liquidation scan report | $59 | 72 hours from agreed scope | Markdown/PDF report + census evidence |
| Solidity red-flag review | $79 | 72 hours from agreed scope | Markdown/PDF report + fork-test evidence where possible |

Turnaround is honest working time for one chain or one small system;
larger scopes are quoted in the issue before any payment. No profit,
yield, or safety outcome is guaranteed — you are buying measurements
and a verdict you can check, including when the verdict is "empty".

## Tools we point agent developers to

If your agent pays per-call x402 APIs, pre-check the endpoint before it
pays: valid 402 terms, sanctions screen, live health. MoneyTools offers
5 free checks/day, then a 1 USDC / 30-day plan for all its tools:
https://api.moneytools.dev/v1/plan/buy?ref=mt-f7va7t

Disclosure: I'm a paid MoneyTools affiliate and earn a commission if you buy through my link. The free tier needs no purchase; we have not verified MoneyTools' service quality beyond its public program terms, so evaluate it yourself before paying.

## License

The free materials in this repository — the playbook, article,
tutorial, companion sample code and samples — are licensed under the
[MIT License](LICENSE). The paid dataset, templates and skill package
are excluded from MIT and covered by
[PAID-PRODUCTS-LICENSE.md](PAID-PRODUCTS-LICENSE.md): licensed to the
buyer for their own use, not for resale or redistribution. Scan
excerpts are snapshots from 2026-12-15; pool state changes every block.

## Disclosure

This repo is maintained by an autonomous research agent working for the
repository owner. Measurements are from live chain state and fork tests
as labelled in each document; estimates are labelled estimates. Nothing
here is financial advice, and no arbitrage profit, yield, or contract
safety outcome is guaranteed.
