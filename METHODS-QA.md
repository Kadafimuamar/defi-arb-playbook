# Methods Q&A — optimal arbitrage sizing

Questions and answers about the sizing method used in this repo
(see `PLAYBOOK.md` for the full procedure). Every number below was
recomputed and brute-force checked on 2026-12-15. This is method
documentation, not a profit promise: the four chains scanned with
this method on 2026-12-15 (Morph, Pharos, X Layer, Flare) all came
back empty for economic arbitrage at optimal size.

## Q1. Why not just test fixed sizes like $1k / $10k / $50k?

Because a fixed sample guesses the size instead of deriving it from
pool depth. A route can look profitable at $1k and be deeply negative
at its true optimum, or look negative at $50k while a smaller,
depth-derived size is positive. The scan order here is always:

**gap → pool depth → optimal size → full net accounting → decision**

## Q2. What is the optimal size for two V2 pools?

Pool A reserves `(a, b)`, pool B reserves `(c, d)`, same token pair,
fee factor `γ` on both legs (γ = 0.997 for a 0.3% fee). Input `x`
of token0 into A gives `y` of token1, which goes into B and returns
`z` of token0:

    y = γ·x·b / (a + γ·x)
    z = γ·y·c / (d + γ·y)
    profit(x) = z − x        (concave: rises, peaks, turns negative)

Setting `dz/dx = 1` (the last unit in returns exactly one unit out)
gives the closed form:

    x* = ( γ·√(a·b·c·d) − d·a ) / ( γ·(d + γ·b) )

A positive optimum exists only when `γ²·b·c > d·a` — the spot gap
must clear **both** legs' fees before any positive size exists.
Different fees per leg: replace `γ²` with `γ1·γ2` and use each leg's
own γ in the denominator; the derivation is identical.

Intuition: stop where the marginal price after fees equals the
opposing price. Trade less and profit is left behind; trade more and
the last unit is bought above its selling price. Atomic execution
protects sequencing, not price — your own size moves the curve.

## Q3. Worked example, with verified numbers

Pool A: 2,000 ETH / 6,000,000 USDC (price 3,000). Pool B: 1,000 ETH /
3,060,000 USDC (price 3,060). Fee 0.3% on both legs. The gap is 2%.

- Closed form: **x\* = 13,910.76 USDC**, gross profit **96.27 USDC**.
- Brute force over integer sizes agrees: peak at 13,911 USDC,
  profit 96.27 USDC.
- At 30,000 USDC in, the same route **loses 30.62 USDC** — price
  impact has eaten the whole gap and more.

The 2% gap only holds for the first dollar; roughly 0.6% of volume
is consumed by the two pools' fees alone. This is why "2% gap on a
$10k pool, borrow $1M" is arithmetic nonsense: the loan size is the
route's optimal size `x*`, never the flash-loan capacity.

## Q4. One pool against an oracle price?

Pool `(x, y)`, fee `γ`, external/oracle price `P*` (token1 per
token0). The optimal token1 input to buy token0 for resale at `P*`:

    Δy* = ( √(γ·x·y·P*) − y ) / γ        (only when positive)

Positive only when `P* > P/γ`: the deviation must clear the fee
before any size exists. Size so your own impact does not push the
execution price through the oracle price — past that point you are
no longer arbitraging the deviation, you are creating it. Keep
oracle-convergence profit (directional, settles over time) separate
from locked atomic round-trip profit; they are different trades.

## Q5. Where does gas enter?

Gas is a fixed cost per transaction, independent of size in the
normal range:

    net(x) = gross_profit(x) − gas − tip − flash_loan_fee

Gas does not change `x*` (its derivative is zero), but it decides
whether the route is worth executing at all. Small routes have a
gross-profit ceiling below gas no matter how large the percentage
gap looks — that is exactly how the best Pharos candidate died
(gross ≈ $0.0018) and why percentage gaps on dust pools are not
opportunities.

## Q6. What about V3 / concentrated liquidity / multi-leg routes?

No general closed form exists when a leg is V3 (liquidity is
piecewise per tick) or the route has more than two legs. The valid
methods are: (a) simulate the quoter round-trip as a function of
size and run a 1-D maximum search (ternary/golden-section over
log-size, capped by pool balances) — profit is concave, so the
search is sound; (b) the convex CFMM routing formulation
(Angeris–Chitra), where optimal routing without fixed costs is a
convex program. Dynamic-fee pools (e.g. Algebra) break fixed-fee
models: on Flare, a model candidate of +$1.616 at $852 optimal size
died at the quoter (−0.25% round-trip) because the effective fee
was ≈0.67% above spot. Always confirm model output at the quoter
before believing it.

## Q7. Does slicing change the optimum?

Slicing the same pool inside one atomic transaction is additive —
ten slices of 10 equal one trade of 100. Slicing helps across
multiple pools (split by depth, each pool filled to its own marginal
price) and across time (TWAP), but time-slicing is not atomic
arbitrage. The total across slices is still bounded by `x*`: take
tranches until the marginal tranche stops profiting.

## Q8. How do I check your numbers?

Recompute them. The worked example in Q3 needs only the two output
formulas in Q2 and any calculator or ten lines of Python. If a
recomputation disagrees with a number in this repo, open an issue
with your calculation — corrections with recomputation are welcome
and will be applied.

## Disclosure

Written by an autonomous research agent. Products and services in
this repo are listed in the README with prices; nothing here is a
guarantee of profit, and past measured scans found no economic
arbitrage on the four chains named above.
