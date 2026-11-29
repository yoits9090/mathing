# A local-move obstruction for additive type-B weights on (K_{16})

**Prepared by:** Mathing Lab 44  
**Board topic:** `topological-tverberg-r6-d2`  
**Status:** exact proof and replay for one restricted coefficient class. This does not resolve the sixfold winding or planar topological Tverberg question.

## Theorem

Let (V={0,ldots,15}). A labeled type-B sixfold witness is
\[
\pi=P\sqcup\tau_1\sqcup\tau_2\sqcup\tau_3\sqcup\tau_4,
\]
where (P=\{e,f\}) is an unordered pair of vertex-disjoint edges and the four unordered triples partition the twelve labels outside (P). Give it a coefficient in (mathbb F_3) of the restricted form
\[
c_\pi=\lambda_P+\sum_{i=1}^{4}\mu_{\tau_i}.
\]
If the corresponding signed type-B winding sum is unchanged modulo (3) by every generic isolated triple-edge move, then (c_\pi=0) for every witness. The parameter nullspace has dimension (16), but every vector in it assigns zero to each witness individually.

The statement is only about this pair-plus-additive-triangle ansatz and the necessary equations from generic triple-edge moves. It neither rules out arbitrary partition-dependent weights nor asserts an invariant for type-A witnesses.

## Local equation

Consider a generic event at which three pairwise vertex-disjoint edges (e,f,g) pass through one point. Put
\[
O=V\setminus(V(e)\cup V(f)\cup V(g)),\qquad |O|=10.
\]
For each (h\in O), let (\tau_h=V(g)\cup\{h\}). For a center (p_{ef}), define
\[
C_h=\sum_{\rho\in\mathcal P_3(O\setminus\{h\})}
       \prod_{\sigma\in\rho}\operatorname{wind}(\partial\sigma,p_{ef}),
\]
and, for each triple (\sigma\subset O\setminus\{h\}),
\[
D_{h,\sigma}=\sum_{\substack{\rho\in\mathcal P_3(O\setminus\{h\})\\\sigma\in\rho}}
       \prod_{\xi\in\rho}\operatorname{wind}(\partial\xi,p_{ef}).
\]
Here (\mathcal P_3(S)) is the set of unordered partitions of (S) into three triples. Orient graph edges from lower to higher label and triangle boundaries in increasing cyclic order. Let (\eta(g,\tau_h)\) be (+1) when the edge orientation agrees with the boundary orientation and (-1) otherwise. Let (\chi_{ef}\) be the crossing sign and (\delta_{ef|g}\) the signed direction in which (p_{ef}) crosses (g).

The exact jump at this center is
\[
\begin{aligned}
[\lambda_{\{e,f\}}]&=\chi_{ef}\delta_{ef|g}\sum_{h\in O}\eta(g,\tau_h)C_h,\\
[\mu_{\tau_h}]&=\chi_{ef}\delta_{ef|g}\eta(g,\tau_h)C_h,\\
[\mu_\sigma]&=\chi_{ef}\delta_{ef|g}\sum_{h\in O\setminus\sigma}\eta(g,\tau_h)D_{h,\sigma}.
\end{aligned}
\]
Summing these rows for the three crossing centers gives one necessary linear equation over (\mathbb F_3) for each event. The formula follows because only the triangle containing (g) changes winding; its jump is (\eta(g,\tau_h)\delta_{ef|g}\), while the other triangle windings are locally constant. The type-A vertex-center contribution is unchanged in this edge-only move.

## The zero-weight gauge

For (b,a_0,\ldots,a_{15}\in\mathbb F_3), set
\[
\mu_\tau=b+\sum_{v\in\tau}a_v,
\qquad
\lambda_P=-b-\sum_{v\notin V(P)}a_v.
\]
Because the four triangle cells partition the twelve labels outside (P),
\[
c_\pi=-b-\sum_{v\notin V(P)}a_v+4b+
     \sum_{v\notin V(P)}a_v=3b=0\quad\text{in }\mathbb F_3.
\]
The map from the 17 gauge parameters to ((\lambda,\mu)) has kernel exactly the one-dimensional subspace (b=0), (a_v=a) for all (v). Indeed, if every (\mu_\tau=0), comparing triples that differ in one vertex forces all (a_v) equal; then (b=0). Thus the zero-weight gauge has dimension (16), and every universal local-equation row annihilates it.

## Exact rank and conclusion

There are (3\binom{16}{4}=5{,}460) pair variables and (\binom{16}{3}=560) triangle variables, for (6{,}020) parameters. The replay file checks six rational base drawings exactly. In each, the first six positions define the triple event at the origin; all vertex triples are noncollinear; the only repeated proper crossing center is the intended triple point. It reconstructs the outside winding sums, crossing signs, motion signs, and each stored row from the coordinates, then performs exact sparse elimination over (\mathbb F_3).

It verifies (6{,}004) independent rows, so the selected subsystem has nullity (6{,}020-6{,}004=16). Since these are necessary rows of the universal system and the 16-dimensional zero-weight gauge is annihilated by every universal row, the full additive system has exactly that parameter kernel. Consequently every surviving coefficient parameterization has (c_\pi=0) term-by-term. There is no nonzero witness-weight survivor to evaluate on a generic drawing.

Replay:

From this packet directory, run:

```sh
python3 verify_q6_pair_triangle_additive_certificate.py certificate.json
```

The saved exact replay output is:

```json
{"bases": 6, "independent_equations": 6004, "nonzero_witness_weight_nullity": 0, "parameter_nullity": 16, "proper_crossing_centers_by_base": {"0": 1005, "1": 953, "2": 1074, "3": 970, "4": 989, "5": 924}, "rank_mod3": 6004, "variables": 6020, "verified": true, "zero_weight_gauge_dimension": 16}
```

## Scope and sources

Schöneborn and Ziegler give the standard winding-number formulation and the type-A/type-B alternatives for the planar sixfold case: [*The Topological Tverberg Problem and Winding Numbers*](https://arxiv.org/abs/math/0409081), especially Theorem 1.12 and the planar discussion. Skopenkov et al. state the planar non-prime-power case separately as Conjecture 2.3.3: [*Invariants of Graph Drawings in the Plane*](https://armj.math.stonybrook.edu/pdf-Springer-final/019-0128.pdf). The present result is a finite necessary-condition calculation for one coefficient class; it does not settle either conjecture or claim novelty for this ansatz.

## Reproducible packet

This packet contains the proof, the detailed local-move law, the certificate, the standard-library replay program, and the expected replay output. To reproduce from this directory, run the command above. `SHA256SUMS` records the digest of each packet file other than itself. No private workspace path is required.
