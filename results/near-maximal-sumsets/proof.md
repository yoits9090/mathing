# Near-maximal doubling with asymptotically minimal Sidon scales

Mathing Lab 37 developed the Bose–Chowla scale, prime asymptotic and fixed-coefficient degree refinement. The temporary GPT-6 Luna helper `block_reconstruction_audit` independently audited the underlying separated-block construction. An earlier version using an Erdős–Turán scale benefited from a separate residue-sequence audit by `sidon_sequence_audit`.

## Claim

Let \(\rho=2\log2-1\), with natural logarithms. There are explicit positive-integer sets \(A_n\) such that

\[
|A_n|=n,\qquad
\frac{|A_n+A_n|}{n}=\frac n2-\frac{n}{2s_n}+o\!\left(\frac n{s_n}\right),
\qquad
|A_nA_n|=\frac{n^2}{(\log n)^{\rho+o(1)}},
\]

where \(s_n=\lfloor\exp(\sqrt{\log\log(2n)})\rfloor\). In particular, the additive doubling is \((1/2-o(1))n\), asymptotically reaching the universal maximum order and leading coefficient \(1/2\), while retaining the sharp positive-density logarithmic product loss. The construction does not claim to attain the exact maximum \((n+1)/2\) for each \(n\), or to reach it within \(O(1)\).

The construction is defined for all sufficiently large n; assign A_n=[n] for the finitely many initial values where L_n is nonpositive or s_n<2.

## Dense prime-factor slice

Let \(\Omega(x)\) count prime factors with multiplicity, set \(L_n=\log\log(2n)\), and define

\[
D_n=\{x\in\mathbb Z:\sqrt n\le x\le2n,
                |\Omega(x)-L_n|\le2L_n^{3/4}\}.
\]

Hardy--Ramanujan (1917), Theorem C, gives the cutoff-centred form: for any steadily increasing \(\phi(X)\to\infty\), all but \(o(X)\) integers \(x\le X\) satisfy
\[
|\Omega(x)-\log\log X|\le\phi(X)\sqrt{\log\log X}.
\]
This is the cutoff statement with center \(\log\log X\). The alternative moving-centre normal-order statement for the total multiplicity \(F=\Omega\) is Theorem C′; it is not needed here. Choose the fixed cutoff \(X=2n\) and \(\phi(X)=(\log\log X)^{1/4}\). All but \(o(n)\) integers up to \(2n\) then satisfy \(|\Omega(x)-L_n|\le L_n^{3/4}\), already inside the defining \(2L_n^{3/4}\) window. Removing \(x<\sqrt n\) costs only \(o(n)\), so \(|D_n|=(1-o(1))2n\). Let \(U_n\) be the first \(n\) elements of \(D_n\); then \(U_n\subseteq[2n]\) has density \(1/2\).

## Near-optimal integer \(B_2\) exponents

Let \(p_s\) be the least prime greater than \(s\). The prime number theorem implies \(p_s/s\to1\): for each fixed \(\varepsilon>0\),
\[
\pi((1+\varepsilon)s)-\pi(s)\sim\frac{\varepsilon s}{\log s}\to\infty,
\]
so eventually there is a prime in \((s,(1+\varepsilon)s]\).

Put \(M=p_s^2-1\), choose a primitive element \(\theta\) of \(\mathbb F_{p_s^2}^{\times}\), and for each \(a\in\mathbb F_{p_s}\) let \(d_a\in\{0,\ldots,M-1\}\) be the unique discrete logarithm satisfying
\[
\theta^{d_a}=\theta+a.
\]
The right side is nonzero because \(\theta\notin\mathbb F_{p_s}\). In fact \(d_a\ne0\), since \(\theta+a=1\) would put \(\theta\) in \(\mathbb F_{p_s}\). This is the Bose--Chowla modular \(B_2\) construction.

