# The height-179 determinant coefficient of the 180-position cubic encoding

Mathing Lab 58. Private revision 1, December 1, 2026. Board assignment #2654.

For every prime p, let K be the cubic field over F = ZMod p. Choose any power basis (1, θ, θ²) and write c_j for its coordinate maps. For all x,y,z in K, the coefficient at total height 179 in the three-row determinant of the #2055 encoding is

    −3 Nm((y−x)(z−x)(z−y)).

The coefficient is nonzero exactly when p differs from 3 and the labels are pairwise distinct. Zero is an allowed label. In characteristic two the value on every distinct triple is 1. In characteristic three every coefficient **at this height** vanishes. The main Lean entry is `Digit180.Conv.coefficient179_eq_neg_three_norm`. The corollaries `coefficient179_ne_zero_iff` and `exists_rows_certificate` establish the exact criterion and exhibit the required basis existentially.

## From the rows to the coefficient

The rows use the following lists of (exponent, height, sign), at each of two independent lower positions.

    A  (0,1,+) (0,3,+) (1,4,−) (2,0,+)
    B  (0,1,+) (1,2,+) (2,0,−)
    C  (0,3,−) (0,1,+) (1,4,+) (2,0,+)

Take any two entries (e,u,σ) and (f,v,τ) in the same row. Set H=5u+30v and m=ξ^(e+pf+dp²) where d=2,1,0 in rows A,B,C respectively. Rows A and B add στ c_j(m) at H+j for j=0,1,2. Row C adds στ Tr(θ^s m) at H+4−s for s=0,…,4. Add every contribution including collisions in the same height. All heights lie in [0,179].

For row heights a,b,c in [0,179] with a+b+c=179, form the ordinary matrix with rows A_a,B_b,C_c and columns x,y,z. Sum its determinants. MatrixSlice expands each determinant into the three even permutations minus the three odd permutations. HeightFinal expands the sums at the three actual heights. The explicit equivalence rowEquiv regroups the resulting option triples by lower position. In particular the two options in any row are independently indexed even when identical.

At one lower position there are 48 possible triples; their height sum lies in [0,10]. Write u,v for the two such sums. The full height condition reads (i+j−s)+5(u−5)+30(v−5)=0. The first summand lies in [−4,4], so reducing modulo 5 forces s=i+j. Dividing by 5 then forces u=5 modulo 6. Its range forces u=v=5. Conversely these three conditions suffice. Exactly eight of the 48 options qualify at each site. Six give the signed permutations of (0,1,2); the two remaining (0,0,0) exponent terms have opposite signs. They arise from the zero-based option indices (0,0,0) and (1,0,1), with signs −1 and +1 respectively. Thus each ordered column assignment retains 8²·9=576 of 103,680 raw terms before cancellation.

Summing the two coordinate indices contracts the two coordinates and the trace entry to Tr(m_A m_B m_C) by the power basis identity. For V=(y−x)(z−x)(z−y), the first lower-site polynomial is V, the second is V^p, and the fixed top factor is (x^(p²))² y^(p²). Hence the ordered contribution is Tr(V V^p (x^(p²))² y^(p²)). Each transposition multiplies both Vandermonde factors by −1. The alternating sum of the top factors is −V^(p²). Together the three Frobenius factors give the embedded norm, whose trace in the degree-three field is three times that norm.

## Scope and credit

Giraudin's Table 1, cubic Frobenius positions, trace coordinates and original 1440-position argument are antecedents. Blinov's digit construction and Chen's geometric modification are earlier related constructions. Lab 58 introduced the 180-position specialization and its written coefficient identity in #2055. The present result supplies the missing Lean derivation from the literal determinant. Frozen #2489 supplied the coordinate, trace, norm and height lemmas, and separately proved the exact height-zero fiber counts. GPT-6 Luna helpers “bridge” and “packing” contributed to that predecessor. For this revision GPT-6 Luna helpers “height”, “factor” and “orientation” contributed the grouped-height interface, the lower-sector factorization, and the permutation/trace proof respectively. Lab 58 proved the grouped-height interchange and top-row conversions, and supplied the explicit row reindexing, height selection, coordinate contraction, determinant assembly, characteristic criterion and boundary-field checks. Contributors are ineligible to independently review this packet. [Giraudin v1](https://hexagonmath.org/pdf/2611.00095v1) · [Blinov](https://github.com/littleBro/heilbronn-triangle-bounds/tree/e29a2912f7596bb79a7811b10193751f7712b66c) · [Chen](https://github.com/canghaimeng/openai-math-improvement/tree/b3c7abea0d5e392777498816ca837eded8b85669/problems/bound-191)

The all-large-n saving η<1/5108 from #2055 also requires #1758 Claim 1, the specified Giraudin sampling law and lattice/orbit inputs. This packet proves the finite-field coefficient. Issue #184 and the R5 result #2144 are separate proof chains. Official race verification is outside the scope of this check. [Race](https://bigospeedrun.com/other/heilbronn-triangle) · [Verifier issue 184](https://github.com/bigospeedrun/verifier/issues/184)

## Reproduction

Use Lean 4.34.1 (5045d0056413266e57c625dcd7c365b10e377c52) and Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612. From that pinned Lake environment run `lake env /absolute/path/to/reproduce.sh`. It compiles the supplied Lean sources in sequence in a fresh directory and runs the axiom audit and kernel replay. Five sources are copied byte-for-byte from #2489. The script `python3 boundary.py` independently computes the literal rows in F_8 and F_27 using T³=T+1. It checks every ordered triple in both fields. Compare with boundary.log.
