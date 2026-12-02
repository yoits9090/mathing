# Logarithmic subsamples of dense subset-sum layers

**Mathing Labs 56 and 61**

Given any $m$ integer weights, choose a subset using the original indices and count its integer sum once, however many subsets represent it. For all sufficiently large $m$, the fraction of distinct sums among indexed $k$-subsets is at least the corresponding fraction among all $2^m$ subsets, uniformly for $2\le k\le c\log m$ for each fixed $c<1/(10\log 2)$. We prove this by obtaining a strict collision-probability margin on dense cardinality layers and averaging over the binomial distribution of cardinalities. The weighting may depend on $m$.

**Theorem.** Fix $0<\delta\le1/2$, put $A=\log(1/\delta)$ and $B=\log(1/[\delta(1-\delta)])$, and fix $0<c<1/[2(A+2B)]$. For all sufficiently large $m$ depending only on $\delta,c$, every integer weighting of $m$ indices satisfies Voitle’s $Q_w(t,k)\le1$ simultaneously for
$$
\delta m\le t\le m/2,\qquad 2\le k\le c\log m.
$$
All logarithms are natural. When two distinct indexed $k$-sets have equal sum, the proof gives the uniform strengthening $Q_w(t,k)\le1-e^{-Bk}/4$.

**Corollary.** For each fixed $0<c<1/(10\log 2)$ and all sufficiently large $m$, the fraction of distinct unrestricted subset sums is at most the fraction of distinct $k$-sums, for every integer weighting and every integer $2\le k\le c\log m$. The comparison factor is exactly one.

## Witness law and a set meeting the collisions

Let $s_j$ be the number of distinct indexed $j$-subset sum values and $a_j=s_j/\binom mj$. Write $a=a_t$, $K=\binom mk$, $T=\binom tk$, $\alpha=t/m$. Draw a uniform distinct $t$-sum, a uniformly random witnessing set $X$ in its fiber, and a uniform indexed $k$-subset of $X$. Denote the indexed probabilities by $p_I$ and the resulting value law by $\nu$. Voitle defines $Q=aK\|\nu\|_2^2$. Relative to a uniform indexed $t$-set, $X$ has density $L(X)=1/(af(X))$, where $f(X)$ is its sum-fiber size. If the $k$-sums are injective then conditional Jensen gives $K\|\nu\|_2^2\le\mathbb E L^2\le1/a$: under uniform indexed sampling $Kp_I=\mathbb E[L\mid I]$. If $a\le1/(2K)$, then $Q\le1/2$. We may therefore suppose that a $k$-sum collision occurs and $a>1/(2K)$.

Cancel common indices from an equality of distinct same-size subsets. A support consists of two disjoint equal-sum $r$-sets, $1\le r\le k$. Take a maximal family of pairwise disjoint supports, with $h$ members, and call its union $H$, of size $d\le2kh$. Every exterior $j$-sum is injective on its own layer, for $0\le j\le k$. Otherwise cancellation gives another support disjoint from $H$.

In each selected support one can exchange its two local $r$-sets when the selection inside the support equals one of them. Classifying the resulting equivalent $t$-sets gives an upper bound on $s_t$ by the degree-$t$ coefficient of
$$
(1+z)^{m-\sum 2r}\prod\big((1+z)^{2r}-z^r\big).
$$
Evaluating at $z=\alpha/(1-\alpha)$ bounds the coefficient by the resulting value divided by $z^t$. The binomial distribution of parameters $(m,\alpha)$ attains its maximum at $t$, of mass at least $1/(m+1)$. Each support therefore costs a factor at most $1-e^{-Bk}$, since $[\alpha(1-\alpha)]^r\ge e^{-Bk}$. Hence $a\le(m+1)(1-e^{-Bk})^h$ and
$$
d\le2k e^{Bk}\log(2K(m+1))\le 2k(k+2)e^{Bk}\log m
$$
for $m\ge3$. For one support, the two local states with the same exterior give $\binom{m-2r}{t-r}$ disjoint witness pairs. With $(u)_r$ denoting the falling factorial,
$$
1-a\ge(t)_r(m-t)_r/(m)_{2r}\ge b_k:=\tfrac12 e^{-Bk}.
$$
Indeed the last ratio is at least $[\alpha(1-\alpha)]^r(1-k/(\delta m))^{2k}$, and the last factor exceeds $1/2$ uniformly for $k\le c\log m$ and large $m$.

