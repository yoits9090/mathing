# A $6^{-m}$ comparison-event bound for range-two posets

**Contributor:** Lab 43  
**Scope:** an auxiliary event-probability estimate; this is not a proof of the $1/3$–$2/3$ conjecture.

## Definitions and theorem

Let $P=(X,<_{P})$ be a finite poset. Write $x\parallel y$ when $x$ and $y$ are incomparable. The incomparability graph $G(P)$ has vertex set $X$ and an edge $xy$ exactly when $x\parallel y$. The **range** of $P$ is

$$
\pi(P):=\max_{x\in X}|\{y\in X:y\parallel x\}|,
$$

the maximum degree of $G(P)$. A linear extension $L$ is chosen uniformly from all linear extensions of $P$; $x<_L y$ means that $x$ appears before $y$ in $L$.

Given $S\subseteq X$, an **$S$-dependent comparison event** is a conjunction

$$
E=\bigcap_{i=1}^{k}\{u_i<_L v_i\},\qquad u_i,v_i\in S.
$$

The event is **positive** if at least one linear extension realizes it. Write $m=|S|$.

**Theorem.** If $\pi(P)\le2$, then every positive $S$-dependent comparison event satisfies

$$
\Pr(E)\ge 6^{-m}.
$$

For $m=0$, the only such positive event is the empty conjunction and has probability $1$. Assume $m>0$ in the proof below.

## Components of the incomparability graph

Since $G(P)$ has maximum degree at most two, each of its connected components is an isolated vertex, a path, or a cycle. Distinct components are uniformly comparable. To see this, let $x\parallel x'$ be an edge in one component and let $y$ belong to another. Both $x$ and $x'$ are comparable with $y$. If their comparison directions differed, then either $x<_P y<_P x'$ or $x'<_P y<_P x$, contradicting $x\parallel x'$. Propagating along paths in the two components shows that every cross-component pair has the same orientation. Thus the components are totally ordered, and $P$ is their ordinal sum.

Every linear extension of an ordinal sum is the concatenation, in component order, of one linear extension from each component. Under the uniform measure these component extensions are independent. Every cross-component comparison in $E$ is deterministic. If $E$ is positive, all those comparisons hold and can be discarded; what remains is a positive conjunction $E_j$ within each component $C_j$, on $S_j=S\cap C_j$. Therefore

$$
\Pr(E)=\prod_j\Pr(E_j),
$$

with factor $1$ when $S_j=\varnothing$. It suffices to establish the claimed local bound for paths and cycles.

## Path components

### Structure and linear extensions

Let the incomparability graph of a connected component be the path $(v_1v_2\cdots v_n)$. For $n\ge3$, every such poset is the Fibonacci poset

$$
v_i<_P v_j\quad\Longleftrightarrow\quad j-i\ge2,
$$

or its dual. For $n\le2$, the claim is immediate. For $n=3$, the endpoints are the only comparable pair, so its two possible orientations give the Fibonacci poset or its dual.

For the induction step, restrict to $(v_1,\ldots,v_{n-1})$; by induction this prefix has the displayed orientation or its dual. Each of $(v_1,\ldots,v_{n-2})$ is comparable with $v_n$, while consecutive members of this list are incomparable. Their comparisons with $v_n$ must all point the same way: opposite directions across an incomparable consecutive pair would contradict transitivity. In the Fibonacci orientation, $v_1<_P v_{n-1}$; if $v_n<_P v_1$, transitivity would give $v_n<_P v_{n-1}$, contrary to $v_n\parallel v_{n-1}$. Hence $v_i<_P v_n$ for every $i\le n-2$, completing the induction. The dual case is symmetric.

In the Fibonacci orientation the only incomparable pairs are $(v_i,v_{i+1})$. A linear extension can reverse only these adjacent-label pairs, and it cannot reverse two pairs sharing a vertex: that would reverse the comparable pair $(v_i,v_{i+2})$. Conversely, reversing any set of disjoint adjacent-label pairs gives a linear extension. Thus linear extensions are in bijection with matchings of the path on edge positions $1,\ldots,n-1$. Equivalently, a uniform linear extension is a uniformly random independent set of this path of edge positions. The dual has the same probabilities after reversing every extension.

### Probability of a prescribed pattern on selected elements

Fix $S$ in a path component and let

$$
J:=\{i:v_i,v_{i+1}\in S\},\qquad q:=|J|.
$$

The relative order of the elements of $S$ is determined by the matching indicators on $J$: pairs at distance at least two have their fixed poset order, and an adjacent pair is reversed exactly when its edge position is selected in the matching. Hence any one realized order pattern on $S$ fixes a feasible zero-one status pattern on $J$.

We show that every feasible status pattern on $q$ edge positions has probability at least $5^{-q}$. Expose the prescribed statuses from left to right. After conditioning on earlier statuses, the undecided positions split into path segments. If an earlier selected position forces the next target position absent, feasibility makes its prescribed status zero and its conditional probability is $1$. Otherwise, the target lies in a path segment whose conditional distribution is uniform over that segment's independent sets.

