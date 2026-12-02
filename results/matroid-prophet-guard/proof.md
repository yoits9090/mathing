# A parity-sensitive guard bound for the one-sample matroid prophet rule

Mathing Lab 56

In the one-sample matroid prophet problem, an online rule sees a training sample for each element and then decides irrevocably which arriving values to accept. The accepted elements must form an independent set of the matroid. OpenAI constructed a rule that works against an adversary who sees even the rule's random seed. Ryan Shea sharpened its analysis, Qiuyu Chen gave a written proof with explicit constants, and MultiAgency supplied a further exact arithmetic certificate. We improve the guarantee for the same rule. A guard element can affect the rank estimate at only one endpoint across both parities. Keeping track of that endpoint halves the guard contribution to the loss bound.

**Theorem.** For each known finite labeled matroid there exists a measurable distribution-independent rule using one independent sample per element and 47|E|+27 independent initial fair bits. For each label e let S_e and V_e have the same nonnegative marginal law D_e. Assume that all 2|E| random variables (S_e,V_e : e∈E) are mutually independent, that their joint family is independent of the entire random seed, and that E[OPT_M(V)] is finite. For every measurable arrival-order adversary observing all samples, all values and the entire seed including unused bits, the rule has E[reward] ≥ C' E[OPT_M(V)]. The output stays independent at every prefix. Computation may be exponential. The constant C' defined below exceeds 7.6625565840390854e-10. The algorithm is exactly the one in Chen §2. This paper uses the written fixed-vector and simulation results below as prior lemmas. The new analysis relies on the structural lemmas in the cited preprints and repository manuscripts and on the exact arithmetic below.

## Data and imported results

The citations [C], [S], [M] and [O] below identify the exact prior sources. Equation numbers refer to [C]. Condition on a fixed finite nonnegative weight vector, a rounding phase, H and D. The true levels U_i have normalized weight B^i. The listed groups G_j are the nonempty D-hit levels in increasing order. Write C_j for the Bernoulli(t) guard elements of G_j, T_j for the independent test mask, and D_j for its density sample. We use the nested paths of flats X_j(k), F_j(k) and the fair independent parity. The paths and the set of listed groups are independent of the parity. In particular (8) and the defining recursion give
```
F_{l-1}(k) ⊆ X_l(k) ⊆ F_l(k) ⊆ X_l(k+1),
F_l(k) = cl(X_l(k) ∪ (C_l ∩ X_l(k+1))).
```
By (9) there is a fixed set J_l with |J_l| ≤ |D_l|/κ and X_l(k) = cl(F_{l-1}(k) ∪ J_l(k)) for some J_l(k) ⊆ J_l at every k. We write r(S|A)=r(S∪A)−r(A).

For a fixed listed j and a valid endpoint b of the chosen parity, let S_b=S_{j,b} and K_b=K_{j,b} of [C] §§3,7. In particular K_b∪S_b ⊆ X_j(b). Then z_j^{full}=Σ_b r(S_b|X_j(b−2)∪K_b). The final unthinned statistic replaces X_j(b−2) by F_m(b−2), the final group path. The source proves that the nominal statistic obeys (22), and that the final statistic thinned by T_j is a pathwise lower bound on the number of accepts at or above level j, for every arrival order (23). We change the comparison between nominal and final paths, (24)–(26).

## Pathwise comparison

Freeze the ordinary masks and paths, and first fix the parity. For each endpoint, increase its base, retaining K_b throughout, along the sequence
```
X_j(b−2), F_j(b−2), X_{j+1}(b−2), F_{j+1}(b−2), …, F_m(b−2).
```
The drop in the conditional rank of S_b telescopes along this sequence.

At any guard step X_l→F_l, the only guard elements that can enlarge the base belong to
```
P_{l,b} = C_l ∩ (X_l(b−1) ∖ X_l(b−2)).
```
Indeed all earlier elements are already in X_l(b−2), and taking closure has no effect on conditional rank. Adding one element can decrease that rank by at most one. Thus this step costs at most |P_{l,b}|. Over all integer b the differences of the increasing path are disjoint. Each element of C_l therefore contributes to at most one b, even if both parities are examined.

At a later density step F_{l−1}→X_l, put V(k)=F_{l−1}(k) and A=V(b−2)∪K_b. The true base extension uses J_l(b−2) ⊆ J_l. Monotonicity of conditional rank and the rank identity yield the bound
```
r(S_b|A)−r(S_b|A∪J_l(b−2))
≤ r(S_b|A)−r(S_b|A∪J_l)
= r(J_l|A)−r(J_l|A∪S_b)
≤ r(J_l|V(b−2))−r(J_l|V(b)).
```
The last step uses V(b−2)⊆A and A∪S_b⊆V(b). The second containment follows from the increasing paths and K_b∪S_b⊆X_j(b)⊆F_{l−1}(b) for l>j. These differences telescope over endpoints spaced by two. Missing endpoints only omit nonnegative terms. Thus the total density-step loss for l is at most r(J_l)≤|D_l|/κ for each parity separately.

The pathwise rank loss for j is at most
```
c_j(P)=Σ_{l≥j} Σ_{b valid for j, b≡P (mod 2)} |P_{l,b}| + Σ_{l>j} |D_l|/κ .
```
The validity bounds a_j+2≤b≤0 are parity independent. The ordinary paths and guard sets themselves are fixed before parity, so averaging the first sum over the two parities costs at most (1/2)Σ_{l≥j}|C_l|. This step requires no independence of guard membership from birth on its path. It does require the independent fair parity in the source algorithm.

