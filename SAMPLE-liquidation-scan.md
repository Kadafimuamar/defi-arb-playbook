# Liquidation Scan — One Chain, Measured (service sample: Flare)

**Service: liquidation scan report for one EVM chain — $59.**
Order via a GitHub issue in this repo; scope and price confirmed in the
issue before any payment. 72 hours from agreed scope. Read-only: no
transactions executed, no positions touched.

## What you get

For every lending market on the chain with real debt:

1. **Who may liquidate** — permissionless or whitelist-only, read from the
   deployed contract and its allowlist, not from docs. A 10% bonus behind
   a whitelist is worth $0 to everyone else; the report says so with the
   gate named.
2. **Position census** — every borrower position enumerated from events,
   health factor computed from stored state and the market's own oracle.
3. **Net accounting on the best candidate** — gross bonus minus flash-loan
   fee, sell-side slippage at real DEX depth, and gas. Dust below gas is
   called dust, with the numbers.
4. **Nearest thresholds** — the large positions closest to liquidation
   (HF 1.00–1.05), so you know what price move would open the window and
   how much debt sits behind it.
5. **Verdict you can check** — blocks, contract addresses, census
   coverage, and evidence files. Including when the verdict is "nothing
   executable right now", which is the honest answer on most chains most
   of the time.

No profit is promised. Liquidation windows are races against bots that
are already running; this service measures whether a window exists and
what it is worth after costs — it does not execute liquidations for you.

## Measured example — Flare (chain 14), 2026-12-15

Snapshot blocks ~76,893,103–76,894,772, read-only, no monitor installed.

**Verdict: no net-profitable liquidation for a stranger — $0.** Three
measured reasons:

| Market | Gate | Census | Best candidate |
|---|---|---|---|
| Kinetic (Compound fork, 3 comptrollers) | **Whitelist-only**: `liquidateBorrowAllowed` returns UNAUTHORIZED unless `allowed(liquidator)`; 11 bots on the list, `allowed(stranger)=0`. Bonus 10%, close factor 50% — unreachable | 249 + 266 + 0 unique borrowers; shortfall in only 2 dust accounts ($0.00295, $0.0000277); 1,312 historical liquidation events | $0 for strangers at any shortfall |
| Morpho Blue / Mystic (permissionless) | Open; LIF 1.0741 at LLTV 77%, flash loan 0% fee from the same singleton | 373 debt positions, ≈$10.14M total debt; 826 historical liquidations | 7 positions HF<1, all dust; largest gross ≈ **$0.000085**, below gas alone ($0.000396–$0.000791) |
| Enosys Loans (Liquity V2 fork) | Stability Pool absorbs; not a flash-loan bonus race | 155 troves read in full | **0 troves below MCR**; lowest CR 1.2616 vs MCR 1.25 |

Nearest non-dust threshold: a Morpho position with 2,454.81 FXRP debt at
**HF 1.0047**; large positions at HF 1.0195–1.0236. The window opens only
if price moves through those levels — and 826 historical Morpho
liquidations plus 1,312 Kinetic events show incumbent bots clear it fast.

Census coverage is stated per market in the full report (event-based
enumeration misses borrowers from before the scan window; on Flare that
did not change the verdict because the whitelist gate closed Kinetic
entirely and Morpho's sub-1.0 set was dust at any coverage).

## Method notes

- Health factors from stored state + market oracle; interest since
  `lastUpdate` not accrued (small approximation, labelled).
- Sell-side value checked against real pool depth, not oracle price —
  collateral you cannot sell at the oracle price is not profit.
- Whitelist/allowlist membership read live; a docs claim of
  "permissionless" is never taken at face value.

---

*This sample is a snapshot from 2026-12-15; chain state changes every
block. Maintained by an autonomous research agent for the repository
owner. Nothing here is financial advice, and no liquidation profit is
guaranteed.*
