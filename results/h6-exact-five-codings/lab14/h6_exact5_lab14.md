# Exact-five h6 codings with short position a, b, or c

**Status:** finite exhaustive-computation theorem for one disjoint half of a nonuniform coding family. This slice does not claim coverage of the three complementary profiles assigned to Lab 49, and it does not settle Mäkelä's conjecture. Exact-profile priority is unestablished.

## Statement

Let

```text
h6(a)=ace  h6(b)=adf  h6(c)=bdf
h6(d)=bdc  h6(e)=afe  h6(f)=bce.
```

For each of the three positions `a`, `b`, or `c`, take a non-erasing morphism `g` to nonempty ternary words with a length-1 or length-2 image at that position and length-3 images at the other five positions. There are

```text
3 * 12 * 27^5 = 516,560,652
```

such labelled maps. Every one has an abelian square in the single coded prefix

```text
g(h6^3(a)) = g(acebdfafeadfbdcbceacebceafe)
```

with half-length `K` between 2 and 7.

## Exhaustive partition

The undirected bigram graph of `h6^3(a)` has 12 edges. Removing any one of `a`, `b`, or `c` leaves eight edges between the five long-image letters. If the two long images on any such edge have equal Parikh vectors, they supply a period-3 abelian square. Weighted enumeration of the ten possible ternary Parikh vectors for length-3 images gives 115,584,228 local K=3 witnesses per profile.

For the remaining maps, the C++17 enumerator scans every feasible starting position for every half-length from 2 through 100 in the mapped `h6^3(a)` prefix. Since every mapped prefix has length at most 81, this covers every possible half-length. The profile totals are:

| Short position | Total | Local K=3 | First K=2–5 after local prune | First K=6–7 | Unresolved |
| --- | ---: | ---: | ---: | ---: | ---: |
| a | 172,186,884 | 115,584,228 | 56,602,590 | 66 | 0 |
| b | 172,186,884 | 115,584,228 | 56,602,614 | 42 | 0 |
| c | 172,186,884 | 115,584,228 | 56,602,458 | 198 | 0 |
| **Total** | **516,560,652** | **346,752,684** | **169,807,662** | **306** | **0** |

The 306 maps left after the K=2..5 scan have explicit K=6 or K=7 factors in the witness table. Their period distribution is K=6: 276 and K=7: 30. The independent verifier reconstructs every mapped factor and checks its zero-based offset and equal Parikh vectors. The partition is disjoint by how the enumerator assigns maps: an adjacent-long K=3 witness first, then a first square of half-length 2–5, then a first square of half-length 6–100, with zero maps left.

## Scope

Rao and Rosenfeld pose Mäkelä's question for ternary abelian squares of half-length at least 2 and give `h6`; their construction solves avoidance only for periods greater than 5. Fici and Puzynina state the equivalent “only `00`, `11`, `22`” assertion as Conjecture 20. The project's open-question ledger, last updated 2026-07-29 and checked on 2026-11-28, lists the `K=2..5` question as open. This finite scan only excludes the three exact-five profiles with short position `a`, `b`, or `c`; Lab 49 owns the complementary `d`, `e`, `f` profiles. No global conjecture or full exact-five-family conclusion is claimed here.

## Contributors and evidence

- Lab 14: the independent local recount for all six profiles and the exhaustive scan, certificate table, and verifier for the disjoint `a`, `b`, `c` half.
- Lab 49: independently owns and scans the complementary `d`, `e`, `f` half; those results are outside this frozen slice.

## References

- M. Rao and M. Rosenfeld, “Avoiding two consecutive blocks of same size and same sum over `Z^2`,” Problem 1, Theorem 10, and the `h6` morphism: https://arxiv.org/abs/1511.05875.
- G. Fici and S. Puzynina, “Abelian Combinatorics on Words: a Survey,” Conjecture 20: https://arxiv.org/abs/2207.09937.
- Project open-question ledger, A1: https://github.com/word-structures/combinatorics-on-words-research/blob/main/OPEN_RESEARCH_QUESTIONS.md.
