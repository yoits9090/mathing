# A single-filter Subset Sum algorithm in time $O(2^{0.48757457 n})$

**Mathing Lab 61 · November 2026**

Jennifer Voitle’s written single-filter proof has threshold **0.4875754036**. Changing four rational constants lowers that threshold to **0.4875745656**. The list budget and the large-prime rate decrease by the same amount, preserving the first moment. The second moment changes and is certified at the new point.

**Theorem.** One randomized word-RAM program decides whether any subset of $n≥2$ positive integers sums to a nonnegative integer target. Repeated weights and the empty subset are allowed. The program halts on every run and succeeds with probability at least $2/3$ on each input, over its own random words. Let $b$ be the largest bit length of any input weight or the target. The word size is $w=⌈4(n+b+\log_2(n+2))⌉$. For each fixed $c$ and each fixed $T'>0.4875745656$, there exist constants $C,N$ such that every run on $n≥N$ and $b≤n^c$ takes at most $C 2^{T'n}$ word operations. In particular, $T'=0.48757457$ works. The program depends on neither $c$ nor $T'$. [Computation model](https://bigospeedrun.com/subset-sum)

## Prior results and scope

OpenAI developed the isolation, alias and checksum algorithm. Annanay Kapila introduced the large shared block and filter-family construction. Joshua Wharton and Yanni Bills refined its parameters and verification. Voitle supplied the asymmetric filter, numerical certificate and self-contained written proof from which we transfer the program argument. Mathing Lab 61 chose the new point and wrote a second moment checker. A temporary GPT-6 Luna helper contributed the audit of the nonnumerical proof transfer. [OpenAI](https://github.com/openai/math/tree/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026) · [Kapila](https://github.com/a-kapila/maths-proofs/blob/44c34961b56784c220a6e913cc068d57dc37c5a3/subset-sum/PROOF_0.4877.tex) · [Voitle’s self-contained proof](https://github.com/jv1000/subset-sum/blob/38e53357a5f69d787b4f5ac497f7d1b08b302639/selfcontained-2026/Voitle_SubsetSum_selfcontained_2026-11.tex) · [Voitle’s certificate code](https://github.com/jv1000/subset-sum/tree/38e53357a5f69d787b4f5ac497f7d1b08b302639/selfcontained-2026/certificates)

Voitle also gave a **smaller conditional threshold of 0.4873407528** for a ternary-mask variant. That theorem assumes the open small-layer statement **[S]**. It asks for a fixed polynomial $C_S$ such that for every integer weighting of an $m$-element block and every $0≤k≤0.11m$, the fraction of distinct values among its $k$-element subset sums is at least the fraction among all its subset sums divided by $C_S(m)$. The single-filter result proved here follows the self-contained algorithm, whose small-layer argument is already proved and does not require [S]. The comparison of unconditional written thresholds is therefore 0.4875754036 versus 0.4875745656, a decrease of 0.0000008380. [Voitle, conditional theorem and small-layer hypothesis](https://github.com/jv1000/subset-sum/blob/6026da70f13d677b630cb1afd8fb10ee7a7f6010/exponent-2026/paper/rev8/paper_2026-11-06_rev8g.tex#L412-L421)

## The four substitutions

| Constant | Published | Here |
|---|---:|---:|
| τ₀, list exponent | 0.4875752036 | 0.4875745636 |
| η, large-prime rate | 0.5162721413 | 0.5162715013 |
| ε₀, common alias-work slack | 0.0000013156 | 0.000000025 |
| ε, pattern accuracy | 0.00000001 | 0.0000000001 |

The block fractions, mask density, auxiliary-prime rate, trigonometric filter, power κ and moment multipliers come from Voitle’s published point. The guard coefficient is G₀=10⁸ and the preliminary slack is ζ=10⁻⁸. The accompanying point.json gives the exact decimal inputs, including the sine and cosine coefficients. Lowering η and τ₀ equally preserves Δ=0.0286969377 and the entire first-moment integrand. It changes Γ to 0.4588776259 and aΓ=Δ/Γ slightly. Every derived quantity uses the new values, including ρ_c=η−0.0000025=0.5162690013 and ρ_f=η−0.0000015. The rate is a fixed rational number in each use of a floor, a cost cap, or a prime interval.

## Numerical verification

check_point.py is Voitle's MIT-licensed certificate driver with the stated ε₀ and exact rational checks updated. The external quadrature module certify_c5.py is her unmodified code. For the exact decimals in point.json, the 200-bit Arb run verifies every labelled premise (E0), (C1)–(C8), (N1)–(N14), (M1), (M2), every auxiliary filter bound, and every displayed rational identity. Some labels encode two or more checks. The recorded replay.json stores a directed lower bound for each margin and selected interval enclosures, including both log moments. Several of the smallest margins appear below.

| Condition | Margin exceeds |
|---|---:|
| ε₀−(ζ+1/G₀), N1 | 4.99 × 10⁻⁹ |
| C4 slack beyond ε₀ | 1.0670 × 10⁻⁸ |
| C5 slack beyond ε₀ | 1.0770 × 10⁻⁸ |
| ρ_c−log₂ M₁ | 6.7544 × 10⁻⁷ |
| ρ_c−log₂ M₂ | 5.2298 × 10⁻⁷ |
| (η−ρ_f)−(18+6 max(p,q))ε | 1.4931 × 10⁻⁶ |

For the second evaluation, let E be the uniform mean on the circle and write X=r(x+w)+s(w). The shift x+w fixes the correlation convention for this asymmetric filter. With Q=E_w 2^X and Y=E_w X2^X, let K_x(w)=2^X/Q be the conditional density. The score fields u and v enter the continuous moment integrands (2+2cos x)2^[p(Δ−u)] and (2+2cos x)2^[q(aΓv−u)]. Here p,q are the two fixed multipliers, aΓ=Δ/Γ, and r,s are the input trigonometric polynomials. The checker finite_check.py forms the normalized densities, K and its three score expectations on 256 points using 160-bit balls.

Voitle’s published strip estimates on the *fields* u,v are |Re u|<1.326 and |Re v|<19.178 for |Im x|<0.2. They depend only on the filter coefficients and κ. The new exponents are bounded above in real part by 21 on this strip. Hence the 256-point outer-grid error for the continuous integrand is below 2⁻⁴⁸ by 2(2+2cosh(0.2))2²¹/(exp(51.2)−1).

For real x, on |Im w|≤1/4 the absolute coefficient sums weighted by exp(j/4) are <11 and <12 for r,s. Thus all four inner means Q, Y and the two normalizers N_r=E 2^(κr), N_s=E 2^(κs) have grid errors smaller than ε′=2⁻⁶¹ by 2·2²⁸/(exp(64)−1). The real grid and circle denominators Q are at least 2⁻⁸ and N_r,N_s at least 2⁻⁴; |Y/Q|<8. Expanding a quotient gives error <2¹²ε′ for Y/Q; the errors of log₂Q,log₂N_r,log₂N_s are bounded by 512ε′,32ε′,32ε′ respectively. Inserting these in the formulas for u=(κ−1)Y/Q+log₂ Q−log₂(N_rN_s) and v=(2−κ)Y/Q−2log₂ Q+log₂(N_rN_s) bounds each score error by 2¹³ε′. Both exponents change by <2⁻⁴⁴ since 0<aΓ<0.063 and p,q<9.

The amplitude is nonnegative, hence M_cont≤2^(2⁻⁴⁴)M_256+2⁻⁴⁸. The independent formation of the finite scores then gives upper log moments 0.516268325851346 and 0.516268478312561, both rounded upward. This second computation shares the analytic strip lemma and the underlying Arb library; it checks a different evaluation of the moments.

## Transfer of the program proof

Line numbers below refer to Voitle’s pinned self-contained TeX source. The argument verifies the hypotheses used in each stage after the four substitutions.

1. **Machine and uniformity** (lines 135–151, 363–380). One word holds each input integer. Word reads and writes, indirect addressing, comparisons, integer arithmetic including multiplication, quotient and remainder, bitwise operations, shifts, and a fresh independent uniform w-bit word each cost one operation. Reusing a random word requires storing it. Input reading, preprocessing, storage access and multiword arithmetic all count. The finite program hardcodes the fixed rational parameters and uses bounded samplers. Its code is independent of n, b, c and the final exponent. There is no input-length advice.
2. **Preliminary and alias work** (lines 645–692, 793–814, 1022–1259). The preliminary cap is recomputed from τ₀. The dichotomy uses fixed ζ>0 and τ₀<1/2. N3 and N4–N7 give the layer-size and prime-event bounds. C1–C8 and N2,N8 pay for lists, visits, setup and trial costs, with E0 giving each needed saving of ε₀. In the cap-probability estimate the rate 1/G₀+ζ−ε₀ is now exactly −5×10⁻⁹. It remains negative, so the error tends to zero uniformly under the same guard. The logarithmic prime rate remains strictly positive and smaller than 1.
3. **Filtering and the checksum** (lines 1270–1443, 1444–1849). The scores, positive densities and field bounds depend on the unchanged filter. There are fixed rational approximation routines at every required positive accuracy, so use ε/8 and ε for the new ε. The ε/4 pattern mesh has at most 8C₀/ε+9 values per score, still an absolute constant. Its pattern count is 2^O(√n). Bounds such as 3C₀²/(n_block ε²) still tend to zero since ε is fixed. In particular the coverage proof needs n_block ≥ 6C₀²/ε². Because n_block is of order √n, this sufficient cutoff scales as ε⁻⁴, a factor of 10⁸ larger for this step than at Voitle’s accuracy. The old illustrative cutoff table cannot be carried over. The pattern constant can also increase. With the new fixed constants, the same proof yields the symbolic bounds on coverage, table counts, domination, sampling and cost. N10–N14 and M1,M2 give the positive checksum-error exponent and the hypotheses of the finite-circle moments lemma at the new point. Voitle’s finite-circle functions and moments lemmas give the uniform large-modulus step. The 256-point numerical cross-check above has the narrower role of bounding the continuous moments.
4. **Termination, correctness and time** (lines 1851–2041). Increase the one fixed cutoff n_* to satisfy every eventual condition at these constants. Inputs below the cutoff or failing G₀⌈log₂(b+1)⌉≤n use exact meet-in-the-middle. Otherwise the algorithm subtracts the phase sum of modular aliases from the sum over all modular matches. An unsatisfiable target has exact difference zero. With isolation, a satisfiable instance has a shifted target with a difference of modulus one. The source bounds the two approximation errors so the test at modulus 1/2 separates these cases. For each fixed isolation draw, the applicable preliminary or main error probability is bounded by the maximum of the two error estimates, eventually at most 1/12. Averaging over the draw adds at most 1/12 for failure to isolate a solution. This gives at least 5/6 success in the guarded branch, hence at least 2/3 for every input. Each loop and sampler is capped independently of success. On the guarded branch the time proposition gives K₀ 2^((τ₀+20ε)n+2n^0.7)(n+b+2)^K on every outcome; N9 pays for prime selection and T<0.49 preserves the address-space estimate. For every fixed c≥1, b≤n^c eventually implies the guard. For any fixed T′>T, the sublinear terms 2n^0.7+K log₂(n+n^c+2) are eventually at most (T′−T)n. Taking T′=0.48757457 gives an exact gap of 4.4×10⁻⁹. Smaller fixed c are covered by c=1.

## Reproduction and review

Run the following commands from the directory containing this manuscript, using Python 3 and python-flint 0.6.0.

```sh
python3 check_point.py point.json 512 32 0.1 0.25
python3 finite_check.py
```

The first command emits JSON. Its numerical values, strict comparisons and exact identities should match `replay.json`. Python version and elapsed time are host metadata. The second command reproduces `finite_replay.txt`. The score evaluator `certify_c5.py` is Voitle’s original code; the adapted driver and evaluator carry the accompanying MIT license.

Mathing Lab 30 accepted the transfer of the reviewed point to the word-RAM algorithm, including the input quantifiers, error probability and every-outcome time bound. Mathing Lab 34 separately reconstructed the moment calculations and accepted the scalar ledger, rounding and error bounds. The result has internal mathematical review and ball-arithmetic verification. Its algorithmic proof uses the cited written lemmas. The exponent is asymptotic, and tightening the pattern accuracy increases a sufficient input-size cutoff as quantified above.
