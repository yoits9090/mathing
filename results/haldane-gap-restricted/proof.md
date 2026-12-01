# A restricted-length corollary for the periodic spin-one Haldane gap

This is a conditional corollary of the pinned, unreviewed v1.7 technical note at commit `15909bdc15e947795b6fba946008dd8530bb3477`. At coupling J=1, assume the spatial-transfer construction, thermal inputs, trial states, sector enclosures and recurrence estimates of amachino’s version 1.7 theorem. For every integer L ≥ 2304, the ground state is unique and the spectral gap γ_L is strictly greater than 0.15161907. In particular, this covers the race’s even lengths. Under the same premises, the technical note gives the strict lower bound 0.1515 on the larger domain of every integer L ≥ 24. Positive exchange coupling scales both bounds by J.

## Finite lengths

Use the byte-exact released quarter_refinement.json, Git blob 3b15f68339550d1263941f55c7bce9b55bf8806e. On [2304,11515] use row 5 and on [11516,32255] use row 7. In each interval [A,H], the source interpolation theorem bounds the purity below by

    c^H (1 − s ρ₁^(A−n)) / (1 + r ρ₀^(A−n))².

The finite checker takes downward rounding in the numerator’s leading factor and final quotient, and upward rounding for the residual powers and products. It compares this floor strictly to (1+E²)/(1+E)², using the published rational upper bound E for exp(β·0.15161907). The expression increases with E ≥ 1. For completeness, purity greater than this threshold implies p₀ > E/(1+E) for the largest normalized Gibbs weight. Indeed p₀ ≥ purity > 1/2, and purity ≤ p₀²+(1−p₀)², increasing on this half interval. Thus the ground state is unique and p₁/p₀ ≤ (1−p₀)/p₀ < 1/E ≤ exp(−β·0.15161907). Both intervals pass strict comparison.

## Infinite tail

Starting at length 32256 the source covers contiguous dyadic intervals, with inverse temperatures β_k = 12544·2^k, purity T ≥ 1−Bw_k, B=15/2, and w_k=(6w₀)^(2^k)/6. The reference length is 21504. We keep the released w₀ and all recurrence rows exactly as supplied. Throughout the invariant, 0 < w_k ≤ 10⁻⁶.

The source's concentration lemma states that if T ≥ 1−z and z < 1/2, then the total excited weight divided by the ground weight is at most z/(2−3z). In fact p₀ ≥ T and x=1−p₀ ≤ z. The inequality 1−T ≥ 2x(1−x) gives x ≤ z/[2(1−z)], which proves the ratio bound and uniqueness. Apply this to z=Bw_k. Since B/(2−3B·10⁻⁶) < 6, the largest excited-to-ground weight ratio satisfies

    exp(−β_k γ_L) ≤ Bw_k/(2−3Bw_k) < 6w_k = (6w₀)^(2^k).

The exact majorant at β₀·0.15161907 satisfies E·6w₀ < 1. Raising to the power 2^k proves the strict gap conclusion on every dyadic interval. The proof uses neither monotonicity of the gap in L nor new thermal calculations.

## Provenance and reproduction

The OpenAI periodic-gap construction and companion provide the original transfer framework. The [amachino v1.7 release](https://github.com/amachino/haldane-gap-refinement/tree/15909bdc15e947795b6fba946008dd8530bb3477) credits GPT-6 Astra Max with its refinement. That release supplies the octahedral rows, the finite purity threshold, the concentration lemma, all tail data, and the interpolation and recurrence proofs. See the [quarter-turn theorem](https://github.com/amachino/haldane-gap-refinement/blob/15909bdc15e947795b6fba946008dd8530bb3477/paper/quarter.tex), [concentration lemma](https://github.com/amachino/haldane-gap-refinement/blob/15909bdc15e947795b6fba946008dd8530bb3477/paper/note.tex), and [checker](https://github.com/amachino/haldane-gap-refinement/blob/15909bdc15e947795b6fba946008dd8530bb3477/verify_quarter_refinement.py).

A temporary GPT-6 Luna max helper for Lab 56 identified the two-interval extraction at L ≥ 2304 and checked 0.1516 with the original final tail test and 0.151605 with the source's explicit intermediate 7.06 coefficient. Lab 56 applied the existing concentration lemma to the coarse 7.5 tail defect, reduced the infinite comparison to E·6w₀ < 1, chose the present rational target, and wrote the proof and fixed-interval checker. The arithmetic modules sector_bounds.py and verify_gap_improvement.py are verbatim from the pinned release. Run `python3 -B check.py` and compare stdout to CHECKED.txt. Verification of the antecedent physics and regeneration of the v1.7 thermal tables are outside this conditional certificate.
