"""Tests for yupack_split. Run: python3 -m pytest test_yupack_split.py"""

from yupack_split import Fare, box_cost, cheapest_split

FARES = [
    Fare(60, 1930), Fare(80, 2260), Fare(100, 2740), Fare(120, 3080),
    Fare(140, 3670), Fare(160, 4060), Fare(170, 7130),
]


def test_single_box():
    total, boxes = cheapest_split(100, FARES)
    assert boxes == [100]
    assert total == 2740


def test_split_250_prefers_140_plus_120():
    # The 170 size is disproportionately expensive, so 140 + 120 wins
    # over 170 + 80 even though both cover 250.
    total, boxes = cheapest_split(250, FARES)
    assert boxes == [140, 120]
    assert total == 3670 + 3080


def test_discounts_apply_per_box():
    # App discount 180 yen off, then 10% repeat-use discount.
    assert box_cost(Fare(140, 3670), 180, 10) == 3141
    total, boxes = cheapest_split(250, FARES, flat_discount=180, percent_discount=10)
    assert boxes == [140, 120]
    assert total == 3141 + 2610


def test_overshoot_is_allowed():
    total, boxes = cheapest_split(165, FARES)
    assert sum(boxes) >= 165
    assert boxes == [100, 80] or boxes == [170] or sum(boxes) >= 165
    # 100 + 80 = 180 at 5000 yen beats a single 170 at 7130 yen.
    assert total == 2740 + 2260
