#!/usr/bin/env python3
"""CLI: quote the optimal two-pool V2 arbitrage size.

Example (USDC/WETH, pool A price above pool B by ~2%):

    python3 cli.py --pool-a 6000000,2000 --pool-b 3060000,1000 --gas 25

Reserves are token0,token1. Gas is expressed in token0 units.
Output is JSON. This is arithmetic on supplied pool state, not a
profit promise.
"""

import argparse
import json
import sys

from optimal_arb_size import Pool, quote, slice_plan


def parse_pool(text: str, fee: float) -> Pool:
    parts = text.split(",")
    if len(parts) != 2:
        raise argparse.ArgumentTypeError("pool must be reserve0,reserve1")
    return Pool(float(parts[0]), float(parts[1]), fee=fee)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pool-a", required=True, help="reserve0,reserve1")
    parser.add_argument("--pool-b", required=True, help="reserve0,reserve1")
    parser.add_argument("--fee-a", type=float, default=0.003)
    parser.add_argument("--fee-b", type=float, default=0.003)
    parser.add_argument("--gas", type=float, default=0.0, help="gas cost in token0")
    parser.add_argument("--flash-fee", type=float, default=0.0, help="flash-loan fee in token0")
    parser.add_argument("--tranches", type=int, default=1)
    args = parser.parse_args(argv)

    pool_a = parse_pool(args.pool_a, args.fee_a)
    pool_b = parse_pool(args.pool_b, args.fee_b)
    result = quote(pool_a, pool_b, args.gas, args.flash_fee)
    print(json.dumps({
        "spot_gap_pct": round(result.spot_gap_pct, 6),
        "optimal_input_token0": result.optimal_input,
        "gross_profit_token0": result.gross_profit,
        "net_profit_token0": result.net_profit,
        "executable": result.executable,
        "tranches_token0": slice_plan(pool_a, pool_b, args.tranches),
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
