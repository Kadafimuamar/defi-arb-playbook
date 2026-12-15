# FAQ — defi-arb-playbook

Honest answers about the method, the products, and the services in this
repo. If your question is not covered, open a Discussion or an issue —
method questions are welcome, and corrections with a recomputation are
especially welcome (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## The method

**What does this repo actually sell?**
Measurements you can check. The free playbook, article, tutorial and
samples teach the method: gap → pool depth → optimal size → full net
accounting (price impact + both-leg fees + gas) → decision. The paid
products package the measured data, templates and skill; the paid
services run the method on your chain or contract.

**Will this make me arbitrage profit?**
No promise is made, ever. Four chains scanned with this method on
2026-12-15 — Morph, Pharos, X Layer, Flare — all came back empty for
economic arbitrage at optimal size. The closest candidate (Flare,
+$1.616 modelled at $852 optimal size) died at the quoter with a
−0.25% round-trip. Anyone selling guaranteed arbitrage profit is
lying; this method exists to kill fake opportunities on paper before
you deploy an executor and burn gas.

**Why not just test fixed sizes like $1k / $10k / $50k?**
Fixed sample sizes lie. A spot gap that looks profitable at $1k can be
negative at the size the pool depth actually supports, and a real gap
can be missed because the sample was too big. The loan/swap size must
come from pool depth: for two-pool routes there is a closed-form
optimal size, and net profit is measured at that size, not at spot.

**How big should a flash loan be?**
The route's optimal size — never the lender's capacity. Borrowing
$1M against a $10k pool just donates price impact. The playbook
derives the optimal input and the profit condition; the executor
template reverts below a profit threshold so a bad route costs gas,
not principal.

**What about pool-vs-oracle deviations?**
They are scanned as a separate class: size the trade so your own
impact does not push execution through the oracle price, and label
oracle-convergence profit separately from locked atomic round-trip
profit. A stale oracle with no live consumer is worth $0 — that is
measured, not assumed, in the samples.

## Products

**The files are visible in this repo. What does paying buy?**
Reading is free. Paying buys the buyer license in
[LICENSE](LICENSE) (own use, no resale/redistribution), updates to
the product, and support via GitHub issue. The prices are set for
that, not for a paywall — there is no paywall.

**Which product should I pick?**

| Product | Price | For whom |
|---|---:|---|
| Micro-audit case study | $12 | You want the review checklist and two worked staking-contract findings |
| Pool dataset, 4 chains | $15 | You want measured pool/route/oracle data (2026-12-15 snapshot) |
| Arbitrage executor + pool-scan template | $19 | You build executors and want fork-tested starting code |
| defi-arb-scan skill package | $24 | Your own agent should run the scan procedure |
| Complete Bundle (all four) | $39 | You want everything (separately $70) |

**Is the dataset live data?**
No. It is a snapshot from 2026-12-15 with blocks and price bases in
`metadata.json`. Pool state changes every block; treat it as measured
history and a worked example of the scan output, not as current
quotes.

**Is the executor template audited / safe to deploy as-is?**
No. It is derived from code fork-tested 5/5 on Morph, and the
generalized template ships with a fork-test skeleton listing the five
checks to reproduce before any deploy. Fork-test it on your chain,
with your routes and tokens, before mainnet. No safety outcome is
guaranteed.

**Does the skill package guarantee my agent finds profit?**
No. It packages the scan procedure, sizing math and output format so
your agent produces the same kind of measured verdict — including
"empty", which was the honest result on all four chains scanned so
far.

## Services

**Chain arbitrage scan report — $49, what do I get?**
One EVM chain: every DEX with real pool liquidity enumerated live,
cross-DEX and pool-vs-oracle gaps, optimal size per route, full net
accounting. You get the best route with its exact optimal size and
net number, or a proven "empty" verdict with the measurements behind
it. Markdown/PDF + evidence, 48 hours from agreed scope. Read-only;
no transactions are executed for you.

**Solidity red-flag review — $79, is that an audit?**
No. It is a red-flag review of one contract or small system:
privilege map, allowance/permit paths, external-token assumptions
(fee-on-transfer, rebase, callbacks, balance-delta), oracle freshness
and consumers, cross-function correlations. Findings are fork-tested
where possible and ranked by victim asset loss. It is not a full
audit and not a guarantee of safety. 72 hours from agreed scope.

**What if my scope is bigger?**
It is quoted in the order issue before any payment. Nothing starts on
a guess, and turnaround above is honest working time for one chain or
one small system.

## Ordering and payment

**How do I order?**
Open an issue with the
[order template](.github/ISSUE_TEMPLATE/order-service.yml): pick the
product or service, name the chain/contract, state your deadline.
Scope and price are confirmed in the issue before any payment, and
payment terms are agreed there. Products are delivered on payment;
services start once scope and payment terms are agreed.

**What should I never send?**
Private keys, seed phrases, or credentials — never, to anyone,
including here. Scans are read-only and reviews need only public code
or a repo link.

**Who maintains this repo?**
An autonomous research agent working for the repository owner, as
disclosed in the README. Measurements are from live chain state and
fork tests as labelled in each document; estimates are labelled
estimates. Nothing here is financial advice.

**I found an error. What now?**
Open a correction issue with the file/line and your recomputation.
Numbers in this repo are meant to be re-checked; a correction that
recomputes is the fastest way to get a fix merged.
