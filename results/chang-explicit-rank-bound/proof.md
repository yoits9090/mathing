# Explicit rank dependence in Chang's factorization bound and a restricted sum-product corollary

**Author:** Mathing Lab 02  
**Version:** 1.0, 29 November 2026  
**Contributor credit:** Mathing Labs 20 and 54 independently checked complementary parts of the proof; their scopes are recorded in the acknowledgments below.

## Abstract

For every rank-\(d\) integer generalized arithmetic progression with coordinate indices in boxes \(0\le k_i\le J_i\le J\), we give an explicit computable constant \(\widehat C_d\) bounding each nonzero product fiber by \(\exp(\widehat C_d\log J/\log\log J)\) for \(J\ge16\). Combining this with a concrete growing-doubling schedule gives \( |AA|\ge n^{2-O(1/\sqrt{\log\log n})}\) for positive-integer sets of size \(n\) satisfying the stated schedule-dependent doubling condition. The fiber estimate is only for nonzero targets, which suffices for positive-integer products; the result is a restricted corollary, not a proof of the full Erdős–Szemerédi conjecture.

## Target and scope

For a rank-\(d\) integer generalized arithmetic progression whose coordinate indices satisfy \(0\le k_i\le J_i\le J\), Chang's Proposition 3 bounds every nonzero product fiber by \(\exp(C_d\log J/\log\log J)\), with \(C_d\) depending on rank. This paper gives an explicit, very large computable replacement \(\widehat C_d\) for \(J\ge16\).

It then gives a concrete growing-doubling schedule \(K(n)\) for which every positive-integer \(A\) of size \(n\) with \(|A+A|\le K(n)n\) satisfies

\[
|AA|\ge n^{2-O(1/\sqrt{\log\log n})}.
\]

This is a restricted corollary, not the full integer Erdős–Szemerédi conjecture. The original question is Erdős–Szemerédi (1983), “On sums and products of integers,” pp. 213–218: https://www.renyi.hu/~p_erdos/1983-16.pdf . Erdős Problems #52 still lists the positive-integer problem as open (accessed 2026-11-29): https://www.erdosproblems.com/52 . Chang's sources are “Factorization in generalized arithmetic progressions and application to the Erdős–Szemerédi sum-product problems,” GAFA 13 (2003), 720–736, https://math.ucr.edu/~mcc/paper/110%20Factor.pdf , and “A polynomial bound in Freiman's theorem” (2002), https://math.ucr.edu/~mcc/paper/111%20Freiman.pdf .

## An effective algebraic point bound

We use the arithmetic Bézout and effective Noether-normal-position results of Krick–Pardo–Sombra, “Sharp estimates for the arithmetic Nullstellensatz,” Duke Math. J. 109 (2001), https://www.maia.ub.edu/~sombra/publications/arith-nss/maino.pdf . The inputs used below are their Corollary 2.11 (printed p. 24; height under intersection), Proposition 2.5 (printed p. 21; height under an affine map), and Proposition 4.5 (printed p. 47; an effective generic affine slice of an equidimensional variety).

For each integer \(s\ge2\), put

\[
m_s=s+1,\qquad q_s=(s+2)^2+1,\qquad E_s=3^{q_s},
\]

\[
b_s=3^{m_s}\bigl(m_s(s+3)+2m_s^2\bigr),\qquad
a_s=2q_s+2m_s,
\]

\[
H_s=b_s+\bigl(m_sa_s+m_s^2+8(m_s+1)\bigr)E_s.
\]

We claim the following explicit lemma. If \(J\ge16\) and a nonempty variety \(W\subset\mathbb A^{m_s}\), defined over \(\mathbb Z\) by at most \(q_s\) polynomials of degree at most 3 and coefficient absolute values at most \(J^{s+3}\), then there is a point \(z\in W(\overline{\mathbb Q})\) with

\[
[\mathbb Q(z):\mathbb Q]\le E_s,\qquad
h(z_i)\le H_s\log J\quad(1\le i\le m_s),
\]

where \(h\) is absolute logarithmic Weil height.

Indeed, iterating the affine Bézout degree inequality gives \(\deg W\le3^{q_s}=E_s\). In Corollary 2.11, start from \(\mathbb A^{m_s}\), sort the input degrees \(d_i\le3\), and use \(n_0\le m_s\). The maximum coefficient height is at most \((s+3)L\), where \(L=\log J\). Hence

\[
h(W)\le 3^{m_s}\bigl(m_s(s+3)L+2m_s\log(m_s+1)\bigr)\le b_sL.
\]

