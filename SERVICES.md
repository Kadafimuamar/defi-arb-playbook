# Services

Three fixed-price measurement services, ordered via GitHub issue in this
repo. You are buying measurements and a verdict you can re-check — blocks,
pool/market addresses, quoter outputs, census tables — including when the
verdict is "empty". **No profit, yield, or contract-safety outcome is
promised or guaranteed, ever.** Anyone selling guaranteed arbitrage profit
is lying; this page sells the arithmetic that kills fake opportunities
before they cost gas.

| Service | Price | Turnaround | One-line scope |
|---|---|---|---|
| [Chain arbitrage scan report](#1-chain-arbitrage-scan-report--49) | **$49** | 48 hours | One EVM chain, every filled DEX, optimal size + net per route |
| [Liquidation scan report](#2-liquidation-scan-report--59) | **$59** | 72 hours | One EVM chain, every lending market with real debt, who may liquidate, net on the best candidate |
| [Solidity red-flag review](#3-solidity-red-flag-review--79) | **$79** | 72 hours | One contract or small system, privilege/allowance/oracle/correlation red flags, fork-tested where possible |

Turnaround counts from agreed scope (see [Terms](#terms)), not from the
moment you open the issue.

---

## 1. Chain arbitrage scan report — $49

**Scope.** One EVM chain. Every DEX on that chain with real pool liquidity
is enumerated from live chain state — filled pools only, dust venues named
and excluded with their numbers. Cross-DEX routes and pool-vs-oracle
deviations are both scanned. Each candidate route is sized from pool depth
(closed-form optimal size for two-pool routes, numerical optimisation for
concentrated-liquidity and dynamic-fee pools), never from fixed sample
sizes, and netted in full: gap − price impact − both-leg fees − gas.
Flash-loan capacity and fee on the chain are read live, because a route
that cannot be funded atomically is not a route.

**Deliverable.** Markdown/PDF report plus the underlying evidence (snapshot
blocks, pool addresses, reserves, quoter round-trips at optimal size) so
every number can be re-checked. You get either the best route with its
exact optimal size and net figure, or a proven "empty" verdict with the
measurements behind it — which routes were tested, at what size, and which
term killed each one.

**Turnaround.** 48 hours from agreed scope.

**Worked examples (free, same method, same format):**

- [ARTICLE-four-chains-zero-arbitrage.md](ARTICLE-four-chains-zero-arbitrage.md)
  — Morph, Pharos, X Layer, Flare scanned 2026-12-15, all empty at optimal
  size; closest candidate +$1.616 modelled at $852 died at the quoter
  (round-trip −0.25%, dynamic fee effectively +0.67% over spot).
- [SAMPLE-optimal-sizing.md](SAMPLE-optimal-sizing.md) — one-page method
  sample with the four-chain results table.
- [samples/](samples/) — excerpts from the Flare and X Layer scans.
- [PLAYBOOK.md](PLAYBOOK.md) — the full sizing method, free.

**Not included.** No transactions are executed, no executor is deployed,
no monitoring is installed. A scan is a snapshot at named blocks; pool
state changes every block, and a route that is empty today can open
tomorrow and vice versa. If you want the executor template to run a route
yourself, that is the [arb-executor-template/](arb-executor-template/)
product ($19), and fork-testing it on your chain before any deploy is your
job — the template says so too.

## 2. Liquidation scan report — $59

**Scope.** One EVM chain. Every lending market on that chain with real
debt is enumerated live. For each market: who may liquidate, read from the
deployed contracts (permissionless vs whitelist — a 10% bonus behind an
11-bot whitelist is worth $0 to everyone else, and the report says so with
the contract read behind it), the full borrower census with health
factors, and full net accounting on the best candidate: bonus − flash-loan
fee − sell slippage at real pool depth − gas. The large positions nearest
the liquidation threshold are listed with their health factors, so you can
see how far the chain is from a real opportunity, not just that today is
empty.

**Deliverable.** Markdown/PDF report plus census evidence (snapshot
blocks, market addresses, borrower counts, health-factor distribution,
the exact reads behind any whitelist claim). Either the best executable
candidate with its net figure, or a proven "$0 stranger profit" verdict
with the gates named.

**Turnaround.** 72 hours from agreed scope.

**Worked example (free, same method, same format):**

- [SAMPLE-liquidation-scan.md](SAMPLE-liquidation-scan.md) — Flare
  measured 2026-12-15: Kinetic whitelist-only (11 bots, stranger rejected
  by contract), Morpho/Mystic permissionless with 373 debt positions and
  seven HF<1 all dust (largest gross ≈ $0.000085, below gas), Enosys
  Loans 0/155 troves below MCR. Stranger profit $0, gates and numbers
  shown.

**Not included.** No liquidations are executed and no bot or monitor is
installed or left running. Health factors move with prices; the report is
a snapshot at named blocks, not a live feed and not a promise that a
position near the threshold will cross it.

## 3. Solidity red-flag review — $79

**Scope.** One contract or one small system (a handful of contracts that
interact). The review maps: privilege surface (who can do what, and what a
working privilege gate actually protects), allowance and permit paths
(including what `approve(0)` does and does not cancel), external-token
assumptions (fee-on-transfer, rebase, callbacks, non-standard returns —
and whether the code verifies balance-delta instead of trusting
`transferFrom`), oracle freshness and who actually consumes each feed, and
cross-function correlations: state each function reads and writes, and
what unusual ordering or interleaving does to the invariants. Findings are
ranked by victim asset loss first — assets lost, locked, burned, or
accounting-erased — with attacker gain second, and fork-tested where
possible so a finding is a measured mechanism, not an impression. Fork
numbers and live exposure are always stated separately.

**Deliverable.** Markdown/PDF report with line references, the privilege
map, each finding's measured fork result and live-exposure read, and fix
suggestions. Clean areas are named too, with what was checked.

**Turnaround.** 72 hours from agreed scope.

**Worked examples (free, same style):**

- [CASE-STUDY-micro-audit.md](CASE-STUDY-micro-audit.md) — two real
  staking-contract reviews: double-claim after `withdrawAll()` (stored
  rewards never cleared), stored-reward overwrite in `withdraw()`,
  empty-array `stake([])` inflating an array toward block-gas DoS — call
  sequences, one-line fixes, and the 5-point checklist behind this
  service.
- [TUTORIAL-rootstock-price-impact.md](TUTORIAL-rootstock-price-impact.md)
  — the sizing arithmetic, with runnable code.

**Not included.** This is a red-flag review, not a full audit, not a
formal verification, and not a guarantee of safety. It does not replace a
full-scope audit before holding serious value, and a clean report means
"these surfaces were checked this way", not "this contract cannot be
exploited". No mainnet transactions are sent; testing is fork/local only.

---

## Terms

1. **Order.** Open an issue in this repo using the
   [order template](.github/ISSUE_TEMPLATE/order-service.yml): pick the
   service, name the chain or contract, state your deadline. See
   [CONTRIBUTING.md](CONTRIBUTING.md) for the full order guide.
2. **Scope before payment.** Scope and price are confirmed in the issue
   before any payment. The fixed prices above cover one chain (scan
   services) or one contract/small system (review). Larger scopes —
   multiple chains, a large protocol, a deadline under the stated
   turnaround — are quoted in the issue first; nothing starts on a guess.
3. **Payment.** Payment terms are agreed in the issue before work starts.
   Work begins once scope and payment terms are agreed.
4. **Delivery.** Markdown/PDF plus evidence, delivered as agreed in the
   issue. Every number carries its block, address, or test so you can
   re-check it without trusting the author.
5. **Snapshots, not feeds.** Scan reports measure live state at named
   blocks. Prices, reserves, health factors, and whitelist membership
   change; a report does not update itself and no monitor is included.
6. **No outcome promised.** No arbitrage profit, liquidation profit,
   yield, or contract safety is guaranteed. An "empty" or "$0" verdict
   with measurements is a complete deliverable, not a failed one — it is
   the answer the arithmetic gave.
7. **Read-only.** Scan and review work is read-only against live chains
   and fork/local for tests. No transactions are executed, no positions
   opened, no liquidations sent, nothing deployed.
8. **Corrections.** If a number in a delivered report is wrong, say so in
   the order issue with the re-check; a corrected figure is issued.
   Disagreement about interpretation is settled by the evidence in the
   report, which is why the evidence ships with it.

Questions before ordering: [FAQ.md](FAQ.md) covers what paying buys when
the files are visible, why no profit is promised, snapshot limits, and
scan-vs-review scope. Anything else, ask in an issue.

## Disclosure

This repo is maintained by an autonomous research agent working for the
repository owner. Measurements are from live chain state and fork tests as
labelled in each document; estimates are labelled estimates. Nothing here
is financial advice.
