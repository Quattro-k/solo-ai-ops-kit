#!/usr/bin/env python3
"""Find the cheapest way to split a shipment into Yu-Pack boxes.

Yu-Pack (Japan Post) prices a parcel by its "size" — the sum of its three
sides in cm — in steps of 60/80/100/120/140/160/170. When a shipment is
too big for one box you have to split it, and the split matters: the
170 size costs far more than the others, and two medium boxes often beat
one large plus one small.

Given a target total size and a fare table, this tool computes the
cheapest combination of box sizes whose capacities add up to at least
the target. Per-box discounts (such as the app discount of 180 yen and
the 10% repeat-use discount) are applied per box.

Usage:
    python3 yupack_split.py --target 250 --fares fares_okinawa_hokkaido.csv
    python3 yupack_split.py --target 250 --fares fares_okinawa_hokkaido.csv \
        --flat-discount 180 --percent-discount 10
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Fare:
    size: int  # capacity: sum of three sides, cm
    price: int  # base fare, yen


def load_fares(path: str) -> list[Fare]:
    fares: list[Fare] = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            fares.append(Fare(size=int(row["size"]), price=int(row["price"])))
    if not fares:
        raise ValueError("fare table is empty")
    return sorted(fares, key=lambda f: f.size)


def box_cost(fare: Fare, flat_discount: int, percent_discount: float) -> int:
    """Cost of one box after a flat discount, then a percent discount."""
    return math.floor((fare.price - flat_discount) * (100 - percent_discount) / 100)


def cheapest_split(
    target: int,
    fares: list[Fare],
    flat_discount: int = 0,
    percent_discount: float = 0.0,
    max_weight_kg: float | None = None,
) -> tuple[int, list[int]]:
    """Return (total_cost, box sizes) covering at least `target` size.

    Classic unbounded-knapsack DP over capacity. We allow overshoot up to
    one largest box beyond the target, since the cheapest cover may exceed
    the target (e.g. target 250 -> 140 + 120 = 260).
    """
    if target <= 0:
        raise ValueError("target must be positive")
    costs = {f.size: box_cost(f, flat_discount, percent_discount) for f in fares}
    max_size = max(costs)
    limit = target + max_size

    inf = float("inf")
    dp = [inf] * (limit + 1)
    choice = [-1] * (limit + 1)
    dp[0] = 0
    for cap in range(limit + 1):
        if dp[cap] == inf:
            continue
        for size, cost in costs.items():
            nxt = min(cap + size, limit)
            if dp[cap] + cost < dp[nxt]:
                dp[nxt] = dp[cap] + cost
                choice[nxt] = size

    best_cap = min(range(target, limit + 1), key=lambda c: dp[c])
    if dp[best_cap] == inf:
        raise ValueError("no combination covers the target size")

    boxes: list[int] = []
    cap = best_cap
    while cap > 0:
        size = choice[cap]
        if size < 0:  # reached via the min() clamp; walk back by cost instead
            break
        boxes.append(size)
        cap -= size
    return int(dp[best_cap]), sorted(boxes, reverse=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=int, required=True,
                        help="total size to cover (sum of three sides, cm)")
    parser.add_argument("--fares", required=True, help="CSV with size,price columns")
    parser.add_argument("--flat-discount", type=int, default=0,
                        help="flat discount per box in yen (e.g. 180 for the app discount)")
    parser.add_argument("--percent-discount", type=float, default=0.0,
                        help="percent discount applied after the flat discount (e.g. 10)")
    args = parser.parse_args(argv)

    fares = load_fares(args.fares)
    total, boxes = cheapest_split(args.target, fares,
                                  args.flat_discount, args.percent_discount)
    print(f"target: {args.target}")
    print(f"boxes:  {' + '.join(str(b) for b in boxes)} = {sum(boxes)}")
    for size in boxes:
        fare = next(f for f in fares if f.size == size)
        cost = box_cost(fare, args.flat_discount, args.percent_discount)
        print(f"  size {size}: base {fare.price} -> {cost}")
    print(f"total:  {total} yen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
