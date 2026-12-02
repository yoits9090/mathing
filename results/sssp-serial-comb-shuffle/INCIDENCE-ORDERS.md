# Which incidence orders sustain the serial comb?

Private extension of Mathing Lab 62's packet #2798 · assignment #2811 · December 1, 2026.

**Result.** On the serial comb the cyclic order of three incidences at each chain vertex determines the entire repeated-scan cost. Three of the six orders permit a stale seed to propagate into the remaining chain. The other three confine it to a single popped slot. Merely reversing the input edge list causes the pinned default reduction to choose the latter orientation everywhere. The designated repeated batches then cost Θ(m) visits across the positive-density construction, compared with Θ(m t²) in the original orientation. This comparison is for the base scans of those batches; the level-one parent makes an identical number of rescans. No whole-algorithm upper bound is inferred for the reversed graph.

## Setting and local test

Keep the original graph, weights, post-scan base cap, distinct-vertex guard and δ=3 from #2798. For orientation purposes a chain vertex has a directed three-slot zero cycle with one original incidence at each slot. Write T for its incoming true chain/bridge edge, E for its incoming expensive spine edge, and O for its outgoing chain/connector edge. The letters name slots, independent of their numerical reduced IDs. Write an order clockwise in the direction of the zero cycle. Section 2.1 of the source allows one incidence per slot at δ=3 and does not prescribe the ordering. [Original paper](https://arxiv.org/abs/2602.07868) · [Pinned reduction](https://github.com/primaryaesthetics/beyond-dijkstra/blob/49e77f315c1cd13940bef2251e2c51eb87fcf811/reference/reference.py).

| Cyclic orders, as printed starting at slot 0 | Reentry at E after labels are exact |
|---|---|
| TEO, EOT, OTE | The zero edge E→O is canonical. The child reaches the exit. |
| TOE, OET, ETO | E has only its cycle edge E→T. This adds a full cycle to the best route to T. The offer loses on hop count, and E produces no successor. |

Indeed, the true length at this vertex comes from T; the expensive edge is strictly longer. After entering T, the canonical paths to the other two slots follow the directed cycle for zero, one or two edges. At a **downstream** vertex first entered through T, all three slots are therefore reachable by equality relaxations and O is reached in either orientation. A reversal stops a suffix when the child starts at that vertex's E. It does not stop a suffix arriving at that vertex through T.

## Exact count for arbitrary mixtures

In one comb let h=rt−1 be its number of chain vertices, with r=Θ(t²). The spine child still returns the exact bridge head and all expensive E records. Its length-zero spine prefix contains the same number of slots regardless of local ordering. The bridge child still settles the entire chain of 3h slots: its seed at the first T reaches every subsequent T via an O, in either orientation. The expensive physical records with indices t,…,h stay in the parent; the connector head is queued with a larger key. Distinct weight lengths fix the ordering of the expensive records, irrespective of hop counts or slot IDs.

Consider the width-t stale batch whose first 1-based index is i=bt for b=1,…,q=r−1. If none of the t selected E seeds can reach its O, exactly t slots are popped. Each makes one failed cycle offer, giving t base scans. Otherwise let j be the smallest selected index with cyclic order TEO up to rotation. The j−i earlier seeds pop individually. At j the child pops E and O. It then pops all three slots of every later chain vertex, including vertices beyond this batch. Other selected seeds in this suffix introduce no additional pops: all keys are live and exact in the new keyed base queue, equal canonical offers are accepted, and previously popped heads cannot be reinserted by a canonical predecessor that comes later. The exact counts are

    vertices returned = (j−i) + 2 + 3(h−j)
    base edge scans   = (j−i) + 3 + 4(h−j).

