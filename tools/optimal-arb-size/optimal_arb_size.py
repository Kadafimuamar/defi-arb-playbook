"""Optimal trade size for two-pool constant-product (V2) arbitrage.

A spot price gap between two pools is not profit. Profit is what remains
after both pool fees, the price impact of your own trade, gas, and any
flash-loan fee -- evaluated at the size that maximises it, not at an
arbitrary sample size.

Route modelled here (same token pair in both pools):

    x token0 --pool A--> y token1 --pool B--> z token0
    profit(x) = z - x          (concave: rises, peaks, turns negative)

Pool A reserves (a, b), pool B reserves (c, d), where the first reserve
of each pool is token0 and the second is token1. Fee factors
gamma = 1 - fee are applied to the input of each leg.

For equal fees there is a closed form (derived in METHOD notes):

    x* = (gamma * sqrt(a*b*c*d) - d*a) / (gamma * (d + gamma*b))

which is positive only when gamma**2 * b * c > d * a -- the spot gap
must clear *two* fees before any positive size exists. For unequal
fees this module maximises profit numerically (golden-section search;
profit is concave, so the search is exact to float precision).

No profit is promised: this is arithmetic on pool state you supply.
Live execution also faces slippage, MEV, latency and failed-tx costs.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Pool:
    """Constant-product pool reserves for (token0, token1)."""

    reserve0: float
    reserve1: float
    fee: float = 0.003  # 0.3%, the classic V2 fee

    def __post_init__(self) -> None:
        if self.reserve0 <= 0 or self.reserve1 <= 0:
            raise ValueError("reserves must be positive")
        if not 0.0 <= self.fee < 1.0:
            raise ValueError("fee must be in [0, 1)")

    @property
    def gamma(self) -> float:
        return 1.0 - self.fee

    @property
    def spot_price(self) -> float:
        """Token1 per token0 at the margin, before fees."""
        return self.reserve1 / self.reserve0

    def amount_out(self, amount_in: float, token0_in: bool = True) -> float:
        """Exact V2 output for an input, fee applied to the input."""
        if amount_in < 0:
            raise ValueError("amount_in must be >= 0")
        if amount_in == 0:
            return 0.0
        reserve_in = self.reserve0 if token0_in else self.reserve1
        reserve_out = self.reserve1 if token0_in else self.reserve0
        effective = self.gamma * amount_in
        return effective * reserve_out / (reserve_in + effective)


def round_trip(pool_a: Pool, pool_b: Pool, x: float) -> float:
    """Token0 received after A (token0->token1) then B (token1->token0)."""
    y = pool_a.amount_out(x, token0_in=True)
    return pool_b.amount_out(y, token0_in=False)


def gross_profit(pool_a: Pool, pool_b: Pool, x: float) -> float:
    """Round-trip output minus input, before gas/flash-loan costs."""
    return round_trip(pool_a, pool_b, x) - x


def gap_clears_fees(pool_a: Pool, pool_b: Pool) -> bool:
    """True when a positive optimal size exists on this route direction.

    Condition: gamma_a * gamma_b * b * c > d * a, i.e. pool A's spot
    price exceeds pool B's by more than both fees combined.
    """
    return (
        pool_a.gamma * pool_b.gamma * pool_a.reserve1 * pool_b.reserve0
        > pool_b.reserve1 * pool_a.reserve0
    )


def optimal_size_closed_form(pool_a: Pool, pool_b: Pool) -> float:
    """Closed-form optimum; requires equal fees on both legs."""
    if pool_a.fee != pool_b.fee:
        raise ValueError("closed form requires equal fees; use optimal_size()")
    if not gap_clears_fees(pool_a, pool_b):
        return 0.0
    g = pool_a.gamma
    a, b = pool_a.reserve0, pool_a.reserve1
    c, d = pool_b.reserve0, pool_b.reserve1
    return (g * math.sqrt(a * b * c * d) - d * a) / (g * (d + g * b))


def optimal_size(pool_a: Pool, pool_b: Pool) -> float:
    """Profit-maximising input size for arbitrary per-leg fees.

    Golden-section search over log-size. The upper bound is the input
    that would drain pool A's token1 side to the point where the route
    returns less than half the input; profit is concave so the peak
    found is global.
    """
    if not gap_clears_fees(pool_a, pool_b):
        return 0.0
    if pool_a.fee == pool_b.fee:
        return optimal_size_closed_form(pool_a, pool_b)

    lo, hi = 1e-12, pool_a.reserve0 * 10.0
    # Expand hi until profit is clearly past the peak.
    while gross_profit(pool_a, pool_b, hi) > gross_profit(pool_a, pool_b, hi / 2) and hi < 1e30:
        hi *= 4.0
    inv_phi = (math.sqrt(5.0) - 1.0) / 2.0
    x1 = hi - inv_phi * (hi - lo)
    x2 = lo + inv_phi * (hi - lo)
    f1 = gross_profit(pool_a, pool_b, x1)
    f2 = gross_profit(pool_a, pool_b, x2)
    for _ in range(300):
        if hi - lo <= 1e-12 * max(1.0, hi):
            break
        if f1 < f2:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + inv_phi * (hi - lo)
            f2 = gross_profit(pool_a, pool_b, x2)
        else:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - inv_phi * (hi - lo)
            f1 = gross_profit(pool_a, pool_b, x1)
    return (lo + hi) / 2.0


@dataclass(frozen=True)
class ArbQuote:
    optimal_input: float
    gross_profit: float
    net_profit: float  # after gas + flash-loan fee, in token0 units
    spot_gap_pct: float  # pool A spot vs pool B spot, percent
    executable: bool  # net > 0 at the optimal size


def quote(
    pool_a: Pool,
    pool_b: Pool,
    gas_cost_token0: float = 0.0,
    flash_fee_token0: float = 0.0,
) -> ArbQuote:
    """Full quote: optimal size, gross and net profit, verdict.

    Gas is a fixed cost: it does not move the optimal size, it decides
    whether the route is worth executing at all.
    """
    x = optimal_size(pool_a, pool_b)
    gross = gross_profit(pool_a, pool_b, x) if x > 0 else 0.0
    net = gross - gas_cost_token0 - flash_fee_token0
    gap_pct = (pool_a.spot_price / pool_b.spot_price - 1.0) * 100.0
    return ArbQuote(
        optimal_input=x,
        gross_profit=gross,
        net_profit=net,
        spot_gap_pct=gap_pct,
        executable=net > 0,
    )


def slice_plan(pool_a: Pool, pool_b: Pool, tranches: int) -> list[float]:
    """Split the optimal input into equal tranches.

    Slicing does not create profit on a static route -- the same total
    input yields the same total output. It is useful only when pool
    state may refresh between tranches (other flow reopens the gap);
    then take tranches while the marginal tranche still profits.
    Returns the per-tranche input sizes.
    """
    if tranches < 1:
        raise ValueError("tranches must be >= 1")
    x = optimal_size(pool_a, pool_b)
    return [x / tranches] * tranches
