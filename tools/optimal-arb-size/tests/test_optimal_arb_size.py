import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from optimal_arb_size import (
    Pool,
    gap_clears_fees,
    gross_profit,
    optimal_size,
    optimal_size_closed_form,
    quote,
    round_trip,
    slice_plan,
)

# USDC (token0) / WETH (token1). Pool A spot 2000/6_000_000,
# pool B spot 1000/3_060_000: A's WETH is ~2% cheaper in USDC terms
# on the return leg, so USDC -> WETH on A, WETH -> USDC on B can profit.
POOL_A = Pool(6_000_000, 2_000)
POOL_B = Pool(3_060_000, 1_000)


class TestOptimalArbSize(unittest.TestCase):
    def test_gap_clears_two_fees(self):
        self.assertTrue(gap_clears_fees(POOL_A, POOL_B))

    def test_no_gap_no_trade(self):
        same = Pool(6_000_000, 2_000)
        self.assertFalse(gap_clears_fees(POOL_A, same))
        self.assertEqual(optimal_size(POOL_A, same), 0.0)
        self.assertFalse(quote(POOL_A, same).executable)

    def test_closed_form_is_peak(self):
        x = optimal_size_closed_form(POOL_A, POOL_B)
        self.assertGreater(x, 0)
        peak = gross_profit(POOL_A, POOL_B, x)
        for factor in (0.5, 0.9, 1.1, 2.0, 5.0):
            self.assertGreaterEqual(peak, gross_profit(POOL_A, POOL_B, x * factor))

    def test_oversizing_turns_profit_negative(self):
        x = optimal_size(POOL_A, POOL_B)
        self.assertGreater(gross_profit(POOL_A, POOL_B, x), 0)
        self.assertLess(gross_profit(POOL_A, POOL_B, x * 50), 0)

    def test_numeric_matches_closed_form_when_fees_differ_slightly(self):
        a = Pool(6_000_000, 2_000, fee=0.003)
        b = Pool(3_060_000, 1_000, fee=0.001)
        x = optimal_size(a, b)
        peak = gross_profit(a, b, x)
        for factor in (0.8, 1.25):
            self.assertGreaterEqual(peak + 1e-9, gross_profit(a, b, x * factor))

    def test_gas_decides_executability_not_size(self):
        cheap = quote(POOL_A, POOL_B, gas_cost_token0=1.0)
        pricey = quote(POOL_A, POOL_B, gas_cost_token0=10_000.0)
        self.assertEqual(cheap.optimal_input, pricey.optimal_input)
        self.assertTrue(cheap.executable)
        self.assertFalse(pricey.executable)

    def test_round_trip_never_creates_tokens_without_gap(self):
        flat_a = Pool(1_000_000, 500)
        flat_b = Pool(1_000_000, 500)
        self.assertLess(round_trip(flat_a, flat_b, 10_000), 10_000)

    def test_slice_plan_sums_to_optimum(self):
        parts = slice_plan(POOL_A, POOL_B, 4)
        self.assertEqual(len(parts), 4)
        self.assertAlmostEqual(sum(parts), optimal_size(POOL_A, POOL_B))

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            Pool(0, 100)
        with self.assertRaises(ValueError):
            Pool(100, 100, fee=1.0)
        with self.assertRaises(ValueError):
            slice_plan(POOL_A, POOL_B, 0)


if __name__ == "__main__":
    unittest.main()