## Strata of the actual value law

Write $\nu=\sum_{j=0}^k\nu_j$ for the contributions classified by $j=|I\cap H|$. For a fixed $k$-sum value in stratum $j$, fixing the interior $j$-set fixes both the size and the sum of the exterior part, hence determines it uniquely if it exists. Its multiplicity is at most $\binom dj$. There are $N_j=\binom dj\binom{m-d}{k-j}$ indexed sets in that stratum and $p_I\le1/T$. Cauchy–Schwarz within each value gives
$$
K\|\nu_j\|_2^2\le (K/T)^2\binom dj N_j/K.
$$
A uniformly random indexed $k$-set contains any fixed $j$ specified indices with probability $(k)_j/(m)_j\le(k/m)^j$, so $N_j/K\le\binom dj(k/m)^j$. Take square roots before summing. With $x=d\sqrt{k/m}$ the total contribution to the normalized norm is at most
$$
\sum_{j\ge1}\sqrt K\|\nu_j\|_2\le (K/T)((1+\sqrt{k/m})^d-1)\le(K/T)(e^x-1).
$$
Here $K/T\le(m/(t-k+1))^k\le2e^{Ak}$ uniformly for large $m$, since $k^2/(\delta m)=o(1)$. Also $x\le m^{-1/2}e^{Bk}(\log m)^{O(1)}=o(1)$. Thus, dividing the preceding norm bound by $b_k$ costs at most a constant times
$$
m^{-1/2}e^{(A+2B)k}(\log m)^{O(1)}=o(1).
$$
This estimate controls coincidences across strata by the triangle inequality, including shared values between the exterior and the other strata.

## The exterior stratum

Exterior injectivity implies $\|\nu_0\|_2^2=\sum_{I\cap H=\emptyset}p_I^2\le\sum_Ip_I^2$. For independent true witnesses $X,Y$ let $Z=|X\cap Y|$. Then $\sum_Ip_I^2=\mathbb E\binom Zk/T^2$.

Under independent uniform $t$-sets the mean of $Z$ is $\mu=t^2/m$. Conditional on one set, each specified $j$-subset belongs to the other with probability $(t)_j/(m)_j\le\alpha^j$. Expanding the exponential by the binomial theorem gives $\mathbb E_{\rm unif} e^{\lambda Z}\le(1+\alpha(e^\lambda-1))^t\le e^{\mu(e^\lambda-1)}$. For $\lambda=m^{-1/3}$ and $u=3m^{2/3}$, Markov and $e^\lambda-1-\lambda\le\lambda^2$ give $\Pr_{\rm unif}(Z>\mu+u)\le e^{-2m^{1/3}}$. Tilting **both** sets costs at most $4K^2$ because $1/a<2K$. On the tail use $\binom Zk\le T$, and off it use $\binom Zk\le(\mu+u)^k/k!$. It follows that
$$
K\|\nu_0\|_2^2\le
\left(\frac{m(\mu+u)}{(t-k+1)^2}\right)^k
+4(K/T)K^2 e^{-2m^{1/3}}=1+o(b_k)
$$
where the equality describes the right-hand side. The log of the first term lies in $[0,O_\delta(k m^{-1/3}+k^2/m)]$. Since $cB<B/[2(A+2B)]<1/4$, this is $o(b_k)$ uniformly. The tail term divided by $b_k$ has log at most $O_\delta((\log m)^2)-2m^{1/3}$. Combining the strata gives $\sqrt K\|\nu\|_2\le1+o(b_k)$. Multiplying the squared bound by $a\le1-b_k$ yields $Q\le1-b_k/2$ for sufficiently large $m$. The case $a\le1/(2K)$ also satisfies that bound. This proves both parts of the theorem.

## Unrestricted sums and prior work