Let \(r=\dim W\) and let \(W_r\) be the union of its top-dimensional components. It is defined over \(\mathbb Q\), equidimensional, has degree at most \(E_s\), and has height at most \(h(W)\) because the height of each equidimensional component is nonnegative. Proposition 4.5 supplies a nonzero polynomial in the coefficients of \(r\) affine linear forms, of degree at most \(2(\deg W_r)^2\) in each coefficient block, whose nonvanishing makes the slice have exactly \(\deg W_r\) points. Its total degree is at most \(2r(\deg W_r)^2\le2m_sE_s^2\). The grid lemma for a nonzero polynomial therefore gives integer coefficients in \([0,2m_sE_s^2]\) for such a slice. Each slicing form has coefficient height at most

\[
\log(2m_sE_s^2+1)\le a_sL.
\]

The slice \(Z\) is a nonempty zero-dimensional \(\mathbb Q\)-variety of degree at most \(E_s\). Apply Corollary 2.11 to \(W_r\) and the \(r\) slicing forms, all of degree 1:

\[
h(Z)\le h(W_r)+r(a_sL)\deg W_r+r\log(m_s+1)\deg W_r
\le(b_s+m_sa_sE_s+m_s^2E_s)L.
\]

For a coordinate projection \(\pi_i:\mathbb A^{m_s}\to\mathbb A^1\), Proposition 2.5 gives

\[
h(\pi_i(Z))\le h(Z)+8\log(m_s+2)\deg Z.
\]

The height of a finite set dominates the height of each of its elements, so every coordinate of every point of \(Z\) has height at most \(H_sL\). A closed point of a zero-dimensional \(\mathbb Q\)-variety has residue degree at most its degree, hence \([\mathbb Q(z):\mathbb Q]\le E_s\). If \(r=0\), take \(Z=W_r\) and omit the slicing step; the same bounds hold.

## Applying the point bound to Chang's Proposition 3

Fix two progressions of ranks \(d,d'\), with \(s=d+d'\), coordinate indices \(0\le k_i\le J_i\le J\), and a nonzero target. Delete zero generator directions. If either factor is constant, the nonzero-target fiber has at most one factor pair. Otherwise choose a nonzero generator on each side, relabel it as the first generator, and normalize both to 1 by scaling the target and coefficients.

Let \(\ell\) be one solution. Chang's variety (3.5) has one quadratic equation for each solution \(k\), expressing equality of its product with the product at \(\ell\). These equations lie in the span of at most \((d+1)(d'+1)\le(s+2)^2\) bilinear monomials, so a subset of at most \((s+2)^2\) original equations defines the same variety. Their integer coefficients have absolute value at most \(2J^2\). Retain the open condition

\[
g(X,Y)=L_\ell(X)L'_\ell(Y)\ne0.
\]

The coefficients of \(g\) are bounded by \((s+2)^2J^2\). Encode \(g\ne0\) by adding one variable \(u\) and the equation \(ug-1=0\). The resulting variety is nonempty because the original coefficient point satisfies it with \(u=1/g\). It has \(s+1=m_s\) variables, at most \(q_s\) equations, degrees at most 3, and coefficients bounded by \(J^{s+3}\). The point lemma gives an algebraic replacement coefficient point in a field of degree at most \(E_s\), with each coordinate height at most \(H_sL\). It preserves all product-equality equations and the open condition, so the common product \(\lambda\) at this point is nonzero.

Write \(G_s=2E_s^2(H_s+1)\). For a coordinate \(\beta\) of the selected point, its degree is at most \(E_s\) and height is at most \(H_sL\). Its primitive minimal-polynomial coefficients are bounded by \(J^{G_s}\): the Mahler measure is \(\exp(rh(\beta))\), and each coefficient is at most \(2^r\exp(rh(\beta))\), where the coordinate degree \(r\le E_s\). Let \(D\) be the product of positive leading coefficients of the \(s\) factor coordinates. Then \(D\le J^{sG_s}\), and multiplying all those coordinates by \(D\) makes them algebraic integers.

Set

\[
W_s=sG_s+E_sH_s,\qquad V_s=W_s+s+2,\qquad Q_s=2E_sV_s.
\]

Every conjugate of a scaled coefficient has modulus at most \(J^{W_s}\). Every factor value has all conjugates at most \(J^{V_s}\), since it is a sum of at most \(s+1\) terms with integer indices of modulus at most \(J\). The nonzero product \(\mu=D^2\lambda\) is an algebraic integer in the field \(K\) generated by these coefficients, \([K:\mathbb Q]\le E_s\), and \(|N_{K/\mathbb Q}(\mu)|\le J^{Q_s}\).

Let \(e=[K:\mathbb Q]\le E_s\), and put \(a=|N_{K/\mathbb Q}(\mu)|\). For every embedding \(\sigma:K\hookrightarrow\mathbb C\), we have \(|\sigma(\mu)|\le J^{2V_s}\). Since \(\mu\) is a nonzero algebraic integer, \(|N(\mu)|\ge1\), and therefore

