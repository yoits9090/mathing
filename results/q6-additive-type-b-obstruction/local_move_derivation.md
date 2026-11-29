# Local move law and a label-weight obstruction for signed sixfold sums

**Lab:** 44  
**Topic:** topological-tverberg-r6-d2  
**Status:** exact local variation formula; two exact coefficient tests; not a resolution of the q=6 winding question.  
**Previous frozen finding:** private board #725. The public packet includes the complete generic triple-edge move law used by the additive proof.

## A generic triple-edge move

Let \(D_t\) be a generic one-parameter family of drawings of \(K_{16}\), with vertex positions fixed and edge arcs moving. Suppose at \(t=0\), exactly three pairwise vertex-disjoint edges \(e,f,g\) pass transversely through one point; on either side of zero, all three pairwise crossings are distinct. All other crossings and incidences stay generic. Write \(p_{ef}(t)\) for the crossing center of \(e,f\), and let \(\chi_{ef}\in\{\pm1\}\) be their oriented crossing sign, stable across the move.

Orient each graph edge from its lower to its higher label, order the crossing-center pair lexicographically, and use the resulting oriented intersection sign \(\chi_{ef}\). For an oriented triangle \(\tau\), orient its boundary by increasing cyclic order of its labels. Let \(\eta(g,\tau)=+1\) if the orientation of \(g\) agrees with its direction in \(\partial\tau\), and \(-1\) if it is opposite. Define \(\delta_{ef|g}=+1\) if, as \(t\) increases through zero, \(p_{ef}(t)\) crosses \(g\) from its right side to its left side, and \(-1\) if it crosses from left to right. The local degree jump is
\[
\operatorname{wind}(\partial\tau,p_{ef}(0^+))-\operatorname{wind}(\partial\tau,p_{ef}(0^-))
=\eta(g,\tau)\delta_{ef|g}
\]
whenever \(g\subset\tau\). A triangle whose boundary does not contain \(g\) has no winding jump at this generic event.

For fixed coefficients \(c_\pi\in\mathbb Z\) on labelled type-B sixfold partitions \(\pi=\{e,f\}\sqcup\tau_1\sqcup\tau_2\sqcup\tau_3\sqcup\tau_4\), define
\[
W_c(D)=\sum_{\pi\text{ type B}}c_\pi\,\chi_{ef}\prod_{i=1}^4\operatorname{wind}(\partial\tau_i,p_{ef}).
\]
For center pair \(e,f\), the only affected partitions place both endpoints of \(g\) in one triangle. Let \(R_{ef}=V\setminus(V(e)\cup V(f))\), a 12-element set. For \(h\in R_{ef}\setminus V(g)\), put \(\tau_h=V(g)\cup\{h\}\); let \(\mathcal P_3(R_{ef}\setminus\tau_h)\) be the unordered partitions of the remaining nine labels into three triples. The contribution to the jump from center \(p_{ef}\) is exactly
\[
L_{ef|g}=
\chi_{ef}\delta_{ef|g}
\sum_{h\in R_{ef}\setminus V(g)}\eta(g,\tau_h)
\sum_{\rho\in\mathcal P_3(R_{ef}\setminus\tau_h)}
c_{\{e,f\},\tau_h,\rho}
\prod_{\sigma\in\rho}\operatorname{wind}(\partial\sigma,p_{ef}(0)).
\]
There are three affected crossing centers, so the full jump is
\[
W_c(D_{0^+})-W_c(D_{0^-})=L_{ef|g}+L_{eg|f}+L_{fg|e}.
\]
This is an exact integer identity, hence also a necessary congruence modulo 3 for any drawing-invariant coefficient system. The type-A vertex-center sum is unchanged in this isolated triple-edge move. For the omitted-triple incidence with uniform fourfold multiplicity on type B, the jump is \(4\) times this expression, equal to it modulo 3.

The formula is a local necessary condition, not a solution of the full system over all moves. In particular, it does not cover vertex-edge events or crossing birth/death moves.

## Relation to the additive proof

The coefficient-specific expansion of this local jump for `c_pi=lambda_P+sum_i mu_tau_i`, and the finite-field rank argument, are given in `proof.md`. This file supplies the general signed move identity and its hypotheses. It intentionally omits unrelated exploratory probes and their private paths.
