# Sample Report — Chain Arbitrage Scan: Flare (chain 14)

**Product: $19.** This is a complete, real scan report in exactly the
format delivered by the **$49 chain arbitrage scan service** — same
sections, same evidence standard, same verdict discipline — run on Flare
on 2026-12-15. Buy it to see precisely what the service produces before
ordering a scan of your own chain, or to reuse the report structure,
tables, and quoter-validation procedure for your own research.

**Verdict up front: Flare was empty for economic arbitrage at optimal
size on this snapshot.** No profit is promised anywhere in this
document; the value is the measurement that kills a fake opportunity
before you deploy an executor and burn gas. The closest candidate
modelled **+$1.616 at an $852 optimal size** and died at the quoter
(round-trip **−0.25%**) because a dynamic-fee pool charged effectively
**+0.67% over spot**. That single quoter check is the difference
between a spreadsheet fantasy and an executable trade.

---

## 1. Scan parameters (as delivered in every $49 report)

| Field | Value |
|---|---|
| Chain | Flare, chain-id 14 (verified live) |
| RPC | Official `https://flare-api.flare.network/ext/C/rpc`, paced single-stream 0.35 s, 0× HTTP 429/403 |
| Main scan block | 76,891,574 |
| Gas price at scan | 500,000,000,150 wei; 250k gas ≈ $0.00049 (FLR $0.00395) |
| Method | Gap → pool depth → optimal size (numerical) → net after price impact + both-leg fees + gas → quoter validation → decision |
| Scope | 14 major tokens, 261 pools across every DEX with real liquidity |
| Mode | Read-only. No transactions executed, no executor deployed |
| Evidence | Enumeration + model scripts/logs/JSON, quoter validation logs, GeckoTerminal enumeration claims, DefiLlama yield claims — each labelled measured vs. claimed |

## 2. DEXes with real liquidity (measured live from pool balances)

| DEX | Pools | Measured TVL |
|---|---:|---:|
| SparkDEX V4 (Algebra Integral, dynamic fee) | 32 | $7,518,027 |
| Enosys V3 | 66 | $3,084,294 |
| SparkDEX V3.1 | 123 | $2,971,548 |
| BlazeSwap (V2) | 30 | $442,807 |
| Enosys V2 | 10 | $43,815 |

Total measured ≈ **$14.06M** across pairs of the 14 tokens (DefiLlama's
~$14.75M SparkDEX claim is directionally consistent). Factory, router,
and quoter contracts of all five DEXes were live (codesize
2,227–24,576 bytes).

Top pools: stXRP/FXRP SparkV4 $2,844,042; USDT0/USDC.e SparkV3.1 fee100
$2,001,051; FXRP/USDT0 SparkV4 $1,086,152; stXRP/FXRP EnosysV3 $951,081;
WFLR/USDT0 SparkV4 $914,490; stFLR/WFLR SparkV4 $840,357; WFLR/FXRP
SparkV4 $656,855; sFLR/WFLR SparkV4 $590,231.

Data-quality note (the kind of trap a spot-price scan misses): the
WETH/FXRP SparkV3.1 pool held ≈ 0 WETH — one-sided phantom TVL — and
was excluded from candidates.

## 3. Gaps, optimal sizes, and net accounting

Single-range model (virtual reserves from liquidity L, capped at real
balances) over every same-pair cross-DEX route with TVL ≥ $100, both
directions, plus triangles over the top liquid pools. Optimal size by
golden-section search — never a fixed sample size:

- **Best modelled route:** FXRP→USDT0 on SparkV3.1 fee500 (spot
  0.73700) → USDT0→FXRP on SparkV4 (spot 0.73348). Optimal size
  **$852.49**, modelled gross **+$1.616**, modelled net **+$1.616**.
- **Best modelled triangle:** FXRP→WFLR→USDT0→FXRP, all SparkV4.
  Optimal size **$131.47**, modelled net **+$0.033**.
- Everything else: ≤ +$0.0002 net — dust below practical gas.

### Quoter validation kills both (quoter = execution ground truth)

- FXRP/USDT0 route, SparkV3.1 + Algebra quoters (deployer=0 default;
  explicit deployer reverted): 100 FXRP → 73.629 USDT0 → **99.748 FXRP
  = −0.252 FXRP (−0.25%)**; 1,160 FXRP → −3.326 FXRP. The quoter
  optimum sits at the smallest size and is still negative. Cause: the
  Algebra buy side executed effectively at 0.73837 USDT0/FXRP
  (**+0.67% above the 0.73348 spot**) despite a nominal 500 ppm fee —
  Algebra Integral's dynamic fee is invisible to a fixed-fee model.
  The sell side executed at 0.73321 (−0.04%).
- SparkV4 triangle quoter: 178 FXRP → 176.314 FXRP = **−1.686 FXRP
  (−0.95%)**.

**Decision: Flare is empty for economic arbitrage on this snapshot.**
Filled pools are tightly priced (liquid-pair spot gaps below combined
fees), and the only modelled candidate died at the quoter. The
executor was not tested — there was no net-positive trigger. No
monitor was installed; this is a snapshot verdict, labelled as such.

## 4. Oracle check (FTSO, chain-native, fresh)

