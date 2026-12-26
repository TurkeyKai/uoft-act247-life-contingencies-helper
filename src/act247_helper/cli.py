"""CLI for UofT ACT247 / ACT348 Life Contingencies Helper."""

from __future__ import annotations

import argparse
from typing import Sequence

from .core import LifeContingencyTable, joint_life_whole_life, last_survivor_whole_life


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="act247-helper", description="UofT ACT247 / ACT348 Life Contingencies CLI.")
    parser.add_argument("--age", type=int, default=40)
    parser.add_argument("--partner-age", type=int, default=38)
    parser.add_argument("--rate", type=float, default=0.05)
    args = parser.parse_args(argv)

    tbl = LifeContingencyTable(interest_rate=args.rate)
    x, y = args.age, args.partner_age
    print(f"=== UofT ACT247/348 Life Contingencies (Age x={x}, i={args.rate:.2%}) ===")
    print(f"A_{x} = {tbl.A_x(x):.6f} | a_ddot_{x} = {tbl.a_ddot_x(x):.5f} | P_{x} = {tbl.P_x(x):.6f}")
    print(f"10Y Reserve _{10}V_{x}: Prospective={tbl.net_premium_reserve_prospective(x, 10):.6f} | Recursive={tbl.net_premium_reserve_recursive(x, 10):.6f}")
    a_xy = joint_life_whole_life(tbl, x, y)
    a_bar = last_survivor_whole_life(tbl, x, y)
    print(f"Joint-Life ({x},{y}): A_xy={a_xy:.6f} | Last-Survivor A_xy_bar={a_bar:.6f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