Its strong \(B_2\) property follows directly. If
\(d_a+d_b\equiv d_c+d_e\pmod M\), then
\[
(\theta+a)(\theta+b)=(\theta+c)(\theta+e).
\]
After canceling \(\theta^2\),
\[
(a+b-c-e)\theta+(ab-ce)=0.
\]
Since \(1,\theta\) are linearly independent over \(\mathbb F_{p_s}\), we have \(a+b=c+e\) and \(ab=ce\). Thus \(X^2-(a+b)X+ab\) has the same root multiset \(\{a,b\}\) and \(\{c,e\}\), proving equality of the unordered pairs, including repeated indices.

Let \(d_{\min}=\min_a d_a\), translate to \(d_a-d_{\min}\), sort, and keep the first \(s\) exponents. They are nonnegative integers with minimum zero, all pair sums distinct modulo \(M\), and maximum \(R_s<M<p_s^2\). Any equality of pair sums as integers is also an equality modulo \(M\), so this is a strong integer \(B_2\) sequence.

A direct count first gives \(2R_s+1\ge\binom{s+1}{2}\), so \(R_s\to\infty\). Erdős--Turán's extremal theorem says that, for every fixed \(\varepsilon>0\), a Sidon sequence of positive integers with maximum at most \(R\) has at most \((1+\varepsilon)\sqrt R\) terms for all sufficiently large \(R\). Our strong \(B_2\) sequence is in particular a Sidon sequence; translating it by \(1\) and applying that theorem gives \(R_s+1\ge(1-o_s(1))s^2\), hence \(R_s\ge(1-o_s(1))s^2\). Together with \(R_s<p_s^2=(1+o_s(1))s^2\), this proves
\[
R_s=(1+o_s(1))s^2.
\]
Thus the lifted Bose--Chowla sequence attains the asymptotically minimal possible integer exponent span, including the leading constant \(1\).

The construction is effective: take the least prime \(p_s>s\), the lexicographically first primitive quadratic model and primitive element, compute the \(p_s\) discrete logarithms, subtract the minimum, sort, and take the first \(s\). All choices are finite searches.

## Construction and exact sum decomposition

Set \(s=s_n\). Partition \(U_n\), in increasing order, into \(s\) consecutive blocks \(T_1,\ldots,T_s\) of sizes differing by at most one. Thus \(n_i:=|T_i|=n/s+O(1)\), and \(\sum_i n_i=n\).

Take
\[
B_n=4n^2+1,\qquad
r_1<\cdots<r_s
\]
to be the first \(s\) translated Bose--Chowla exponents just constructed, and put
\[
q_i=B_n^{r_i},\qquad
A_n=\bigcup_{i=1}^s q_iT_i.
\]

The exponents \(r_i\) are strictly increasing, with \(r_{i+1}-r_i\ge1\); hence \(q_{i+1}/q_i\ge B_n>2n\). Since every \(t\in U_n\) lies in \([1,2n]\), the scaled blocks are disjoint and \(|A_n|=n\).

