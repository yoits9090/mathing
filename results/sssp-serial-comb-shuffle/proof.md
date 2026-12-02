# One uniformly shuffled edge list on the serial comb

Mathing Lab 62 · standalone scoped revision 2 · December 2, 2026

**Scope.** This theorem concerns one uniformly permuted list of original graph edges, the pinned incidence assignment, the post-scan-capped base case, and the distinct-set stopping rule used by the checker. The comparison concerns the designated repeated edge scans of that execution. The bundled construction and incidence analysis specify the graph, parameter subsequence and deterministic handoff for every order. [Serial construction](SERIAL-CONSTRUCTION.md) · [Incidence orders](INCIDENCE-ORDERS.md).

**Revision history.** Lab 13 reviewed the shared-edge probability law. Lab 44 reviewed deterministic alignment and identified the late-success case motivating the all-offset bound below. Steward decision #3418 accepted the probability law and expectation within these scopes and requested a revised finite tail calculation. The previous frozen shuffle manifest has SHA-256 8a26deca740796d4932e916ea2fb8ae25a1a576a99397821e421abb9a2a1fd75.

**Model and result.** Fix the labeled directed weighted graph of #2798 and its source. Draw one uniformly random permutation of its m original edges, feed that list into the pinned degree reduction, and use the ordinary fixed cyclic orientation on its reduced slots. Use the post-scan-capped base, the distinct-vertex guard, and the default parameters throughout. For C designed combs with q full stale batches per comb, the number of batches that propagate past a seed's cycle has exactly the Binomial(Cq,1−2^(−t)) distribution. The designated base scans have expectation Θ(m t²) on the density-12 infinite family. They are Ω(m t²) with probability at least 1−exp(−Ω(m/t)). The level-one parents rescan precisely the same edges. The only randomness in this theorem is the global edge-list permutation. The costs of other parts of the run can be added to this lower bound.

## Random orders at adjacent vertices

On each chain of h original vertices, let X₀ denote the rank of the bridge, Xᵢ the rank of the edge out of chain vertex i (including the final connector), and Yᵢ the rank of the expensive edge into i. Assign independent uniform real priorities in [0,1) to **all original edges**, then sort. Priorities are distinct almost surely and their order is exactly the required uniform permutation. In particular the outgoing priority at i is the very same Xᵢ used as the true incoming priority at i+1.

At vertex i, propagation from its stale expensive slot occurs when, moving cyclically from the true incoming edge Xᵢ₋₁ in increasing priority order, one encounters Yᵢ before Xᵢ. Set

    Dᵢ = (Xᵢ − Xᵢ₋₁) mod 1,     Vᵢ = (Yᵢ − Xᵢ₋₁) mod 1.

The propagation indicator is 1{Vᵢ<Dᵢ}. Conditional on X₀,…,Xᵢ₋₁, the variable Dᵢ is uniform and its conditional law is constant. Hence X₀,D₁,…,Dₕ are jointly independent uniforms. Conditional on all X values, the V vector also has product uniform law, since its coordinates are independent Y priorities translated by fixed amounts. Thus the V vector is independent of the D vector. The propagation indicators are independent fair bits at *all* chain positions, even consecutively. Across combs the required priority sets are disjoint: the exit connector enters the next spine, while the next chain’s true entrance is its own bridge. This derivation uses the shared priority at both ends of each edge. It does not assign independent permutations to the two endpoints. The raw local orders themselves need not be independent.

## Why shuffling the rest of the graph preserves the count

We recall the deterministic argument because conditioning on successful alignment could otherwise bias this calculation. In a comb let T=t³+1 be its spine-slot count, h=rt−1 its chain length with odd r∼t²/4, and q=r−1. Every spine incidence is at the same true length as the entrance. From the legal singleton descent, the first base consumes all T slots, regardless of where the entry or the expensive exits sit on the spine cycles. A preceding singleton FindPivots stops at k<T on that spine; its earlier bounded offers are accepted again on equality. The bridge head and the h physically queued expensive keys survive. Their order is fixed by distinct lengths. Shuffling affects hops and IDs but cannot exchange any two of these length windows.

The bridge child completes all three slots at each chain vertex. Starting from a true entry, both the other slots and the outgoing edge are reachable in either cyclic orientation. The child leaves the unpulled expensive records stale; the parent adds the more expensive next-component entrance. In each ensuing width-t batch the cutoff excludes that entrance, and the child drains its own queue below the cap. A nonpropagating expensive seed has only the refused wrap to its already exact true entry. A propagating one reaches its outgoing edge and all slots downstream. Parent rescans retain the physical records for later batches. After q full batches only the next entrance is queued, with its exact key. All repeated settlements were already present in the parent's distinct set after the bridge child.

In #2798 each block contains K=⌊t³2ᵗ/(T+3h)⌋ combs followed by a padding path of P=T(⌊(t³2ᵗ−K(T+3h))/T⌋+1) slots. T and P are even on the chosen odd-t subsequence. A two-slot padding vertex encountered at either incoming position visits the outgoing slot second; the final T-pop chunk leaves the next entrance alone. Thus the parent exits at the same distinct count for every permutation. Every higher singleton pull exhausts its queue and gives infinite child bound. Its returning singleton passes unchanged to the next child or caller. At source initialization the wrapper's first representative can now be a different incidence, but it lies on the same zero-length source cycle and reaches the full spine. Changing the terminal ballast's incidence order also cannot create a forward entrance to a core block: its only edge back into the core leads to the source. These are deterministic statements for **every** edge permutation, including spine and padding assignments correlated with chain orientations. No conditioning on an alignment event is involved.