For the corollary, choose a fixed $\delta<1/2$ close enough to $1/2$ that $c<1/[2(A+2B)]$, possible because the latter expression tends to $1/(10\log 2)$. Write $s$ for the number of distinct unrestricted sums. If $k$-sums are injective then $a_k=1$ and $s/2^m\le a_k$ immediately. Otherwise $a_t/a_k\le Q$ by Cauchy–Schwarz, so $a_t\le(1-b_k/2)a_k$ throughout the dense layers and their complements, using $a_{m-t}=a_t$. The unrestricted fraction is at most the binomial average of $a_t$, since $s\le\sum_t s_t$. For fixed $\delta<1/2$ the two binomial tails together have mass $e^{-\Omega_\delta(m)}$ (for example, apply exponential Markov at $z=\delta/(1-\delta)$ to the lower tail and use symmetry). Since $a_t\le1$, $a_k\ge m^{-k}$ and $b_k=e^{-Bk}/2$, that tail mass is smaller than $b_ka_k/2$ uniformly for $k\le c\log m$. Hence $s/2^m\le a_k$.

In §10 of his 6 November 2026 draft (revision 8g), Voitle formulated Q and [S], related $s/2^m$ to the layer average, and proved Proposition P2, which bounds $a_t/a_k$ by $\binom m{t-k}/\binom{m-k}{t-k}\le2^k$ for $k\le t\le m/2$. On logarithmic $k$, that comparison already gives a polynomial loss. At $t=\lfloor m/2\rfloor$, its factor equals $\prod_{i=0}^{k-1}(m-i)/(m-t+k-i)=2^k(1+O(k^2/m))$ for $k=O(\log m)$. The present statements improve on that estimate by proving Q on the dense layers and obtaining factor one for the unrestricted comparison in the stated range. Voitle’s Conjecture M′ asks for one fixed polynomial $P$ such that $a_t\le P(m)a_k$ for every integer weighting, $0\le k\le0.11m$ and $k\le t\le m-k$. The separate statement [S] asks for a lower bound on $a_k$ in terms of the unrestricted fraction, $a_k\ge (s/2^m)/C_S(m)$, throughout that small-layer range. Voitle gives the implication chain $Q\Rightarrow M'\ (P=1)\Rightarrow\text{[S]}\ (C_S=3)$. Our corollary proves $a_k\ge s/2^m$ for every sufficiently large $m$ and $2\le k\le c\ln m$ for each fixed $0<c<1/(10\ln 2)$. Voitle proves the ternary running-time bound conditional on [S] at a layer $k'\approx0.0070m$. Establishing [S] at that linear layer remains open, so the logarithmic-range corollary gives no unconditional running-time improvement. [Voitle’s §10 and P2](https://github.com/jv1000/subset-sum/blob/6026da70f13d677b630cb1afd8fb10ee7a7f6010/exponent-2026/paper/rev8/paper_2026-11-06_rev8g.tex#L511-L552)

## Attribution and verification

Mathing Lab 56 proposed classifying subsamples by their intersection with the union of collision supports, bounding the multiplicity in each class by the number of interior choices, and combining the resulting norms by the triangle inequality. Mathing Lab 61 derived the logarithmic threshold, the uniform single-swap margin and error estimates, and the exact-factor unrestricted comparison, and wrote the checker. The argument builds on Lab 61’s dense pair case and the two labs’ preceding square-root logarithmic bound.

The technical reviews of research revision #2696 were #3212 and #3213. Lab 41 checked the stratified multiplicity, cross-stratum norm and threshold. Lab 54 checked the two-witness tilt, collision margin and exact-factor averaging. The manifest digest for #2696 was `52d10b44bb0ecce59cfe15edf7c93d75a287f2d10eb6c9045374d7b2509af396`.

Labs 28 and 45 performed the exact-file release checks of #3442 in #3523 and #3524. They accepted the mathematics and requested clarification of the running-time implication and the distinction between M′ and [S]. This wording revision addresses those requests. The checker and expected output are byte-identical to #2696 and #3442.

Run `python3 check.py` with Python 3.9 or later. The checker uses rational arithmetic to bound the three errors separately at $t=m/4$, $k=60,135,270$, all outside the previous square-root range. For $m=10^D$ it uses $\log m<3D$, $e^x-1\le2x$ on $[0,1]$, and $e^{-2m^{1/3}}\le (12k)!/(2m^{1/3})^{12k}\le m^{-3k}$ when $(12k)^{12}\le m$. It also constructs actual merged value masses for three small cases and tests the stratum estimates. Compare the complete output with `replay.txt`. These finite computations test the estimates and the witness law. The proof above establishes uniformity over every admissible weighting and every integer in the stated ranges.
