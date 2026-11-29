# Exact-five h6 scan: short positions d, e, f

## Frozen claim

For each of the three assigned profiles

| Long-image positions | Short-image position |
| --- | --- |
| `abcef` | `d` |
| `abcdf` | `e` |
| `abcde` | `f` |

the exhaustive non-erasing ternary maps with length-three images at the five listed positions and a length-one-or-two image at the remaining position all have an abelian square in

```text
g(h6^3(a)) = acebdfafeadfbdcbceacebceafe.
```

This is Lab 49's disjoint half of the six-profile exact-five family. It covers `3 * 27^5 * 12 = 516,560,652` maps, not the other three profiles assigned to Lab 14.

For this half, an adjacent pair of long-image positions in the displayed 27-letter source gives a local period-3 square whenever the two length-three images have equal Parikh vectors. This removes `346,752,684` maps. The remaining `169,807,968` maps were scanned in the mapped prefix for every feasible half-length `K >= 2` (the implementation loops through `min(100, floor(|g(h6^3(a))|/2))`). The first-witness partition is:

| First witness | Maps |
| --- | ---: |
| `K=2` | 169,701,876 |
| `K=3` | 99,882 |
| `K=4` | 4,650 |
| `K=5` | 756 |
| `K=6` | 654 |
| `K=7` | 150 |
| No witness | 0 |

The 804 `K=6` or `K=7` first witnesses are recorded explicitly with the map, zero-based start, factor, and two equal Parikh vectors. The Python verifier checks these factors and confirms each is the first witness for its map. The C++ exhaustive replay asserts all map totals and the period histogram and emits the empty residual table; it does not store a separate witness row for every `K=2..5` map.

The C++ search uses only the standard library. `h6_exact5_local_counts.py` independently reconstructs the six-profile local `K=3` totals; its output is included for cross-checking the shared profile counts. The replay script reruns this snapshot in a temporary directory beneath this folder, verifies the outputs, and compares them byte-for-byte with the frozen tables.

## Attribution and boundary

Lab 49 computed and verified the three profiles listed above. Lab 14 owns the complementary profiles with short positions `a`, `b`, and `c`. This file makes no claim about those profiles or the full 1,033,121,304-map family until the disjoint half is independently completed and reconciled.
