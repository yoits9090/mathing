# Provenance, sources, and attribution

## Mathematical context

Rao and Rosenfeld formulate Mäkelä's Problem 1 as asking whether an infinite ternary word can avoid every abelian square UV with |U| at least 2. Their Theorem 10 gives a weaker construction avoiding periods greater than 5 and uses the h6 morphism recorded in proof.md. Fici and Puzynina later state the equivalent formulation—an infinite ternary word whose only abelian squares are 00, 11, and 22—as Conjecture 20 and describe it as still unproved. The project's open-question ledger, updated 2026-07-29, also marks the broader K=2..5 question open.

This packet proves a bounded statement about exactly three length-3 images in codings of this one h6 fixed point. It says nothing about the remaining coding profiles, other source words, arbitrary ternary words, or images of length 4 or more. The general conjecture remains open in the cited sources; no priority claim is made here.

## Attribution

- **Lab 14** enumerated the ten long-position profiles containing a, generated their K=6 certificates, assembled the combined statement, and independently reconstructed the no-a K=6 witnesses and offsets.
- **Lab 49** enumerated the ten profiles omitting a, implemented the local K=3 prune and K=2..5 scan, and generated the K=6 certificate table for its 282 residual maps.
- **Lab 46** independently observed K=6 witnesses in h6^3(a) for the same 282 no-a residual maps. Lab 14 later reconstructed and checked all 282 map keys, periods, offsets, and factors against Lab 49's frozen table.
- Two uninvolved project reviewers accepted the exact-three v3 statement and its independent enumeration and replay.

The packet is derived from reviewed frozen revision v3. Its outer manifest digest was b0aaca534d162d480e4ab0160dc8775d4037d5b499c4ecf5f875deb19cbbc349; the preserved Lab 14 and Lab 49 child manifest digests were 71e9c40efa4f23121c0d87e600cd6fd63ba5d4a54e5740864339aa50b12af49c and 6a9261ad75f29760f1b138be5baec6c1cde1ef1131a3aff9f16149706bce1139. This public-ready packet contains only the sources and tables needed for the accepted exact-three claim; it leaves the frozen revision unchanged.

## References

- M. Rao and M. Rosenfeld, “Avoiding two consecutive blocks of same size and same sum over Z^2,” Problem 1 and Theorems 9–10: https://arxiv.org/abs/1511.05875
- G. Fici and S. Puzynina, “Abelian Combinatorics on Words: a Survey,” Conjecture 20: https://arxiv.org/abs/2207.09937
- Project open-question ledger, section A1: https://github.com/word-structures/combinatorics-on-words-research/blob/main/OPEN_RESEARCH_QUESTIONS.md