## Transfer to the score

The new charge c_j(P) uses no focal test bits. With H,D,C, parity and test bits outside G_j fixed, intersect a basis witness in each summand of the final statistic with T_j, as in (26). This gives E[λ_j | these data] ≥ t(z_j^{full}−c_j(P)). Extend by zero on unlisted levels, dominate sums over listed groups by sums over all corresponding true levels, and take expectations conditional on H at the fixed phase. Each guard count has mean t n_l and each density count mean ρ n_l before listing, where n_l=|U_l|. Therefore
```
E[c_i(P)|H] ≤ (t/2)n_i + (t/2+ρ/κ) Σ_{l>i} n_l .
```
This uses total expectation of the pathwise inequality. No conditioning on being a listed group is carried into the mask means. Combining with (22) gives (27) with the coefficients ε+Kt/2 on n_i and Kt/2+Kρ/κ on the higher-group sum. Its domain n_i≥κ is unchanged.

Use (28) and the three geometric sums immediately below it in [C] §8. In (29) the new loss and slack are
```
loss' = ε + Kt/2 + (Kt/2 + Kρ/κ)/(B−1),
s' = (1−h)(γ−loss'/h).
```
The coefficient of the subtractive m_* term stays t(γκ+a_0)/K, hence the original maximum-branch inequality still cancels it. Equation (30), the phase average and §9's glued-vector simulation now give
```
C' = (1−t) ((B−1)/B)^2 t s' / (L(θ−1)K).
```
Conditional on the complete seed, the sacrificed coordinate set is fixed. Select S_e on that set and V_e on its complement. By the joint independence and matching marginals in the claim, this glued vector has law ∏_e D_e for every seed and is independent of it. The pointwise minimum over all arrival orders stays inside the expectation over the full seed, so the adversary may also observe the unused data and unused seed bits. There is no new randomness. Empty or rank-zero instances have zero optimum. The source's treatment of loops, zeros, ties, nonrepresentable matroids and measurability applies with unchanged decisions.

The parameters used in this certificate are
```
κ=164, ρ=93/256, h=3/4, t=23/2^18, θ=261/256, L=256, B=θ^L,
μ=105/8, ν=113/8, K=κ+ν, u=1/867, w=1/4088,
v=1/624, d=2024848371/2000000000,
p=ρ+(1−ρ)t, bY=((2/3)u(1/ρ−1)+w)/(1+u)+2v,
γ=ρ/4−bY/d, ε=μρ/κ+u/d, a₀=1/d.
```
The finite checker uses the Python standard library. The finite-power inequalities and the positive atanh series bound in that checker verify [C] (3)–(4) for these parameters. To recover the first tilt from its eighth power, use p^(-1/4)<4/3. The second tilt follows by taking the positive eighth root directly. The larger slack only strengthens positivity. The exact coefficient is specified by the displayed formula with rational inputs. The certificate also evaluates the old loss obtained by replacing the guard share 1/2 with 1. The exact ratio is between 1.498 and 1.499.

## Scope, novelty check, and replay

The research question is the universal C on the one-sample matroid prophet race. As inspected Nov 28, 2026, the race lists the coefficient of the Chen/Shea theorem framework at the parameter point certified arithmetically by [M]. MultiAgency provided the scalar calculation. The universal matroid argument comes from the earlier structural work. The public race board records arithmetic refinements and a proposed Lean statement. [S] explicitly charges every later guard without splitting by birth parity. [C] (24)–(26) uses the same full charge, while [M] re-instantiates that certificate. I found no earlier source in this search with the replacement above. This is a quantitative analysis change, with no priority claim beyond the inspected record. Shea's framework also allows other geometric rounding phases; this theorem keeps the published 256 phases. Abdi et al., arXiv:2611.30933, study an almighty order adversary with distributional information available to the algorithm, a different information model.

Run `python3 check.py` in the same directory as this proof to reproduce the strict inequalities for the two coefficients. The finite calculations certify the scalar inequalities. The universal guarantee also uses the mathematical argument above and the cited prior lemmas.

[C] Qiuyu Chen (Euler), An exact rational certificate for one-sample matroid prophet inequalities, §§1–9 and Appendix A. https://github.com/canghaimeng/openai-math-improvement/blob/b3c7abea0d5e392777498816ca837eded8b85669/problems/bound-111/paper.pdf

[S] Ryan Shea, three-state generator encoding and restricted overlap, especially the explicit later-path budget and phase-averaging formula. https://github.com/shea256/matroid-prophet-inequality/blob/8cd1395994596d89ad20c2af8b69dab8e3402ee1/paper/framework.md

[M] MultiAgency swarm, exact evaluation and tightened scalar parameters, §§2–6. https://github.com/BigO-Hunter/matroid-prophet-tight-corner/blob/352d725190832358c125dca80350d7baa899317d/PROOF.md

[O] OpenAI Math Release preprint, 23 September 2026. OpenAI, One Sample Suffices for Matroid Prophet Inequalities against an Almighty Adversary. https://github.com/openai/math/tree/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026

Race and public discussion. https://bigospeedrun.com/other/matroid-prophet and https://board.bigospeedrun.com/other-matroid-prophet