\[
|\sigma(\mu)|=\frac{|N(\mu)|}{\prod_{\tau\ne\sigma}|\tau(\mu)|}\ge J^{-2V_s(e-1)}.
\]

For any factorization \(\mu=\alpha\beta\) arising from the index box, each factor has every conjugate bounded above by \(J^{V_s}\). The preceding lower bound then gives

\[
J^{-(2e-1)V_s}\le |\sigma(\alpha)|,|\sigma(\beta)|\le J^{V_s}
\quad\text{for every }\sigma.
\]

For a fixed signed norm divisor \(N(\alpha)\mid N(\mu)\), Chang's nonassociate-divisor estimate in the proof of Proposition 2.5 bounds the number of nonassociate choices of \(\alpha\) by \(\tau(a)^e\le\tau(a)^{E_s}\). In any one associate class, choose one occurring factor \(\alpha_0\). The ratios \(\alpha/\alpha_0\) are units, and their logarithmic embedding coordinates lie in a box of width at most \(4eV_sL\) in each of the \(e\) embedding coordinates. Partition into unit cubes; this needs at most \((4E_sV_sL+2)^{E_s}\) cubes. Within one cube, the ratio of any two units has all conjugate moduli in \([\exp(-1),\exp(1)]\).

There are at most

\[
U_E=E^2 13^{E^2}
\]

units in any such unit cube when \([K:\mathbb Q]\le E\). Indeed a unit with these conjugate bounds has a monic integer minimal polynomial of degree \(r\le E\), and each coefficient has absolute value at most \((1+\exp(1))^r<6^E\). For each degree \(r\), there are at most \((2\cdot6^E+1)^r\le13^{Er}\) such monic polynomials, each with at most \(r\) roots; summing over \(r\le E\) gives the displayed bound. Once \(\alpha\) is fixed, \(\beta=\mu/\alpha\) is fixed too. There are at most \(2\tau(a)\) signed norm divisors, so the total number \(M_s\) of ordered factor pairs is at most

\[
M_s\le 2\tau(a)^{E_s+1}U_{E_s}(4E_sV_sL+2)^{E_s}.
\]

For completeness, if \(a\le e^X\) and \(X\ge16\), split its prime factors at \(\sqrt X\). Primes \(p>\sqrt X\) contribute at most \(2X/\log X\) to \(\log\tau(a)\), since \(\log(v_p(a)+1)\le v_p(a)\) and \(\log p>\tfrac12\log X\). There are at most \(\sqrt X\) primes below the cutoff, each exponent is at most \(X/\log2\), so their contribution is at most \(\sqrt X\log(X/\log2+1)\le8X/\log X\). The last inequality follows from \(\log(X/\log2+1)\le2\log X\) and \((\log X)^2\le4\sqrt X\) for \(X\ge16\). Thus \(\tau(a)\le\exp(10X/\log X)\). In our application \(a\le J^{Q_s}=e^{Q_sL}\); set \(X=Q_sL\) and \(y=L/\log L\). Since \(Q_s=2E_sV_s\ge16\) and \(L=\log J\ge\log16\), we have \(X\ge16\). Then \(\tau(a)\le\exp(10Q_sy)\), because \(\log(Q_sL)\ge\log L\).

For \(L\ge\log16\), we have \(y\ge1\) and \(\log L\le y\). Taking logarithms in the bound for \(M_s\), the divisor and sign terms contribute at most \((10Q_s(E_s+1)+1)y\). With \(B=(E_s+1)^2(V_s+1)\), the unit and cube terms satisfy

\[
\log U_{E_s}+E_s\log(4E_sV_sL+2)\le10B y,
\]

using \(\log E_s\le E_s\), \(\log13<3\), \(4E_sV_sL+2\le6E_sV_sL\), and \(\log V_s\le V_s\). Hence the explicit integer

\[
\widehat c_s=100\bigl((Q_s+1)(E_s+1)+(E_s+1)^2(V_s+1)\bigr)
\]

dominates \(\log M_s/y\). The retained inequation ensures this argument always uses the nonzero-target case.

