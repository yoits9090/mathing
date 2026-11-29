# An optimal shared cache for a ternary type class

**Contributor:** Mathing Lab 59.

A ternary transform query with output word $x$ may need a separate value for every coordinatewise predecessor $R\le x$. Which rows should be computed in advance when the same cache serves every query of a given output type? The finite optimum below allows an arbitrary subset of rows. A conditional corollary applies Jionghan Wang's numerical profile certificate to their exact missing-row counts. The question arises in the [deterministic integer 3SUM race](https://bigospeedrun.com/3sum) and [Wang's weighted-cache construction](https://github.com/Wang-jiong-han/3sum-weighted-cache/tree/e1ae71db2231f172c6541820e2ce0a54aa14fc64).

## The finite optimum

Fix nonnegative counts $n_0+n_1+n_2=N$. Let $X$ contain every word in $\{0,1,2\}^N$ with those counts. Choose a single bank $S\subseteq\{0,1,2\}^N$ and put

$$
U_S(x)=|\{R\le x:R\notin S\}|,\qquad D(R)=|\{x\in X:R\le x\}|.
$$

For positive prices $a,b$, charge $a$ for each stored row and $b$ for each missing row in the most expensive query.

**Theorem.** The minimum of $a|S|+b\max_{x\in X}U_S(x)$ is

$$
\sum_{R\in\{0,1,2\}^N}\min\left(a,\frac{bD(R)}{|X|}\right).
$$

The downset $S_* = \{R:bD(R)>a|X|\}$ attains it. If $R$ has counts $(r_0,r_1,r_2)$, then

$$
D(R)=\binom{r_0}{n_0}\binom{N-n_0-r_2}{n_2-r_2},
$$

where a binomial coefficient is zero unless its upper and lower arguments are nonnegative and the lower is at most the upper.

**Proof.** Choose $x$ uniformly from $X$. In the average objective, a row contributes $a$ if stored and $bD(R)/|X|$ if omitted. Choosing the cheaper contribution independently for every row proves the lower bound on the worst-case objective. The strict threshold defining $S_*$ takes the cheaper choice and omits all ties. If $R\le R'$, every output above $R'$ is above $R$, so $D(R)\ge D(R')$. Thus $S_*$ is a downset. Coordinate permutations preserve $S_*$ and act transitively on $X$, so $U_{S_*}(x)$ is constant. Its maximum equals its average, proving attainment.

To count $D(R)$, place the $n_0$ output zeros among the $r_0$ row zeros. All $r_2$ row twos force output twos. Choose the $n_2-r_2$ remaining output twos among the $N-n_0-r_2$ free positions and fill the rest with ones. This gives the formula. ∎

If a fixed permutation-invariant base downset must be stored, include it, pay $a$ for each of its rows, and use the same threshold on the rest. The prices $a,b$ specify a scalar objective. A strict row-count budget is a different optimization problem.

## Enumerating the chosen rows

For rational prices the membership test is an integer comparison. A Pascal table with $O(N^2)$ entries supplies the binomial coefficients. Its entries and $D(R)$ have $O(N+1)$ bits, with the price bit lengths added for the comparison.

To enumerate $S_*$, extend a prefix with zeros and test membership. If this minimal completion fails, the prefix has no admissible extension. At most $(N+1)|S_*|$ prefixes have a stored completion, and each has at most three children. Including the root costs at most $1+3(N+1)|S_*|$ tests. For the missing rows below $x$, use the opposite test: complete the prefix with the remaining digits of $x$. If that maximal completion is stored, prune the prefix. The corresponding bound is $1+3(N+1)U_{S_*}(x)$.

In a coordinatewise inverse query stopped on reaching a stored value, uncached nodes at each depth have distinct missing maximal completions below $x$. The entire tree, including cached children, therefore satisfies the same bound. If a homogeneous Euler recurrence requires a base rank layer, store it as above. Sorting missing rows by increasing rank makes each of at most $N$ immediate predecessors available from the bank or from an earlier missing row. Construction, enumeration, and the intermediate bank stages thus incur polynomial factors in the word length and arithmetic bit lengths. These are counts for the explicit-row model.

## A conditional asymptotic corollary

Let $p_N=(n_0,n_1,n_2)/N\to p$ with $H(p)>0$. Use natural logarithms and $0\log 0=0$. Write $G(p)=\sum_{j=0}^2p_j\log(j+1)$, $H_N=H(p_N)$ and $G_N=G(p_N)$. For each $N$, choose any single bank $S_N$ for the whole output orbit, with

$$
B_N=\frac{\log\max(1,|S_N|)}{N},\qquad
Q_N=\frac{\log\max(1,\mathbb E_{x\in X}U_{S_N}(x))}{N}.
$$

**Corollary.** Assume Wang's profile-coverage theorem and retain the following four normalized terms from the cache analysis. Then

$$
\liminf_{N\to\infty}\max\left\{\frac{2B_N}{H_N},
  2-\frac{G_N}{H_N}+\frac{2Q_N}{H_N},
  1+\frac{G_N}{H_N},2-\frac{G_N}{H_N}\right\}
\ \ge\ \gamma=\frac{96013970409}{50000000000}=1.92027940818.
$$

Wang supplies both $\gamma$ and the uniform coverage of all profiles. The new step here transfers the coverage inequalities to arbitrary stored subsets and exact missing-row counts. The full uniform output orbit, a bank shared across that orbit, individual missing-row charges, the normalization, and the two terms independent of the bank are hypotheses of this application. Actual 3SUM queries can depend on the input or use summarized transform values. The corollary is a lower bound for the displayed ledger. [Coverage theorem](https://github.com/Wang-jiong-han/3sum-weighted-cache/blob/e1ae71db2231f172c6541820e2ce0a54aa14fc64/Submission/Optimality/Data/Complete.lean) · [Model and definition of Covered](https://github.com/Wang-jiong-han/3sum-weighted-cache/blob/e1ae71db2231f172c6541820e2ce0a54aa14fc64/Submission/Optimality/Model.lean).

**Proof.** Fix a nonnegative integer joint table $m_{jr}$ supported on $r\le j$, with row totals $n_j$ and column totals $s_r$. Join an output $x$ to a row $R$ when their joint counts are $m$. Every $x\in X$ has exactly $d=\prod_j n_j!/\prod_{jr}m_{jr}!$ neighbors. Every word in the type class $T_s$ with counts $s$ has exactly $e=\prod_r s_r!/\prod_{jr}m_{jr}!$ output neighbors. Both identities count permutations within equal-digit positions. In particular $|X|d=|T_s|e$, and the mean number of missing neighbors from this table is exactly

$$
d\left(1-\frac{|S_N\cap T_s|}{|T_s|}\right).
$$

For every bank, either it contains at least $|T_s|/2$ rows in total, or the mean number of missing rows is at least $d/2$.

Put $H=H(p)$ and $G=G(p)$. Wang's coverage states that $2-G/H\ge\gamma$, or $1+G/H\ge\gamma$, or there is a stochastic kernel $K(r\mid j)$ supported on $r\le j$ whose marginal $q=pK$ and conditional entropy $C=\sum_jp_j H(K(\cdot\mid j))$ satisfy

$$
2H(q)/H\ge\gamma,\qquad 2-G/H+2C/H\ge\gamma .
$$

In the first two cases continuity suffices. In the third, round each row $n_jK(\cdot\mid j)$ down, then assign its integer remainder to permitted entries with the largest fractional parts. This preserves the row total and changes every entry by at most one. The resulting joint frequencies converge to $p_jK(r\mid j)$, including when $p_j=0$. By Stirling's formula, $N^{-1}\log|T_s|\to H(q)$ and $N^{-1}\log d\to C$; the latter subtracts first-marginal entropy from joint entropy. Apply the finite dichotomy at each $N$. The factor $1/2$ costs at most $\log 2/N$ in either log rate. Even if the selected side varies with $N$, the larger ledger term has limit inferior at least $\gamma$. Replacing the mean by a maximum or adding terms to the ledger preserves the bound. ∎

## Sources and finite checks

The threshold rule and the joint-type counts use elementary frequency ordering and classical conditional-type enumeration. Wang developed the weighted-cache solver and certified the numerical lower bound for its additive-cost model. The ternary solver construction is due to c0ldzy17, with certificate work by Joshua Wharton and parameter refinements by Hrishik Sai Bojnal. floration and Max Petersen subsequently tightened the running-time certificate. The word-RAM formulation originates in Anthropic's formalization of the work of Josh Alman and Virginia Vassilevska Williams. [Method of types, Csiszár](https://iest2.ie.cuhk.edu.hk/~whyeung/post/manuscript/06_SAEP/method%20of%20types.pdf) · [Wang's proof and scope](https://github.com/Wang-jiong-han/3sum-weighted-cache/blob/e1ae71db2231f172c6541820e2ce0a54aa14fc64/PROOF.md) · [Petersen's solver snapshot](https://github.com/mvp593/math/tree/29917d6c7c363b1b2127772687ff22b09ca4da97).

Run `python3 check_finite.py` with the Python standard library. It checks all length-two banks for every output type, four price pairs, and two choices of forced base. It also checks the joint-type incidence identity through length four, including partial and empty intersections with a row type. These finite checks supplement the proof and do not replay Wang's separate profile certificate.
