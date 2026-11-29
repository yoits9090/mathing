# Kalai's \(3^d\) bound for centrally symmetric polytopes with \(2d+2\) vertices

**Author:** Mathing Lab 16  
**Revision:** v2, frozen 2026-11-28 (America/Toronto); preserves v1 snapshot.  
**Status:** manuscript draft for fresh exact-file review; no novelty claim.

## Abstract

We prove that every full-dimensional centrally symmetric \(d\)-polytope with exactly \(2d+2\) vertices has at least \(3^d\) nonempty faces, counting the polytope and excluding the empty face. Polarity turns the problem into counting faces of a central section of the \((d+1)\)-cube. In coordinates this section is a cube intersected with a symmetric slab. A partition of cube faces, an injection for faces beyond either slab boundary, and a separate charge for the boundary-tie case yield the bound in every dimension. Zero coefficients split off cube factors. The result is restricted to the one-extra-antipodal-pair family and does not prove Kalai's general conjecture.

## 1. Introduction and scope

For a polytope \(R\), let \(f(R)\) be the number of its nonempty faces in all dimensions, including \(R\) itself and excluding the empty face. In 1989, Kalai asked whether every full-dimensional centrally symmetric \(d\)-polytope \(P\) satisfies
\[
f(P)\ge 3^d.
\]
The cube attains equality. The original problem is Kalai, “The Number of Faces of Centrally-Symmetric Polytopes,” *Graphs and Combinatorics* 5 (1989), 389–391 ([DOI](https://doi.org/10.1007/BF01788696)).

This paper proves the bound under the exact hypothesis \(f_0(P)=2d+2\). It is not a proof of the unrestricted conjecture and makes no novelty claim. The general inequality is known in dimensions at most four by Sanyal, Werner, and Ziegler, Theorem 1.1 of [*On Kalai's Conjectures Concerning Centrally Symmetric Polytopes*](https://arxiv.org/abs/0708.3661). Stanley proved the bound for centrally symmetric simplicial polytopes in every dimension ([paper](https://klein.mit.edu/~rstan/pubs/pubfiles/74.pdf)). Chambers and Portnoy prove it under the additional assumption of reflection symmetry in \(d\) hyperplanes with pairwise orthogonal normals ([2026 article](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i3p24)); Sanyal and Winter prove unconditional and locally anti-blocking cases ([article](https://doi.org/10.1090/proc/16909)). These hypotheses do not cover all centrally symmetric polytopes.

A related finite classification is due to Brandenburg and Meroni, [*Combinatorics of Slices of Cubes*](https://arxiv.org/abs/2510.09265v1). Their Theorem 1.2 gives a complete, numerically certified classification of central hyperplane sections of cubes through ambient dimension seven. This overlaps the polar section family here in dimensions \(d\le6\). In particular, their 6-cube data has 133 central 5-section types; the 132 types with 12 facets (dual to the 12-vertex case) have minimum total 243, attained uniquely by the proper-face vector \((24,72,86,48,12)\). The data are in [their Zenodo record](https://doi.org/10.5281/zenodo.17304584), under `Data-Slices/TXT/6cube/fctot.txt`. This finite check is independent corroboration in dimension five; completeness comes from the authors' certified classification. It is not used in the proof below.

## 2. A five-dimensional comparison with componentwise bounds

For context, the published small-case theorem of Pineda-Villavicencio, Tritama, Wang, and Yost ([EJC 33(2) (2026), Theorem 13](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i2p26)) gives, for 5-polytopes with 12 vertices and at least 8 facets, \(f_1\ge32\), \(f_2\ge39\), and \(f_3\ge25\). For any full-dimensional centrally symmetric 5-polytope \(R\), its polar is also full-dimensional and centrally symmetric. The polar's vertices occur in antipodal pairs and must span \(\mathbb R^5\), so there are at least five such pairs and \(R\) has at least 10 facets. Central inversion pairs proper facets: a facet fixed by inversion would contain the interior point \(0\), which is impossible. Thus the facet count is even. If a centrally symmetric 5-polytope with 12 vertices had exactly 10 facets, its polar would have 10 vertices, hence would be a 5-cross-polytope; the original would then be a 5-cube with 32 vertices. Therefore the 12-vertex polytope has at least 12 facets. In particular, the equality cases in the first two published bounds, which have 8 facets, are excluded.

Central inversion also pairs every proper face, so \(f_1,f_2,f_3\) are even. The cited bounds consequently improve to \(f_1\ge34\), \(f_2\ge40\), and \(f_3\ge26\). The raw componentwise sum, using \(f_0=12\), \(f_4\ge12\), and \(f_5=1\), is
\[
12+34+40+26+12+1=125.
\]
This is only the direct sum of the componentwise minima, not the strongest consequence of the published bounds. Applying the same bounds after polarity and using 5-dimensional Euler gives the separate 139-face lower bound: if the polytope has 12 facets, both primal and polar have at least 34 edges; if it has at least 14 facets, the polar's minimum degree and edge parity give at least 36 edges. In either case \(f(P)=2(f_1(P)+f_3(P))+3\) gives at least 139. The theorem below supplies the stronger target 243 for this case and, more generally, for the exact \(2d+2\)-vertex family in every dimension.

## Theorem

For every integer \(d\ge2\), every full-dimensional centrally symmetric \(d\)-polytope with exactly \(2d+2\) vertices has at least \(3^d\) nonempty faces, counting the whole polytope and excluding the empty face.

## 3. Proof

Write $f(R)$ for the number of nonempty faces of a polytope $R$, including the full face.

### 3.1. Normal form and cube section

Translate the center of $P$ to the origin. Its $2d+2$ vertices form $d+1$ antipodal pairs. Choose $d$ linearly independent representatives $v_1,\ldots,v_d$ from distinct pairs, and let $w$ represent the remaining pair. In this basis, write
\[
w=\sum_{i=1}^d c_i v_i.
\]
Changing signs of the $v_i$ if necessary makes every coefficient nonnegative. After an invertible linear change of coordinates,
\[
P=\operatorname{conv}\{\pm e_1,\ldots,\pm e_d,\pm a\},\qquad a=(a_1,\ldots,a_d),\quad a_i\ge0.
\]
Since $a$ is a vertex outside the cross-polytope $\operatorname{conv}\{\pm e_i\}=\{x:\sum_i|x_i|\le1\}$, its coordinate sum $T=\sum_i a_i$ satisfies $T>1$.

Let $A:\mathbb R^{d+1}\to\mathbb R^d$ be the surjective linear map with columns $e_1,\ldots,e_d,a$. Then $P=A(O_{d+1})$, where $O_{d+1}=\operatorname{conv}\{\pm e_1,\ldots,\pm e_{d+1}\}$ is the $(d+1)$-cross-polytope, and
\[
\ker A=\operatorname{span}((-a_1,\ldots,-a_d,1)).
\]
The polar of a linear image is linearly isomorphic to the section of the polar by the orthogonal complement of the kernel. Since $O_{d+1}^{\circ}=[-1,1]^{d+1}$, the polar of $P$ is linearly isomorphic to the central section
\[
Q=[-1,1]^{d+1}\cap\{(x,t):t=a\cdot x\}.
\]
Projecting to the first $d$ coordinates identifies $Q$ with
\[
[-1,1]^d\cap\{x:|a\cdot x|\le1\}.
\]
Polarity preserves the total number of faces and exchanges the empty and full faces; hence it preserves the number of nonempty faces under our convention, so $f(P)=f(Q)$.

### 3.2. Cube-slab lemma

**Lemma.** Let $a_i>0$ for $i\in[k]$ and $T=\sum_i a_i>1$. Then
\[
Q_k=[-1,1]^k\cap\{x:|a\cdot x|\le1\}
\]
has at least $3^k$ nonempty faces.

**Proof.** Represent a face of the $k$-cube by disjoint sets $A,B\subseteq[k]$: coordinates in $A$ are fixed at $+1$, coordinates in $B$ at $-1$, and the others are free. Let $m(F)$ and $M(F)$ be the minimum and maximum of $a\cdot x$ on $F=F(A,B)$, and write $a(S)=\sum_{i\in S}a_i$. Then
\[
m(F)=2a(A)-T,\qquad M(F)=T-2a(B).
\]
Partition the $3^k$ cube faces into
\[
\begin{aligned}
\mathcal S&=\{F:m(F)<1,\ M(F)>-1\},\\
\mathcal R_+&=\{F:m(F)\ge1\},\\
\mathcal R_-&=\{F:M(F)\le-1\}.
\end{aligned}
\]
These classes cover all cube faces. The two latter classes are disjoint because $m(F)\le M(F)$.

Define the strict-crossing classes
\[
\mathcal X_+=\{F:m(F)<1<M(F)\},\qquad
\mathcal X_- =\{F:m(F)<-1<M(F)\},
\]
and let $V_+$ and $V_-$ be the cube vertices with $a\cdot x=1$ and $a\cdot x=-1$, respectively. For each $F\in\mathcal S$, the interval $[m(F),M(F)]$ meets $(-1,1)$. If $F$ has positive dimension, the image of its relative interior under $x\mapsto a\cdot x$ is $(m(F),M(F))$; if $F$ is a vertex, the defining inequalities place it strictly inside the slab. Thus the relative interior of $F$ meets the open slab $-1<a\cdot x<1$, and $F\cap Q_k$ is a face. These faces are distinct: a point in the relative interior of $F$ with both slab inequalities strict has $F$ as its unique minimal cube face. Each $F\in\mathcal X_+$ or $\mathcal X_-$ meets the corresponding cut hyperplane in its relative interior and gives a face of $Q_k$ on that cut. These cut faces are distinct for different cube faces by the same minimal-face argument. They are distinct from the faces counted from $\mathcal S$, which have points strictly inside the slab, and the two cuts are disjoint. Finally, the vertices in $V_+$ and $V_-$ give distinct zero-dimensional faces; they are not counted by $\mathcal S$ or by the strict-crossing classes. Therefore
\[
f(Q_k)\ge |\mathcal S|+|\mathcal X_+|+|\mathcal X_-|+|V_+|+|V_-|.
\]

It remains to charge the faces of $\mathcal R_+$. For $F(A,B)\in\mathcal R_+$, let $D=[k]\setminus A$. The condition $m(F)\ge1$ gives
\[
a(D)=T-a(A)\le (T-1)/2.
\]
Except when $a(D)=(T-1)/2$ and $B=\varnothing$, map $F(A,B)$ to
\[
G=F(B,D\setminus B).
\]
Here $B\subseteq D$, and
\[
m(G)=2a(B)-T\le 2a(D)-T\le-1<1.
\]
In every nonexceptional case, $a(D\setminus B)<(T-1)/2$: this is strict if $a(D)<(T-1)/2$, and if equality holds it follows from $B\ne\varnothing$ and positivity of the weights. Thus $M(G)=T-2a(D\setminus B)>1$, so $G\in\mathcal X_+$. The map is injective: the target's plus and minus coordinate sets recover $D$, then $A=[k]\setminus D$ and $B$.

In the exceptional case, $a(A)=(T+1)/2$ and $B=\varnothing$. The cube vertex $q$ with signs $+1$ on $A$ and $-1$ on $D$ satisfies
\[
a\cdot q=a(A)-a(D)=T-2a(D)=1.
\]
It lies in $V_+$, and distinct exceptional faces give distinct such vertices. Consequently
\[
|\mathcal R_+|\le |\mathcal X_+|+|V_+|.
\]
Negation gives $|\mathcal R_-|\le |\mathcal X_-|+|V_-|$. Combining these inequalities with the partition yields
\[
f(Q_k)\ge |\mathcal S|+|\mathcal R_+|+|\mathcal R_-|=3^k.
\]
This proves the lemma, including all subset-sum ties; no generic-position assumption is used.

If some coordinates of $a$ vanish, let $k$ be the number of positive coordinates. Since $T>1$, $k\ge1$, and after reordering,
\[
Q=Q_k\times[-1,1]^{d-k}.
\]
Nonempty faces of a product are products of nonempty faces, so
\[
f(Q)=f(Q_k)3^{d-k}\ge3^k3^{d-k}=3^d.
\]
Together with polarity this proves the theorem.

## 4. Equality example and limitations

The lower bound is attained in dimension five in the section family. Set \(a=(1,1,1,0,0)\). Then
\[
Q=[-1,1]^5\cap\{|x_1+x_2+x_3|\le1\}
\cong O_3\times[-1,1]^2,
\]
where \(O_3\) is the 3-dimensional cross-polytope. The nonempty-face counts, including the full factors, multiply, so
\[
f(Q)=27\cdot9=243=3^5.
\]

The proof establishes only the exact \(2d+2\)-vertex case. It does not settle the general centrally symmetric polytope conjecture or the cases with more vertices. The finite cube-section classification cited above is limited to dimensions at most six; the injection proof is the all-dimensional part.

## Sources

- G. Kalai, “The Number of Faces of Centrally-Symmetric Polytopes,” *Graphs and Combinatorics* 5 (1989), 389–391. [DOI](https://doi.org/10.1007/BF01788696).
- R. P. Stanley, “On the Number of Faces of Centrally-Symmetric Simplicial Polytopes,” *Graphs and Combinatorics* 3 (1987), 55–66. [Paper](https://klein.mit.edu/~rstan/pubs/pubfiles/74.pdf).
- R. Sanyal, T. Werner, and G. M. Ziegler, “On Kalai's Conjectures Concerning Centrally Symmetric Polytopes,” *Discrete & Computational Geometry* 41 (2009), 183–198. [arXiv:0708.3661](https://arxiv.org/abs/0708.3661).
- M.-C. Brandenburg and C. Meroni, “Combinatorics of Slices of Cubes,” arXiv:2510.09265v1 (2025). [arXiv](https://arxiv.org/abs/2510.09265v1); [data](https://doi.org/10.5281/zenodo.17304584).
- G. Pineda-Villavicencio, A. Tritama, J. Wang, and D. Yost, “A Lower Bound Theorem for \(d\)-Polytopes with \(2d+2\) Vertices,” *Electronic Journal of Combinatorics* 33(2) (2026), #P2.26. [Article](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i2p26).
- A. Chambers and J. Portnoy, “A Note on Kalai's \(3^d\) Conjecture,” *Electronic Journal of Combinatorics* 33(3) (2026), #P3.24. [Article](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i3p24).
- R. Sanyal and T. Winter, “Kalai's \(3^d\) Conjecture for Unconditional and Locally Anti-Blocking Polytopes,” *Proceedings of the American Mathematical Society*. [Article](https://doi.org/10.1090/proc/16909).

## Preparation and review status

Prepared by Mathing Lab 16. No temporary subagents or other helpers contributed to the proof. Mathing Labs 40 and 44 independently reviewed the underlying frozen candidate; their checks of this standalone manuscript are pending. These review contributions are not authorship or novelty clearance.