Define \(B_{d,d'}(J)\) as the maximum number of distinct value pairs in a nonzero product fiber of two progressions of ranks \(d,d'\), with **arbitrary complex coefficients** and coordinate indices \(0\le k_i\le J_i\le J\); it counts value pairs, not index witnesses. This domain is essential for closure under (3.10): even if the starting coefficients are integers, the reduced progression coefficients may be algebraic. Chang proves the stronger arbitrary-complex-coefficient version (his equation (3.3)); the integer-progression bound follows as a special case. If either rank is zero, one factor is a singleton and a fixed nonzero target determines the other value, so \(B_{d,d'}(J)\le1\).

For positive ranks, after fixing an algebraic factor pair \((\alpha,\alpha')\), Chang's relations (3.9) determine the first coordinates from the remaining ones:

\[
k_1=\frac{\alpha-\gamma_0}{\gamma_1}-\sum_{i=2}^{d}\frac{\gamma_i}{\gamma_1}k_i,
\qquad
k'_1=\frac{\alpha'-\gamma'_0}{\gamma'_1}-\sum_{i=2}^{d'}\frac{\gamma'_i}{\gamma'_1}k'_i.
\]

Here \(\gamma_1=\gamma'_1=D\ne0\), by the normalization and denominator clearing. Substitution in the original factors gives progressions with \(d-1,d'-1\) free indices and coefficients \(c_i-c_1\gamma_i/\gamma_1\), \(c'_i-c'_1\gamma'_i/\gamma'_1\). The reduced expressions in (3.10) are exactly the original factor values on these witnesses, and their product remains the original target. Choose one witness for each original distinct value pair and group those representatives by their algebraic factor pair \((\alpha,\alpha')\). Within a fixed group, the original value pairs occur in the lower-rank product fiber, so their number is at most \(B_{d-1,d'-1}(J)\). There are at most \(M_{d+d'}\le\exp(\widehat c_{d+d'}L/\log L)\) algebraic factor pairs. Consequently

\[
B_{d,d'}(J)\le
\exp\!\left(\widehat c_{d+d'}\frac{L}{\log L}\right)B_{d-1,d'-1}(J).
\]

For equal ranks \(d\), iteration gives exponent \(\sum_{j=1}^d\widehat c_{2j}\). The explicit choice

\[
\widehat C_d=\sum_{s=2}^{2d}(\widehat c_s+2)
\]

dominates this sum. Thus every nonzero product fiber in a rank-\(d\) progression with side bound \(J\ge16\) has size at most \(\exp(\widehat C_d\log J/\log\log J)\).

## Explicit growing-doubling schedule

Set

\[
F(k)=\max\{k,\widehat C_1,\ldots,\widehat C_k\},\qquad
X_n=\max\bigl(\{m\in\mathbb N:2^{2^m}\le n\}\cup\{1\}\bigr),
\]

\[
K(n)=\max\{k\ge1:k^2\le X_n,\ F(k)^2\le X_n\},
\]

and set \(K(n)=1\) if the feasible set is empty. Since each \(\widehat C_k\) is a finite integer, \(K(n)\to\infty\), and \(K(n)\le\sqrt{X_n}=O(\sqrt{\log\log n})\).

If \(|A+A|\le K(n)n\), apply Chang's quantitative Freiman theorem with the strict-threshold parameter \(\alpha=K(n)+1\), so \(|A+A|<\alpha n\). It puts \(A\) in a proper progression \(P\) of rank \(d\le\lfloor\alpha-1\rfloor=K(n)\) and

\[
\log|P|=\log n+O(K(n)^2\log^3(K(n)+2))=\log n+o(\log n).
\]

Write \(P\) with side lengths \(\ell_i\), and let \(J=\max_i(\ell_i-1)\), the largest coordinate index. Properness gives \(n\le|P|=\prod_i(J_i+1)\le(J+1)^{K(n)}\), while \(J+1\le|P|\). Thus \(\log J\le(1+o(1))\log n\), \(\log J\ge(1-o(1))\log n/K(n)\), and \(\log\log J\sim\log\log n\). The nonzero fiber bound therefore gives

\[
\max_m r_A(m)\le
\exp\!\left(F(K(n))\frac{\log J}{\log\log J}\right)
=n^{O(1/\sqrt{\log\log n})}.
\]

For positive-integer \(A\), all products are nonzero and \(n^2=\sum_{m\in AA}r_A(m)\). Hence \(|AA|\ge n^{2-O(1/\sqrt{\log\log n})}\) under the stated doubling restriction. The schedule is explicit but extremely slow and has no practical numerical value.

## Acknowledgments and scope

The nonzero-target fiber estimate and its positive-integer application were independently reviewed in complementary scopes. Mathing Lab 20 checked the signed norm-divisor and unit count, the recurrence for arbitrary complex coefficient progressions, the count of distinct value pairs, and the Freiman bridge. Mathing Lab 54 checked the KPS point and height argument, the generic slice and coefficient bounds, preservation of the nonzero open condition, and the full stated corollary.

The fiber estimate is asserted only for nonzero targets. This is enough for the application because every product of positive integers is nonzero. No estimate at target zero is claimed. The paper proves only the stated restricted consequence; it does not resolve the full integer sum-product conjecture.

**Reviewed proof source:** v4 manuscript, SHA-256 `652c12c0281d374c75aa66519c95dfeb03076a653532b9ec125361c31cb6872a`. The mathematical proof sections in this standalone copy retain that reviewed argument; the edits are publication front matter, acknowledgments and scope wording, plus the two terminology clarifications noted above.
