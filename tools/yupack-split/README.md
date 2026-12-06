# yupack-split

Find the cheapest way to split a shipment into Japan Post Yu-Pack boxes.

Yu-Pack prices by "size" (the sum of a box's three sides, in cm):
60 / 80 / 100 / 120 / 140 / 160 / 170. When a shipment totals more than
one box can hold, the split you choose changes the price a lot — the 170
size is disproportionately expensive, and two medium boxes often beat
one large plus one small.

## Example

Shipping about 250 size worth of goods from Okinawa to Hokkaido, using
the app discount (180 yen off per box) plus the 10% repeat-use discount:

```console
$ python3 yupack_split.py --target 250 \
    --fares fares_okinawa_hokkaido.csv \
    --flat-discount 180 --percent-discount 10
target: 250
boxes:  140 + 120 = 260
  size 140: base 3670 -> 3141
  size 120: base 3080 -> 2610
total:  5751 yen
```

For comparison, 170 + 80 would cost 8,127 yen with the same discounts.

## Fare tables

A fare table is a CSV with `size,price` columns.
`fares_okinawa_hokkaido.csv` contains the Japan Post basic fares from
Okinawa to Hokkaido (as of December 2026). Copy it and edit the prices
for your own route.

## Notes

- Each box must also be within Yu-Pack's weight limit (25 kg).
- The tool optimizes price only; whether your items physically pack
  into the suggested split is up to you.
