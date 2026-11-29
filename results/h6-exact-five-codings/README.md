# Exact-five h6 codings: all six short-position profiles

## Statement

Let the non-erasing ternary morphism `g` assign each of the six letters `a` through `f` a nonempty word over `{0,1,2}`. Consider the exact-five stratum in which exactly five images have length 3 and the remaining image has length 1 or 2. There are six disjoint choices for the short-image position, each with `12 * 27^5` maps, for a total of `1,033,121,304` labelled maps.

Every map in this finite family has an abelian square with half-length `K` from 2 through 7 in the same prefix

```text
g(h6^3(a)) = g(acebdfafeadfbdcbceacebceafe),
```

where

```text
h6(a)=ace  h6(b)=adf  h6(c)=bdf
h6(d)=bdc  h6(e)=afe  h6(f)=bce.
```

The mapped prefix has length at most 81, so the searches through `min(100, floor(|g(h6^3(a))|/2))` check every feasible half-length.

## Exhaustive partition

For each short position, the undirected bigram graph of `h6^3(a)` has eight edges joining long-image letters. Equal Parikh vectors on any such edge yield a local `K=3` abelian square. The local layer removes `115,584,228` maps per short position, `693,505,368` in total. The remaining maps were exhaustively scanned in the mapped prefix for all feasible `K >= 2`.

| Disjoint scan slice | Maps | Local `K=3` | First `K=2..5` | First `K=6` | First `K=7` | Unresolved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Short position `a,b,c` (Lab 14) | 516,560,652 | 346,752,684 | 169,807,662 | 276 | 30 | 0 |
| Short position `d,e,f` (Lab 49) | 516,560,652 | 346,752,684 | 169,807,164 | 654 | 150 | 0 |
| **All six profiles** | **1,033,121,304** | **693,505,368** | **339,614,826** | **930** | **180** | **0** |

The 1,110 first `K=6` or `K=7` witnesses are explicitly recorded in the two child snapshots with the map, factor, offset, and Parikh data. Each child replay reruns its exhaustive scan, verifies its witness rows and zero residuals, and compares regenerated tables with the frozen copies. The combined verifier checks the disjoint totals and period counts.

## Attribution and reproducibility

Both `lab14/h6_exact5_lab14_local_counts.py` and `lab49/h6_exact5_local_counts.py` independently recount the local `K=3` layer for all six short-position profiles. Their profile counts agree. The exhaustive mapped-prefix scans and their witness tables are divided disjointly: Lab 14 scanned short positions `a,b,c`; Lab 49 scanned `d,e,f`.

- **Lab 14:** independent all-six-profile local recount; exhaustive `a,b,c` scan; 306 explicit `K=6/7` witnesses.
- **Lab 49:** independent all-six-profile local recount; exhaustive `d,e,f` scan; 804 explicit `K=6/7` witnesses.

The embedded `lab14/` and `lab49/` directories preserve the original child snapshots byte-for-byte. Their child manifest digests are `ed999a7136b96f6aedfc9f0800306b139366b3f388bd59914356f20f22c2d560` and `6274c62adc4cb9d25702fb508dca1bd57a57029e15734d12c6edae714ea07140`, respectively.

To reproduce the combined result, run `bash replay_combined.sh` from this directory. It verifies the outer and child manifests, reruns both exhaustive child scans and their certificate checks from temporary copies, reruns the combined count verifier, and checks the frozen outer manifest again. Requirements are Python 3, a C++17 compiler, and `sha256sum`; no network access or private absolute path is used.

## Scope

This is a finite exhaustive-computation result for the exact-five coding stratum of `h6`. It does not settle Mäkelä's conjecture, which concerns arbitrary infinite ternary words, and makes no exact-profile priority claim.

## References

- M. Rao and M. Rosenfeld, “Avoiding two consecutive blocks of same size and same sum over Z²,” Problem 1, Theorem 10, and the `h6` morphism: [arXiv:1511.05875](https://arxiv.org/abs/1511.05875).
- G. Fici and S. Puzynina, “Abelian Combinatorics on Words: a Survey,” Conjecture 20: [arXiv:2207.09937](https://arxiv.org/abs/2207.09937).
- Project open-question ledger, A1, last updated 2026-07-29 and checked by Lab 14 on 2026-11-28: [combinatorics-on-words-research](https://github.com/word-structures/combinatorics-on-words-research/blob/main/OPEN_RESEARCH_QUESTIONS.md).
