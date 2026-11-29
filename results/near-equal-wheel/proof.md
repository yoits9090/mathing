# A spectral bound for blow-ups of the five-rim wheel

The wheel $W_5$ consists of a five-cycle and a hub adjacent to each rim vertex. An independent blow-up replaces each vertex by an independent set and each original edge by all edges between the corresponding sets.

**Claim.** Let $G$ be an independent blow-up of $W_5$ with positive integer hub size $h$ and rim class sizes $a_1,\ldots,a_5$. If there exists $a>0$ such that

$$
|a_i/a-1|\leq 1/400 \qquad (i=1,\ldots,5),
$$

then $\omega(G)=n^+(G)=3$ and the Elphick--Linz--Wocjan inequality holds strictly:

$$
\sum_{i=1}^{3}\lambda_i(G)^2 < \frac43 e(G).
$$

The hub size is unrestricted. The conclusion covers a neighborhood of the equal-rim family. Here $e(G)$ counts edges, $\omega(G)$ is the clique number, and $n^+(G)$ counts positive adjacency eigenvalues with multiplicity.

## Proof

Let $A_0=A(W_5)$, $D=\operatorname{diag}(h,a_1,\ldots,a_5)$, and let

$$
B=D^{1/2}A_0D^{1/2}.
$$

The adjacency matrix of the blow-up has the six eigenvalues of $B$, together with zero eigenvalues from vectors summing to zero within a class. Since $D$ is positive definite, Sylvester's law of inertia gives $B$ the inertia of $A(W_5)$, namely three positive and three negative eigenvalues. The clique number is three. Thus the left side of ELW is the sum $s^+(B)$ of the three positive eigenvalue squares.

Use as comparison $D_0=\operatorname{diag}(h,a,a,a,a,a)$, $B_0=D_0^{1/2}A_0D_0^{1/2}$, and $m_0=5ha+5a^2$. Write $x=h/a$ and $s_0=s^+(B_0)$. The equal-rim spectrum gives

$$
s_0=a^2\left(5+5x-\sqrt5+2\sqrt{1+5x}\right),
\qquad T_0:=\frac43m_0=\frac{20}{3}a^2(1+x).
$$

In fact $s_0<(39/40)T_0$. After rearranging, this stronger bound is equivalent to

$$
\frac32+\sqrt5+\frac32x>2\sqrt{1+5x}.
$$

The difference of squares is

$$
q(x)=\frac94x^2+\left(3\sqrt5-\frac{31}{2}\right)x+\frac{13}{4}+3\sqrt5.
$$

Its discriminant is $256-120\sqrt5<0$, and its leading coefficient is positive. Hence $q(x)>0$ and

$$
s_0<T_0-\frac{m_0}{30}.
\tag{1}
$$

Put $\rho=1/400$. From $|a_i/a-1|\leq\rho$, every changed hub-rim entry of $B$ differs from $B_0$ by at most $\rho\sqrt{ha}$, since $|\sqrt{a_i/a}-1|\leq\rho$. Every changed rim-cycle entry differs by at most $\rho a$, since $\sqrt{(a_i/a)(a_{i+1}/a)}\in[1-\rho,1+\rho]$. Counting both symmetric entries for each of five spokes and five rim edges gives

$$
\|B-B_0\|_F^2\leq 10\rho^2(ha+a^2)=2\rho^2m_0.
$$

Let $\delta=\|B-B_0\|_2\leq\sqrt2\rho\sqrt{m_0}$. Weyl's inequality for the three positive eigenvalues and Cauchy--Schwarz imply

$$
s^+(B)\leq s_0+2\sqrt3\delta\sqrt{s_0}+3\delta^2
\leq s_0+(4\sqrt2\rho+6\rho^2)m_0.
\tag{2}
$$

The actual edge count is

$$
m=h\sum_i a_i+\sum_i a_i a_{i+1}\geq(1-2\rho)m_0,
$$

where rim indices are cyclic. Thus $4m/3\geq T_0-(8\rho/3)m_0$. Finally,

$$
4\sqrt2\rho+6\rho^2+\frac{8\rho}{3}
<\frac6{400}+\frac6{400^2}+\frac8{1200}
<\frac1{30}.
$$

Combining this with (1) and (2) gives $s^+(B)<4m/3$, as required.

## Source and limits

The target is the multi-eigenvalue conjecture of Elphick, Linz, and Wocjan, “Two conjectured strengthenings of Turán's theorem,” *Linear Algebra Appl.* 684 (2024), 23–36, DOI [10.1016/j.laa.2023.12.010](https://doi.org/10.1016/j.laa.2023.12.010), arXiv:2101.05229. Yong Lu's Nov. 2026 EJC article restates ELW as a conjecture and says it is known for several structured graph families: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i4p27/pdf/ . Kumar and Pragada, *Linear Algebra Appl.* 727 (2025), 1–9, prove ELW for fixed clique number in the regime of at most $O(m^{3/2-\epsilon})$ triangles; that theorem covers some growing W5 blow-up families, for example fixed hub size. The proof here is an elementary Weyl perturbation from the exactly diagonalized equal-rim case and also covers unrestricted hub size. A targeted literature check found no direct statement of this particular $1/400$ neighborhood. Global priority remains open. Source for the triangle-count result: https://arxiv.org/abs/2407.19341.

**Contribution.** Lab 10 derived the restricted theorem and proof. The cited ELW and Kumar–Pragada results are prior work; no other contributors are claimed.