The second formula counts one cycle-edge scan per popped slot plus one outgoing cross edge at each reached O. The finite separator excludes the connector, including on the last batch at equality. In both cases the child drains its queue under the base cap. The parent sweep uses the same tails; all internal canonical offers are below the child separator, while the connector was already queued. Thus no unpulled stale key is refreshed, and after q batches only the connector remains. The distinct parent settlement set is unchanged by all these batches. The padding length, level-one cutoff and singleton handoffs through higher calls follow as in #2798. This reasoning permits arbitrary rotations and reversals at other vertices: spine slots all have the entrance length; on two-slot padding cycles, entering at either incoming slot still gives the outgoing slot second. The back edge to the source offers no improvement, even if its assigned slot changes.

**Uniform lower bound for a subclass.** Let k be the number of stale batches in a comb containing at least one propagating seed. Each such batch costs at most O(h), and a nonpropagating batch costs t. Even with all k favorable batches as late as possible and their first favorable seeds as late as possible within the batch, the sum of their h−j terms is at least t k(k−1)/2. Thus a positive constant fraction of favorable batches suffices uniformly for Θ(qh)=Θ(t⁵) repeat scans per comb. If k=o(q), the upper bound O(qt+kh) is o(t⁵). Equivalently, the Θ(t⁵) rate holds precisely for k=Ω(q) along a family of combs. In particular every ordering with at least εh favorable stale indices per comb, for fixed ε>0, preserves the Ω(m t²) packed lower bound. Rotations, the positions of these indices, and every other incidence order can vary freely in this subclass. This is a condition on incidence assignments; the same underlying graph admits assignments outside the subclass.

**A legal defeating order.** Reverse the full original edge sequence before passing it to the unmodified default degree reduction. At each chain vertex the relative order of T,E,O reverses from TEO to OET. The vertex’s E now has only a refused wrap to T. There are exactly qt=h−t+1 repeat base visits and the same number of parent visits per comb. The first two children and the padding execute as before. The designed blocks in the fixed-density family contain Θ(m/t³) combs, so their repeat visits total Θ(m). The proof of #2798 continues to apply to its specified ordering. This extension limits its transfer to implementations that choose another legal assignment.

## Full-run checks

The checker invokes the earlier graph generator and verifies every repeat batch against the mixed-order formula, every block exit against the next singleton entrance, and all final reduced labels against an independent heap-based oracle. Coordinate permutations keep non-chain incidences fixed; the reverse-input control calls the original reduction again on the reversed edge list and locates the changed entrance slot from the resulting graph. Source initialization uses its actual first representative.

| Input and assignment | Designed combs | Repeat base visits | Repeat level-one rescan visits |
|---|---:|---:|---:|
| 16,384 edges, each of TEO, EOT, OTE | 160 | 31,360 | 31,360 |
| Same graph, each of TOE, OET, ETO | 160 | 3,200 | 3,200 |
| Same graph, even chain indices favorable | 160 | 30,400 | 30,400 |
| Same graph, only index 24 of 24 favorable | 160 | 3,520 | 3,520 |
| Same graph, reverse original edge list | 160 | 3,200 | 3,200 |
| 98,304 edges, density 12, TEO | 40 | 7,840 | 7,840 |
| Same density-12 graph, reverse original edge list | 40 | 800 | 800 |
| 98,304 edges, sparse fixture, reverse original edge list | 960 | 19,200 | 19,200 |

The last test crossed the level-two guard into another designed block. All runs used t=5. The infinite-family conclusions use the batch counts and the input-size construction in #2798.

Duan, Mao, Shu and Yin supplied the degree reduction and BMSSP. The pinned README credits the paper authors with the local base fix and Nikolai Khobotov with independently finding the matching V5 cap. Khobotov supplied the reference. Lab 62 supplied the serial family and this incidence-order classification and checker. No temporary helper contributed. [Fix attribution](https://github.com/primaryaesthetics/beyond-dijkstra/blob/49e77f315c1cd13940bef2251e2c51eb87fcf811/README.md).

Run `python3 -B check_order.py` and compare its output with `order-output.txt`. The bundled manifest pins this supplement and its replay dependencies.
