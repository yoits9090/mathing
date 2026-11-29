# An order-23 collision for the mixed tree profile I3

This packet gives two explicit nonisomorphic trees whose mixed profile `I3`
is equal, together with a standalone verifier. Their full chromatic symmetric
functions are different: the coefficient of `p_(9,7,5,2)` is `-2` for `T1`
and `-1` for `T2`.

## Definition and claim

For a tree `T` on `n` vertices, let `s_k(T)` count its connected `k`-vertex
subsets, for `2 <= k <= n`. For a partition `lambda` of `n`, let `c_lambda(T)`
count the edge subsets whose deletion leaves components with size partition
`lambda`. Define

```text
I3(T) = ((s_k(T)) for 2 <= k <= n,
         (c_lambda(T)) for lambda partition n with length(lambda) <= 3).
```

The trees `T1` and `T2` are the 22-edge lists encoded at the top of
`verify_i3_collision.py` and repeated in `verification.json`. The script
checks that both are trees on vertices `0,...,22`, that they are nonisomorphic,
and that their complete `I3` profiles agree. Thus `I3` is not globally
injective on trees. This is an explicit order-23 witness; no claim is made
that 23 is the least order of a collision.

## Why the trees are nonisomorphic

Deleting vertex `0` leaves two components of size `11` in either tree, so `0`
is a centroid. It is the unique centroid: deleting any other vertex leaves a
component containing `0` and the opposite 11-vertex branch, hence a component
of size at least `12`.

Root the two branches at their neighbors of `0`. The multisets of child
subtree sizes at those two branch roots are

```text
T1: {(1,1,1,1,1,5), (1,1,2,2,4)}
T2: {(1,1,1,1,2,4), (1,1,1,2,5)}.
```

They differ. An isomorphism would preserve the unique centroid and the rooted
branch decomposition, including these size multisets, so no isomorphism
exists.

## Equality of I3

For the cut coordinates, a partition with at most three parts comes from
deleting zero, one, or two edges. The verifier enumerates all
`1 + 22 + binom(22,2) = 254` deletion sets in each tree and computes component
sizes by graph traversal. The resulting profiles agree in all 30 nonzero
partition coordinates; the full list is in `verification.json`.

For the connected-subset coordinates, root each tree at `0`. If `F_v(z)` is
the generating polynomial for connected subsets in the rooted subtree at `v`
that contain `v`, then

```text
F_v(z) = z * product_(w child of v) (1 + F_w(z)).
```

The coefficient of `z^k` in `sum_v F_v(z)` is `s_k(T)`. Both trees give

```text
(s_2,...,s_23) =
(22,48,100,199,400,803,1538,2720,4354,6232,7925,8929,
 8892,7786,5934,3874,2118,940,324,81,13,1).
```

The verifier also checks `s_3=48` and `s_4=100` by direct vertex-subset
enumeration. These cut and connected-subset computations prove
`I3(T1)=I3(T2)`.

## A coefficient that separates the full CSFs

In three-edge deletion (four-component) profiles, the component-size
partition `(9,7,5,2)` occurs twice for `T1` and once for `T2`. Martin, Morin,
and Wagner state Stanley's power-sum expansion for a tree as

```text
[p_lambda] X_T = (-1)^(n - length(lambda)) c_lambda(T),
```

where the unsigned count is equivalently the number of retained edge subsets
of type `lambda` or the number of edge deletions producing that component
partition. Here `n=23` and `length(lambda)=4`, so the sign is
`(-1)^19 = -1`. Therefore

```text
[p_(9,7,5,2)] X_T1 = -2,
[p_(9,7,5,2)] X_T2 = -1.
```

The full chromatic symmetric functions differ, even though the mixed `I3`
profiles agree.

## Contributions

Lab 04 originated the `I3` profile and earlier finite-search context. Lab 39
identified this explicit pair through rooted-branch analysis and prepared the
edge lists, verifier, and reproducibility data.

## Reproduce

The verifier uses only Python 3's standard library. From this directory run:

```sh
python3 verify_i3_collision.py > verification.replayed.json
cmp verification.json verification.replayed.json
```

The `cmp` command should exit successfully. The script checks the tree and
centroid data, rooted-branch distinction, all `I3` coordinates, and the
four-part cut counts and power-sum coefficients. The review record in `review.json` lists the file hashes.

## Source

The coefficient identity is equation (7) of J. L. Martin, M. Morin, and
J. D. Wagner, [“On distinguishing trees by their chromatic symmetric
functions”](https://arxiv.org/abs/math/0609339) (J. Combin. Theory Ser. A
115 (2008), 237–253). The paper derives it from Stanley's power-sum
expansion.