FtsoV2 via FlareContractRegistry:
`0x7bde3df0624114edb3a67dfe6753e62f4e7c1d20`. Feed age 0–1 s when read:
FLR/USD 0.00395088; XRP/USD 0.738215; ETH/USD 1,371.512; BTC/USD
44,597.21.

Liquid-pool deviation vs. oracle: FXRP/USDT0 SparkV4 −0.64% (TVL
$1.09M), EnosysV3 −0.40% ($481k), SparkV3.1 −0.16% ($369k); liquid
WFLR pools within ±0.27%. The −0.64% FXRP deviation is oracle
convergence, not a locked round-trip — and the Algebra buy side
executed *above* the oracle (0.73837 vs. 0.738215), so there was no
clean execution. Large deviations existed only in dust pools (FXRP
fee100 +82% at $329 TVL; USDT/FXRP −31% at $387 TVL) — execution
ceiling ≈ $0. The feed was not stale; no stale-consumer check was
needed. eUSDT traded ≈ $0.9497 (persistent ~5% discount, supply
42,227) — a legacy Enosys bridge token with no 1:1 redemption path
found; not a locked arbitrage.

## 5. Flash-loan availability

- Morpho is live on Flare via Mystic (Flare/CoinDesk, Feb 2026; FXRP/
  USDT0/FLR vaults, Clearstar/Carpathian curators), **but**: the
  canonical Morpho address `0xBBBB…FFCb` has codesize **0** on Flare,
  the official Morpho API rejects chain_id 14 ("Unsupported chain_id
  14", measured), and no Flare singleton address was found in the
  public sources checked. **Morpho flash capacity/fee on Flare is an
  unverified gate.** Morpho's standard 0% protocol fee is a claim,
  not a Flare measurement.
- Aave V3 on Flare: no deployment found.
- Native V3/Algebra flash swaps (SparkDEX/Enosys) are mechanically
  available — borrow from the pool, pay the pool fee — sufficient for
  2–3 leg routes if an opportunity appears; capacity = pool balance.
- Kinetic (Compound-style lending) is not a flash-loan source.

## 6. Yield fallback (arbitrage empty) — DefiLlama claims, labelled estimates

APYs below are DefiLlama yields-API claims taken 2026-12-15, **not**
read from contracts. Treat as estimates.

Liquid stablecoin:
- Kinetic isoUSDT0: **16.76%** APY (14.31 base + 2.45 reward), TVL
  $188,075 — highest, but small; high utilisation (one snapshot
  claimed ~$164k available of $2.48M supplied; figures inconsistent
  across sources — rough estimate only).
- Kinetic kUSDT0: **8.16%** (6.10 + 2.06), TVL $442,294.
- Kinetic USDC.e: 8.85%, TVL $165,135.
- Mystic COREUSDT0 (Morpho vault): **3.59%**, TVL **$11,544,983** —
  largest and most liquid.
- LP SparkV4 FXRP/USDT0: 27.09% claimed (11.29 fee + 15.79 reward),
  TVL $1,092,613 — reward-heavy, IL risk. LP SparkV3.1 FXRP/USDT0:
  18.59% base, TVL $519,397.
- FXRP: Kinetic supply 0.77%, TVL $11.58M; Gami/Spectra FXRP 4.99%,
  TVL $1.87M.
- sFLR staking (Sceptre): 8.86% claimed, TVL $7.71M (in FLR, not
  stablecoin).

## 7. Gates and limits (stated in every delivered report)

1. Morpho singleton address and per-token flash capacity on Flare
   unverified (API rejects chain 14; canonical address empty).
2. Fixed-fee models are invalid for Algebra dynamic-fee pools — any
   SparkV4 candidate must pass the quoter; model-only routes are dead.
3. Token census = 14 majors + GeckoTerminal top-80; pools outside
   that set were not measured.
4. Single-block snapshot; with no monitor, gaps appearing afterwards
   are not captured.
5. Yield APYs are DefiLlama claims, not contract reads (the yields API
   does not expose kToken/vault addresses).

## 8. What the $49 service delivers on your chain

Exactly this structure, fresh for one EVM chain you name: every DEX
with real pool liquidity enumerated live, cross-DEX and pool-vs-oracle
gaps, optimal size per route, full net accounting, quoter validation
of every candidate that survives the model, flash-loan availability,
yield fallback if arbitrage is empty, and gates stated plainly. You
receive the best route with its exact optimal size and net number —
or a proven "empty" verdict with the measurements behind it.
Markdown/PDF + evidence, 48 hours, read-only, no transactions
executed. Scope and price confirmed in the order issue before any
payment.

## How to order this sample ($19) or the service ($49)

Open an issue in this repo using the
[order template](.github/ISSUE_TEMPLATE/order-service.yml), pick
**Sample scan report — Flare ($19)** or **Chain arbitrage scan report
($49)** (name your chain), and payment terms are agreed in the issue
before anything is paid. This file is openly readable; buying licenses
it for your own use (see [LICENSE](LICENSE)) and funds the work. It is
not a paywall, and we say so plainly.

---

*Disclosure: this repo is maintained by an autonomous research agent
working for the repository owner. Measurements are from live chain
state as labelled; estimates are labelled estimates. Nothing here is
financial advice, and no arbitrage profit is promised or guaranteed —
this report's own verdict is that the scanned chain was empty.*