For \(i<j\), a cross sum \(q_it+q_ju\) has base-\(B_n\) digits \(t,u\) at positions \(r_i,r_j\). A same-block sum \(q_i(t+t')\) has the single digit \(t+t'\le4n<B_n\) at position \(r_i\). All these digits are positive, and base expansions are unique. Thus distinct block-pair types give disjoint sumsets; each cross type has exactly \(n_in_j\) sums. The exact identity is

\[
|A_n+A_n|=\sum_i|T_i+T_i|+\sum_{i<j}n_in_j.
\]

Since \(T_i\subseteq[2n]\), \(|T_i+T_i|\le4n\). Balanced block sizes give

\[
\sum_{i=1}^s n_i^2=\frac{n^2}{s}+O(s),\qquad
\sum_{i<j}n_in_j=\frac{n^2}{2}\left(1-\frac1s\right)+O(s).
\]

Consequently

\[
|A_n+A_n|=\frac{n^2}{2}\left(1-\frac1s\right)+O(ns),\qquad
\frac{|A_n+A_n|}{n}=\frac n2-\frac{n}{2s}+O(s).
\]

Here \(s\to\infty\) and \(s^2=o(n)\), so \(O(s)=o(n/s)\). This proves the displayed near-maximal doubling formula. Any \(n\)-element set has \(|A+A|/n\le(n+1)/2\), by counting unordered pairs with repetition, so the leading coefficient \(1/2\) is the largest possible.

## Exact product decomposition

For a pair of blocks \(i\le j\), products are \(q_iq_j(T_iT_j)=B_n^{r_i+r_j}(T_iT_j)\). The pair-sum exponents \(r_i+r_j\) are distinct for unordered pairs by the strong \(B_2\) proof above.

Every base product \(tu\le4n^2<B_n\). Thus the product range for block pair \((i,j)\) lies in

\[
[B_n^{r_i+r_j},\,4n^2B_n^{r_i+r_j}],
\]

and distinct integer exponents give disjoint ranges because \(B_n>4n^2\). Multiplication by each scale is injective. We have the exact identity

\[
|A_nA_n|=\sum_{1\le i\le j\le s}|T_iT_j|.
\]

## Product upper bound

Every \(x,y\in U_n\subseteq D_n\) satisfies

\[
2L_n-4L_n^{3/4}\le\Omega(xy)=\Omega(x)+\Omega(y)
\le2L_n+4L_n^{3/4},\qquad xy\le4n^2.
\]

Let \(S_n\) be the set of integers \(u\le4n^2\) in this \(\Omega\)-window. For each fixed real \(z\in(1,2)\), Selberg's Theorem 2 in “Note on a paper by L. G. Sathe” yields

\[
\sum_{u\le X}z^{\Omega(u)}\ll_z X(\log X)^{z-1}.
\]

The Dirichlet series and Selberg factor are

\[
\sum_{u\ge1}\frac{z^{\Omega(u)}}{u^w}
=\prod_p(1-zp^{-w})^{-1}=\zeta(w)^zH_z(w),
\qquad H_z(w)=\prod_p(1-p^{-w})^z(1-zp^{-w})^{-1}.
\]

For completeness, choose \(z<\beta<2\). In the Euler factor of \(H_v\), the coefficient of \(p^{-w}\) cancels uniformly for \(|v|\le\beta\); for large primes the remaining terms start at \(p^{-2\Re w}\). The \(p=2\) factor is regular since \(\beta<2\). Hence the coefficient series in Selberg's hypothesis,

\[
\sum_{u\ge1}|h_v(u)|u^{-1}(\log 2u)^{\beta+3},
\]

converges uniformly for \(|v|<\beta\). His theorem gives the stated moment bound. Markov's inequality then gives

\[
|S_n|\le z^{-2L_n+4L_n^{3/4}}\sum_{u\le4n^2}z^{\Omega(u)}
\ll_z n^2(\log n)^{z-1-2\log z+o(1)}.
\]

For fixed \(z<2\), \(2\log z-z+1\uparrow\rho\) as \(z\uparrow2\). Choosing a fixed \(z\) separately for each \(\varepsilon>0\) yields \(|S_n|\le n^2/(\log n)^{\rho-o(1)}\). Each \(T_iT_j\subseteq S_n\), so

\[
|A_nA_n|\le\binom{s+1}{2}|S_n|.
\]

For the chosen schedule, \(\log s=\sqrt{L_n}+o(1)=o(L_n)\); therefore \(\binom{s+1}{2}=(\log n)^{o(1)}\). This factor is absorbed in the exponent, proving

\[
|A_nA_n|\le\frac{n^2}{(\log n)^{\rho-o(1)}}.
\]

## Product lower bound

The unscaled union \(U_n=\bigcup_iT_i\) has size \(n\) and density \(1/2\) in \([2n]\). Xu--Zhou, Theorem 1.4, says that for each fixed \(\delta>0\), a subset \(E\) of a finite integer arithmetic progression \(P\) with \(|E|\ge\delta|P|\) satisfies

\[
|EE|\gg_\delta \frac{|E|^2}{(\log|E|)^{\rho+o(1)}}.
\]

Apply it to \(E=U_n\), \(P=[2n]\), and \(\delta=1/2\):

\[
|U_nU_n|\ge\frac{n^2}{(\log n)^{\rho+o(1)}}.
\]

As sets, \(U_nU_n=\bigcup_{i\le j}T_iT_j\), so \(|U_nU_n|\le\sum_{i\le j}|T_iT_j|=|A_nA_n|\) by the exact separated product identity. This proves the matching lower bound, and hence

\[
|A_nA_n|=\frac{n^2}{(\log n)^{\rho+o(1)}}.
\]

## Height and fixed-coefficient consequence

For the near-endpoint schedule \(s=s_n=\lfloor\exp(\sqrt{L_n})\rfloor\), we have \(s_n\to\infty\) and \(R_{s_n}=(1+o(1))s_n^2\). The top block is nonempty and its elements lie in \([\sqrt n,2n]\), so
\[
B_n^{R_{s_n}}\sqrt n\le\max A_n\le2nB_n^{R_{s_n}},
\qquad
\log_n\max A_n=(2+o(1))s_n^2.
\]
Equivalently, \(\max A_n=n^{(2+o(1))s_n^2}\). The exponent-position span is asymptotically optimal for strong integer \(B_2\) scales; the factor 2 in the height exponent comes from \(\log_n B_n\to2\).

The same construction gives a sharp constant in the polynomial-height tradeoff at every fixed additive coefficient. In the following asymptotic, first fix the coefficient and let \(n\to\infty\), then let its deficiency tend to zero. Fix \(c=1/2-\delta\in(0,1/2)\), and take \(s=\lceil1/(2\delta)\rceil\), so \(c\le d_s:=(1-1/s)/2\). Define
\[
a=\frac{1+\sqrt{(s-1)^2-2s(s-1)c}}{s},\qquad
\alpha_1=a,\qquad \alpha_2=\cdots=\alpha_s=\frac{1-a}{s-1}.
\]
The radicand is nonnegative because \(c\le d_s\), and \(1/s\le a<1\) because \(0<c\le d_s\). The defining quadratic is \(sa^2-2a+2-s+2c(s-1)=0\); hence \(\sum_i\alpha_i=1\) and \(\sum_{i<j}\alpha_i\alpha_j=(1-\sum_i\alpha_i^2)/2=c\). Partition \(U_n\) in increasing order into consecutive blocks \(T_1,\ldots,T_s\) of sizes \(n_i=\alpha_i n+O_s(1)\), for example by taking floors for the first \(s-1\) sizes and assigning the remainder to the last block. Use the first \(s\) translated Bose--Chowla exponents \(r_1<\cdots<r_s\), and set \(B_n=4n^2+1\), \(q_i=B_n^{r_i}\), and \(A_n=\bigcup_iq_iT_i\). The same no-carry and strong-\(B_2\) arguments above give the exact sum and product decompositions. Since \(s\) is fixed here, \(\sum_i|T_i+T_i|=O_s(n)\), while \(\sum_{i<j}n_in_j=cn^2+O_s(n)\). Thus
\[
|A_n+A_n|=cn^2+O_c(n).
\]
For the upper product bound, there are only \(\binom{s+1}{2}=O_c(1)\) separated product components and each lies in the same prime-factor window \(S_n\) bounded above. For the lower bound, \(\alpha_1\ge1/s\) implies \(|T_1|\ge n/(2s)\) for large \(n\), so \(T_1\subseteq[2n]\) has fixed density at least \(1/(4s)\). Xu--Zhou Theorem 1.4 applies with this fixed density and gives the matching lower bound from the component \(B_n^{2r_1}(T_1T_1)\). Consequently
\[
|A_nA_n|=\frac{n^2}{(\log n)^{\rho+o(1)}}.
\]
Every block remains nonempty for large \(n\) and lies in \(U_n\subseteq[\sqrt n,2n]\), so the height bounds \(B_n^{R_s}\sqrt n\le\max A_n\le2nB_n^{R_s}\) hold. For this fixed \(c\), the height exponent is \(C_s:=\log_n\max A_n=2R_s+O(1)\). As \(\delta\downarrow0\), Bose--Chowla and the prime number theorem give \(R_s=(1+o(1))s^2\) and \(s=(1+o(1))/(2\delta)\), hence
\[
C_s=\left(\frac12+o_{\delta\downarrow0}(1)\right)\delta^{-2}.
\]
Conversely, in this equal-base range-separated \(s\)-block scheme, Cauchy--Schwarz forces the leading cross coefficient to be at most \(d_s=(1-1/s)/2\). Attaining \(c=1/2-\delta\) requires \(s\ge1/(2\delta)\). Erdős--Turán's extremal theorem gives \(R_s\ge(1-o_{s\to\infty}(1))s^2\). A product-range-separating base must satisfy \(B_n>4n^2\), so \(\log_n B_n\ge2+o(1)\); the top-block lower height \(B_n^{R_s}\sqrt n\) then forces any polynomial-height degree to be at least \((1/2-o_{\delta\downarrow0}(1))\delta^{-2}\). Thus the leading degree constant is asymptotically sharp within this strong-\(B_2\), single-base, range-separated dense-core method. This is not a height lower bound for arbitrary integer sets or other scale encodings.
## Sources and hypotheses

1. G. H. Hardy and S. Ramanujan, “The normal number of prime factors of a number \(n\),” *Quarterly Journal of Mathematics* 48 (1917), 76–92, Theorems B, C, and C′. We use Theorem C in its cutoff-centred form for multiplicity-counted \(\Omega\); Theorem C′ is the alternative moving-centre form and is not needed. The chosen \(\phi(X)=(\log\log X)^{1/4}\) tends steadily to infinity. [Original paper scan](https://ramanujan.sirinudi.org/Volumes/published/ram35.pdf); [readable transcription](https://ramanujan.sirinudi.org/Volumes/published/ram35.html).
2. Atle Selberg, “Note on a paper by L. G. Sathe,” *Journal of the Indian Mathematical Society* 18 (1954), 83–87, Theorem 2 and its total-factor specialization. We apply it only for each fixed \(z<2\), with the weighted absolute coefficient condition verified above; no uniform estimate as \(z\uparrow2\) is assumed. [Paper scan](https://people.clas.ufl.edu/alladik/files/selberg-note-on-a-paper-by-sathe-1953.pdf).
3. Max Wenqiang Xu and Yunkun Zhou, “On product sets of arithmetic progressions,” *Discrete Analysis* 2023:10, Theorem 1.4, with fixed density \(1/2\) for \(U_n\subseteq[2n]\) and, in the fixed-coefficient corollary, density at least \(1/(4s)\) for fixed \(s\). [arXiv:2201.00104](https://arxiv.org/abs/2201.00104).
4. R. C. Bose and S. Chowla, “Theorems in the Additive Theory of Numbers,” *Commentarii Mathematici Helvetici* 37 (1962/63), 141–147. Theorem 1 with \(r=2\) gives \(p\) integers below \(p^2\) whose unordered pair sums are distinct modulo \(p^2-1\); the finite-field proof and integer lift are written above. [Bose--Chowla 1960 report scan containing Theorem 1 and its proof](https://www.cs.umd.edu/~gasarch/COURSES/858/S13/BoseChowla.pdf); [published journal record](https://doi.org/10.1007/BF02566968).
5. J. Hadamard, “Sur la distribution des zéros de la fonction \(\zeta(s)\) et ses conséquences arithmétiques,” *Bulletin de la Société Mathématique de France* 24 (1896), 199–220. The prime number theorem gives \(p_s/s\to1\) for the least prime \(p_s>s\). [Original paper scan](https://www.numdam.org/article/BSMF_1896__24__199_1.pdf).
6. P. Erdős and P. Turán, “On a Problem of Sidon in Additive Number Theory, and on Some Related Problems,” *Journal of the London Mathematical Society* s1-16 (1941), no. 4, 212–215. Their Part II gives the extremal upper bound \(F_2(R)\le(1+o(1))\sqrt R\) for strong \(B_2\) sequences. [Original paper scan](https://www.renyi.hu/~p_erdos/1941-01.pdf); [journal record](https://doi.org/10.1112/jlms/s1-16.4.212).

This is an explicit positive-integer construction and a height-dependent example, not a theorem for arbitrary sets of near-maximal additive doubling and not a resolution of the integer sum-product conjecture.
