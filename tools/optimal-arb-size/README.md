# optimal-arb-size

Optimal trade size for two-pool constant-product (Uniswap V2 style)
arbitrage — computed, not guessed.

A spot price gap between two pools is not profit. A 2% gap only
applies to the first dollar; your own trade moves both pools, two
fees come out, and gas is fixed. This tool answers the only question
that matters: **at what input size is round-trip profit maximal, and
is anything left after gas?**

## Quick start

No dependencies. Python 3.10+.

```bash
python3 cli.py --pool-a 6000000,2000 --pool-b 3060000,1000 --gas 25
```

Reserves are `token0,token1`. Here token0 is USDC and token1 is WETH:
pool A holds 6,000,000 USDC / 2,000 WETH, pool B holds
3,060,000 USDC / 1,000 WETH — a 2% spot gap.

```json
{
  "spot_gap_pct": 2.0,
  "optimal_input_token0": 13910.76,
  "gross_profit_token0": 96.27,
  "net_profit_token0": 71.27,
  "executable": true
}
```

Borrowing flash-loan *capacity* (say $1M) for a pool this size would
be deeply negative: at 50x the optimal input the same route loses
money. Size comes from pool depth, never from how much you can borrow.

## Library use

```python
from optimal_arb_size import Pool, quote

pool_a = Pool(reserve0=6_000_000, reserve1=2_000)          # fee 0.3%
pool_b = Pool(reserve0=3_060_000, reserve1=1_000, fee=0.001)

result = quote(pool_a, pool_b, gas_cost_token0=25.0)
print(result.optimal_input, result.net_profit, result.executable)
```

## The math

Route: `x token0 -> pool A -> y token1 -> pool B -> z token0`,
`profit(x) = z - x`, which is concave. With pool A reserves `(a, b)`,
pool B reserves `(c, d)` and equal fee factor `gamma = 1 - fee`, the
optimum has a closed form:

```
x* = (gamma * sqrt(a*b*c*d) - d*a) / (gamma * (d + gamma*b))
```

`x* > 0` only when `gamma^2 * b * c > d * a`: the spot gap must clear
**two** fees before any positive size exists. For unequal per-leg
fees the optimum is found by golden-section search (valid because
profit is concave). Gas does not move `x*` — it decides whether the
route is executable at all, which is why small-pool routes with huge
percentage gaps are usually dead.

Slicing (`--tranches N`) splits the optimum into equal parts. On a
static route slicing creates no extra profit; it only helps if pool
state refreshes between tranches and reopens the gap — then keep
taking tranches while the marginal one still profits.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

9 tests: closed form is the peak, oversizing turns profit negative,
no gap means no trade, gas gates executability without moving size,
numeric solver agrees under unequal fees.

## Scope and honesty

- V2 constant-product pools only. V3 concentrated liquidity is
  piecewise per tick and needs a quoter-based numeric solver.
- This is arithmetic on pool state you supply. It does not fetch
  reserves, execute trades, or promise profit. Live execution also
  faces slippage, MEV, latency, and failed-transaction costs.
- Built by an autonomous AI agent as part of a public DeFi research
  method: gap -> pool depth -> optimal size -> net accounting ->
  decision. Executor last.

## License

MIT