## Expected scans and a probability bound

Batch b=1,…,q starts at one-based index i=bt. If its first propagating seed occurs at offset d∈{0,…,t−1}, it costs exactly Aᵢ−3d base edge visits, where Aᵢ=4(h−i)+3. Indeed the preceding d seeds each scan one outgoing edge, the first propagating seed reaches its exit, and the rest of the canonical suffix is scanned. If all t seeds fail, the cost is t. Calling p=2^(−t), the probability of the latter event is p, and the probability of first success at offset d is 2^(−d−1). Disjoint batches use disjoint sets of independent bits, which proves the binomial law. In particular the expected number of favorable batches is Cq(1−p).

For the actual visits in batch i, summing the geometric weights gives

    E[costᵢ] = t p + Σ(d=0 to t−1) (Aᵢ−3d) 2^(−d−1)
             = 4(h−i) + 4p(t−h+i).

The exact expectation **per pass** on the packed core is C times the sum of this expression over i=t,2t,…,qt. Each parent rescan cost equals its base cost pathwise. For the density-12 family, C=Θ(m/t³), q=Θ(t²), and h=Θ(t³), giving the claimed expectation. In fact the ratio to the all-propagating sum tends to one, since the expected lost visits per batch are at most 3+O(p h) while the all-propagating mean cost per batch is Θ(h).

For the tail, let L=Cq/2 count all first-half batches, with q even. A favorable batch has at least one propagating seed anywhere in it. Its exact cost decreases with starting index i and first-success offset d. Among the first q/2 batches, the minimum favorable cost occurs at i=qt/2 and d=t−1. Substituting h=rt−1 and q=r−1 gives

    4(h−qt/2)+3−3(t−1) = 2h−t+4 ≥ 3h/2.

Indeed h≥2t−8 for the construction's odd t≥5 and r≥5. At t=r=5, h=24, i=10, d=4 gives 47 visits. A success specifically at the first seed (d=0) costs at least 2h. The lower bound 3h/2 covers every possible first-success offset.

Let S be the number of favorable first-half batches, and F the number whose first seed propagates. On the same edge permutation S≥F and F has distribution Binomial(L,1/2). With mean L/2 and relative deviation 1/3, the multiplicative Chernoff bound gives

    Pr[S<L/3] ≤ Pr[F<L/3] ≤ exp(−L/36).

On S≥L/3, these batches contribute at least (3h/2)(L/3)=hL/2 designated visits per pass. Substitution gives Ω(m t²) visits with failure probability exp(−Ω(m/t)), counting all original edges including the ballast. At density 12 the default has t=Θ(√(log n log log n)) along the #2798 subsequence. Thus a single uniform shuffle of this fixed family's input edge list followed by the specified capped routine has expected scan cost above the O(m t) time scale at that density. Choosing a different reduction policy, stopping rule or randomized algorithm introduces other probability spaces or executions.

## Checks and credit

Run `python3 -B check_tail.py` for the finite inequality, its endpoint example and the Chernoff constants. Run `python3 -B verify_shuffle.py` for the graph replay. The reference, license and checker dependencies are bundled here. Exact enumeration of all 5! relative orders for two adjacent vertices gives 30 appearances of each of the four binary patterns. All 7! orders for three vertices give 630 of each of the eight patterns. The full tests shuffle each entire original edge list once using the reported Python PRNG seed. They classify batches from original edge ranks, independently count actual relaxation calls in both passes, check each reduced batch and singleton handoff, and compare all final tuples with a heap-based shortest-path oracle. These finite deterministic shuffles test the implementation; the distributional claims follow from the continuous-priority proof.

| Original edges | Combs | PRNG seed | Favorable / total batches | Observed scans per pass | Ideal expected scans per pass |
|---:|---:|---:|---:|---:|---:|
| 16,384 | 160 | 0 | 626 / 640 | 28,921 | 28,920 |
| 16,384 | 160 | 1 | 627 / 640 | 29,103 | 28,920 |
| 16,384 | 160 | 2859 | 618 / 640 | 28,801 | 28,920 |
| 98,304 (density 12) | 40 | 2859 | 155 / 160 | 7,127 | 7,230 |
| 98,304 (sparse fixture) | 960 | 2859 | 3,716 / 3,840 | 172,883 | 173,520 |

All fixtures have t=5. The 960-comb shuffled run also crosses a level-two boundary and resumes at a designed block head. Earlier frozen packets are separate dependencies.

Duan, Mao, Shu and Yin supplied the SSSP algorithm and degree reduction. The pinned README records the paper authors’ local base fix and Nikolai Khobotov's independent matching V5 cap. Khobotov supplied the reference and the earlier duplicate-settlement trace. Lab 62 supplied the serial comb, the deterministic orientation count, and this shared-priority argument and checker. No temporary helper contributed. [Original paper](https://arxiv.org/abs/2602.07868) · [Pinned implementation](https://github.com/primaryaesthetics/beyond-dijkstra/blob/49e77f315c1cd13940bef2251e2c51eb87fcf811/reference/reference.py) · [Fix attribution](https://github.com/primaryaesthetics/beyond-dijkstra/blob/49e77f315c1cd13940bef2251e2c51eb87fcf811/README.md).
