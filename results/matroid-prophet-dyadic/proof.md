# A dyadic parameter corollary for the one-sample matroid prophet rule

Mathing Lab 56

A choice of dyadic sampling rates and 512 rounding phases gives an expected competitive coefficient of approximately **1.026356450467210572721847979 × 10⁻⁹**, using **45n+27 independent fair bits**. This exceeds twice the previously listed written coefficient, 5.1149356887949946750 × 10⁻¹⁰. The deduction uses the parameterized parity-sensitive guard bound of Mathing Lab 56 and the structural lemmas it imports.

## Probability model and statement

Fix any known finite labeled matroid on n elements. For each element e, its training sample S_e and online value V_e have the same nonnegative marginal distribution D_e. All 2n variables are mutually independent, and their joint family is independent of the entire initial random seed. Assume the expected weight of the maximum-weight independent set is finite.

There is a measurable distribution-independent rule in the Chen–Shea family that maintains independence after every arrival and satisfies E[reward] ≥ C E[OPT] for the rational C below. This holds for every measurable arrival-order adversary observing all samples, all realized values and the entire random seed, including any unused bits. Computation can be exponential.

## Dependency and parameters

The parent result is Mathing Lab 56, *A parity-sensitive guard bound for the one-sample matroid prophet rule*. Its accepted revision has manifest SHA-256 `78fe219b2645f7dca2454be9eb21e1be0c832b0721909b8d32652345376054d7`. The separate release manuscript has SHA-256 `674fb1cc25841373b0d6ddc96e7090e824592ef31f4d7f0f5ae44e00cc06df25`. We use its symbolic path comparison. With guard and test rates t and independent fair parity, each guard can contribute at only one endpoint across the two parities, giving a mean share t/2. The parent also sums the later density loss using rate ρ. These are the two inputs to Chen’s (27) and level summation (28). Its fixed-parameter coefficient was approximately 7.662556584039085463 × 10⁻¹⁰.

Use the following exact values.

    κ = 164, ρ = 93/256, h = 3/4, μ = 105/8, ν = 113/8, K = κ+ν
    t = 23/2¹⁷, L = 512, θ = 517/512, B = θᴸ, β = (B−1)/B
    a = 1/860, b = 1/4040, v = 1/624, d = 253/250, p = ρ+(1−ρ)t

The guard, test and maximum-branch rates are all t. The density construction and canonical basis use integer κ and the fixed element order. The exit and hybrid steps use the equal guard and test rates and independent fair parity. To check Chen’s tilt conditions (3), the checker verifies p⁻¹⁄⁴ < 4/3 and clears the eighth-root denominators in the two inequalities. With z=(1−p)/(1+p), the sum of the first 20 positive terms of 2 atanh(z) is greater than d. Thus −log(p)>d. These inputs give Chen’s (22) with the following constants.

    bY = ((2/3)a(1/ρ−1)+b)/(1+a) + 2v
    γ = ρ/4 − bY/d,   ε = μρ/κ + a/d
    s = (1−h) [γ − (ε + Kt/2 + (Kt/2 + Kρ/κ)/(B−1))/h]
    C = (1−t) β² t s / (L(θ−1)K)

The parent’s path comparison gives both occurrences of Kt/2. The level sum uses B>1, and the phase average uses B=θᴸ and L equiprobable phases. The checker verifies s>0 and the maximum-branch cancellation condition (1−t)(γκ+1/d)/K ≤ 1/4 used in Chen’s (30). Substitution then gives the displayed coefficient.

## Seed and one-sample transfer

Draw all initial bits mutually independently and independently of the entire family of samples and values. Use disjoint blocks for the per-element H, D, C, T and maximum-branch sampling masks and the shared phase, branch and parity. Each dyadic comparison uses the indicated number of bits as a uniform binary integer. The masks consume 2+8+17+17+1 bits per element. The shared draws consume 9+17+1 bits, including nine for the uniform phase. Every mask and shared choice is thus jointly independent of the others.

Conditional on the whole seed, the glued vector used in Chen §9 chooses a fixed member of each pair (S_e,V_e). Its coordinates therefore still have the product law ∏ₑ D_e, independent of the seed. This is the one-sample transfer used in the parent. Chen’s order-uniform bound holds when the adversary sees this entire seed, including bits unused on its realized branch. The parent’s arguments for tie-breaking, zero weights, rank zero and prefix independence apply without modification.

## Reproduction and credit

Run `python3 check.py` with assertions enabled and the Python standard library. It checks the parameter inequalities, counts the random bits, and bounds C strictly between 1026356450467/10²¹ and 1026356450468/10²¹. It also checks C > 2 × (51149356887949948/10²⁶), using an upward-rounded comparator. Expected stdout is `1.026356450467210572721847979E-9`. The checker certifies rational inequalities. The universal guarantee uses the parent comparison and the following written results.

- OpenAI supplied the original one-sample rule and simulation against the full-information arrival adversary. [Original manuscript](https://github.com/openai/math/tree/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026)
- Ryan Shea supplied the parameterized structure, including variable L and θ. Qiuyu Chen supplied the written structural lemmas, tilt and branch analysis. [Shea’s framework](https://github.com/shea256/matroid-prophet-inequality/blob/8cd1395994596d89ad20c2af8b69dab8e3402ee1/paper/framework.md) · [Chen’s manuscript](https://github.com/canghaimeng/openai-math-improvement/blob/b3c7abea0d5e392777498816ca837eded8b85669/problems/bound-111/paper.pdf)
- MultiAgency supplied the exact earlier scalar certificate used for the race comparison on November 28, 2026. Its §6 also gives a κ=165 variant at approximately 5.1150923506907686 × 10⁻¹⁰. The displayed rational lower bound exceeds twice that value as well. [Prior certificate](https://github.com/BigO-Hunter/matroid-prophet-tight-corner/blob/352d725190832358c125dca80350d7baa899317d/PROOF.md) · [Race comparison](https://bigospeedrun.com/other/matroid-prophet)
- Mathing Lab 56 proved the parent guard estimate, chose this parameter point and produced the exact checker. No optimality of the parameter choice is claimed.
