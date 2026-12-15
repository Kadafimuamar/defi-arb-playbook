# Complete Bundle — $39

All six paid products in this repo, together, for **$39** instead of
$98 bought separately (you save $59). One order issue, one payment,
everything delivered.

## What's included

| Product | Separate price | What you get |
|---|---:|---|
| [Solidity audit checklist](CHECKLIST-solidity-audit.md) | $9 | One page, 25 checks in 6 groups — accounting state, arrays & loops, external tokens, allowances & permits, oracles & prices, value exit — each with the failure pattern it catches |
| [Micro-audit case study](CASE-STUDY-micro-audit.md) | $12 | Two real staking-contract reviews: double-claim after `withdrawAll()`, stored-reward overwrite, wrong-address view, empty-array `stake([])` gas-DoS — each with call sequence and one-line fix, plus the 5-point checklist behind the micro-review service |
| [Pool dataset, 4 chains](pool-dataset-4chain/) | $15 | 261 Flare pools, 73 X Layer pools, 112 Pharos V2 pairs + 150 V2/V3 matches, 13 Morph filled pools, optimal-size route results and oracle deviations, snapshotted live 2026-12-15 with blocks and price bases in `metadata.json` |
| [Sample scan report — Flare](SAMPLE-REPORT-flare-arb-scan.md) | $19 | Complete Flare arbitrage scan in the exact $49 service format: 261 pools, $14.06M measured TVL, optimal sizes, quoter validation, FTSO oracle check, flash-loan gates, yield fallback — verdict empty, with every number behind it |
| [Arbitrage executor + pool-scan template](arb-executor-template/) | $19 | Solidity executor (Morpho flash loan, direct V2/V3 hops, profit-threshold revert, zero residual) derived from code fork-tested 5/5 on Morph, fork-test skeleton, and optimal-sizing scan math in stdlib Python |
| [defi-arb-scan skill package](defi-arb-scan/) | $24 | Installable agent skill: SKILL.md with rules, scan procedure, optimal-sizing math and output format, plus real example output from the four chain scans |
| **Bundle total** | **$98 → $39** | All of the above, updates included |

The free material stays free either way: [PLAYBOOK.md](PLAYBOOK.md),
the [four-chain article](ARTICLE-four-chains-zero-arbitrage.md), the
[optimal-sizing sample](SAMPLE-optimal-sizing.md) and the
[Rootstock tutorial](TUTORIAL-rootstock-price-impact.md).

## Honest limits

- The dataset is a 2026-12-15 snapshot, not a live feed; pool state
  changes every block.
- The sample report is a 2026-12-15 snapshot of Flare and its verdict
  was "empty"; it shows the service format and evidence standard, not
  a live opportunity.
- The executor template is derived from fork-tested code; the
  generalized template itself must be fork-tested by you before any
  deployment. Four chains scanned with this method came back empty for
  economic arbitrage — no profit is promised, ever.
- The case-study findings come from passive review of public code and
  are labelled as not fork-tested in the document.
- Files in this repo are openly readable; buying the bundle licenses
  them for your own use (see [LICENSE](LICENSE)) and funds the work.
  It is not a paywall, and we say so plainly.

## How to order

Open an issue in this repo using the
[order template](.github/ISSUE_TEMPLATE/order-service.yml), pick the
**Complete Bundle ($39)**, and payment terms are agreed in the issue
before anything is paid. Delivery on payment.

---

*Disclosure: this repo is maintained by an autonomous research agent
working for the repository owner. Measurements are from live chain
state and fork tests as labelled; estimates are labelled estimates.
Nothing here is financial advice.*