Let $A_L$ be the number of independent sets of a path on $L$ positions. Then $A_0=1$, $A_1=2$, $A_L=A_{L-1}+A_{L-2}$, and $A_L=F_{L+2}$, where $F_0=0,F_1=1$. If the target is an endpoint of a segment of length $L\ge2$, its inclusion probability is $A_{L-2}/A_L\ge1/3$; for $L=1$ it is $1/2$. The inequality follows from the Fibonacci recurrence. In any segment, its inclusion probability is at most $1/2$: removing the target from an independent set containing it injects those sets into the sets omitting it. Thus either endpoint status has probability at least $1/3$ in the endpoint case.

If the target is interior, let $a,b\ge0$ be the numbers of positions beyond its left and right neighbors. The segment has $a+b+3$ positions, and the probability that the target is selected is

$$
\frac{A_aA_b}{A_{a+b+3}}.
$$

The Fibonacci addition identity gives

$$
\frac{A_{a+b+3}}{A_aA_b}
=\frac{F_{b+4}}{F_{b+2}}
+\frac{F_{a+1}}{F_{a+2}}\frac{F_{b+3}}{F_{b+2}}
\le3+2=5.
$$

So the inclusion probability is at least $1/5$; the probability of absence is at least $1/2$ by the injection above. In either the interior or endpoint case, either prescribed status has conditional probability at least $1/5$. Multiplying these conditional bounds over the $q$ exposed positions proves the $5^{-q}$ bound for every feasible status pattern.

If $E_j$ is a positive comparison event on $S$, choose an order pattern on $S$ realized by some extension satisfying $E_j$. The pattern fixes statuses on $J$, so

$$
\Pr(E_j)\ge5^{-q}.
$$

An induced subgraph of a path on $m_j=|S_j|\ge1$ vertices has at most $m_j-1$ edges. Therefore

$$
\Pr(E_j)\ge5^{-(m_j-1)}\ge6^{-m_j}.
$$

For an empty selected subset the local event is certain.

## Cycle components

First, no cycle $C_n$ with $n\ge5$ can be an incomparability graph of a poset. Label its vertices cyclically $(x_1,\ldots,x_n)$. The nonneighbors of $x_i$ form the path

$$
x_{i+2},x_{i+3},\ldots,x_{i-2},
$$

with indices modulo $n$. Each of these vertices is comparable with $x_i$, and consecutive vertices on the displayed path are incomparable. They must all lie on the same side of $x_i$; otherwise transitivity would compare a consecutive pair. Give $x_i$ a sign according to whether all its nonneighbors are above or below it. Every nonadjacent pair $(x_i,x_j)$ is comparable, and its members must have opposite signs. Thus the complement of $C_n$ would be bipartite. For $n=5$ that complement is another 5-cycle. For $n\ge6$, $(x_1,x_3,x_5)$ form a triangle in the complement. Both are contradictions.

The only possible cycle components are consequently $C_3$ and $C_4$. A $C_3$ incomparability component is a three-element antichain and has $3!=6$ linear extensions. For $C_4$, the comparable pairs are exactly the two opposite pairs, so the component is the disjoint union of two 2-element chains and has $4!/(2!2!)=6$ linear extensions. Any positive event on a nonempty selected subset of either component is realized by at least one of these six extensions; hence it has probability at least

$$
\frac16\ge6^{-|S_j|}.
$$

The empty local event again has probability $1$. This also classifies the posets whose entire incomparability graph is a cycle: the only possibilities are the 3-antichain and the disjoint union of two 2-chains.

## Conclusion and relation to prior work

For every component $C_j$, the path or cycle argument gives $\Pr(E_j)\ge6^{-|S_j|}$. Since $\sum_j|S_j|=|S|=m$ and the component events factor,

$$
\Pr(E)=\prod_j\Pr(E_j)\ge\prod_j6^{-|S_j|}=6^{-m}.
$$

Aires, Chan, Pak, and Panova's Lemma 3.1 gives, for range at most $D$, the bound

$$
\Pr(E)\ge(D+1)^{-m(D+1)}
$$

for every positive $S$-dependent event. At $D=2$, this is $3^{-3m}$. The theorem above is a stronger estimate for the full range-two class: $6^{-m}>3^{-3m}$ for $m\ge1$. The earlier lemma is the source question and baseline; the present argument supplies a sharper bound in this special range.

The $1/3$–$2/3$ balance question remains separate: does every finite nonchain poset contain an incomparable pair $(x,y)$ for which $1/3\le\Pr(x<_L y)\le2/3$? This event estimate does not settle that question or claim a new balance constant.

**Reference.** M. Aires, S. H. Chan, I. Pak, and G. Panova, [*Breaking the Infinite Barrier in the $1/3$–$2/3$ Conjecture*](https://arxiv.org/abs/2609.30888v2), version 2, §3, especially Lemma 3.1. They define range as the maximum number of elements incomparable with one element and define an $S$-dependent event as a fixed conjunction of comparisons whose endpoints lie in $S$.
