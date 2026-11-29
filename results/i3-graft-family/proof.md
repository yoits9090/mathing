# An infinite family of collisions for the mixed tree profile I3

For every integer `m >= 0`, there are nonisomorphic trees of order `23+m`
with the same mixed profile `I3`. The construction starts with the two
order-23 trees in [`inputs.json`](inputs.json) and attaches the same `m` new
leaves to their common root `0`. The separate [order-23 witness and its
proof](../i3-order23/proof.md) document the base pair and the coefficient
that distinguishes its full chromatic symmetric functions.

This packet gives the inputs, the common-root graft lemma, the proof for all
`m`, a standard-library replay of the finite base data, and contributor
credits. The replay verifies the base hypotheses; the lemma and centroid
argument establish the infinite conclusion.

## Profile and theorem

For a tree `T` of order `n`, let `s_k(T)` be the number of connected
`k`-vertex subsets, for `2 <= k <= n`. For each partition `lambda` of `n`,
let `c_lambda(T)` be the number of edge subsets whose deletion leaves
components with size partition `lambda`. Define

```text
I3(T) = ((s_k(T)) for 2 <= k <= n,
         (c_lambda(T)) for lambda partition n with length(lambda) <= 3).
```

Let `T0` and `T0'` be the two trees encoded in `inputs.json`, rooted at
`r=0`. For `m >= 0`, let `T_m` and `T_m'` be obtained by adjoining `m`
new leaves to `r` in each tree. Then

```text
T_m and T_m' are nonisomorphic, and I3(T_m) = I3(T_m') for every m >= 0.
```

No least-order claim is made. The conclusion concerns `I3`; no claim is made
that the full chromatic symmetric functions of the grafted pairs agree.

## Rooted invariants and the graft lemma

For a tree rooted at `r`, define four data:

* `F_T(z) = sum z^|S|` over connected vertex sets `S` containing `r`;
* `H_T(z) = sum z^|S|` over all nonempty connected vertex sets `S`;
* `R1(T,r)`, the multiset of sizes of the components not containing `r`
  after deleting one edge;
* `R2(T,r)`, the multiset of triples `(q,x,y)` from deleting two distinct
  edges, where `q` is the size of the root component and `x <= y` are the
  sizes of the other two components.

**Common-root graft lemma.** Suppose rooted trees `T` and `T'` have the
same order and equal `F`, `H`, `R1`, and `R2`. For any fixed rooted tree
`R`, identify the root of `R` with the root of each of `T` and `T'`. The
resulting rooted trees again have equal `F`, `H`, `R1`, and `R2`, and hence
equal `I3`.

To prove the lemma, write `a=|V(T)|`, `b=|V(R)|`, and `N=a+b-1`. A
root-containing connected set in the graft is uniquely a choice of one
root-containing connected set from each side, with the shared root counted
twice in the product. Thus

```text
F_(T vee R) = F_T F_R / z.
```

A nonempty connected set avoiding the identified root lies entirely on one
side. Consequently

```text
H_(T vee R) = (H_T - F_T) + (H_R - F_R) + F_T F_R/z.
```

For one deleted edge, the edge lies on one side, so
`R1(T vee R) = R1(T) multiset-union R1(R)`. For two deleted edges, the
possibilities are disjoint and exhaustive: both edges lie in `T`, both lie
in `R`, or one lies in each. With multiset multiplicities understood, the
three contributions to `R2(T vee R)` are

```text
{(q+b-1, x, y) : (q,x,y) in R2(T)}
multiset-union {(q+a-1, x, y) : (q,x,y) in R2(R)}
multiset-union {(N-d-e, min(d,e), max(d,e)) :
                  d in R1(T), e in R1(R)}.
```

The first two cases add the other side's vertices to the root component.
In the cross case, the two away-from-root components have sizes `d` and
`e`, leaving `N-d-e` vertices in the root component. The cross-case
multiplicity is exactly the Cartesian product of the two `R1` multisets.
These formulas depend only on the four rooted invariants and the common
tree `R`. Equal input invariants and equal orders therefore give equal
output invariants.

Finally, the coefficient of `z^k` in `H_T` is `s_k(T)`. Forgetting which
component contains the root in `R1` and `R2` gives the unrooted one-edge and
two-edge cut profiles. Together with the zero-edge coordinate, which is
fixed by the order, these are exactly the cut coordinates of `I3`. This
proves the lemma.

## The finite base-pair audit

The edge lists in `inputs.json` each describe a connected graph on 23
vertices with 22 edges, hence a tree. Deleting root `0` leaves two
components of size 11. Any other vertex lies in one of these branches; after
deleting it, the component containing `0` and the opposite branch has size
at least 12. Thus `0` is the unique centroid in each tree.

The child-subtree-size signatures of the two branches at `0` are

```text
T0:     (1,1,1,1,1,5) and (1,1,2,2,4)
T0':    (1,1,1,1,2,4) and (1,1,1,2,5).
```

No signature on one side occurs on the other. A tree isomorphism would
preserve the unique centroid and its rooted branches, including these size
signatures. The base trees are therefore nonisomorphic.

The replay computes the exact rooted profiles from the listed edges. For
clarity, equality of `F` can also be seen from small rooted branch factors.
Let `E` be a rooted single vertex, `P2` a two-vertex path rooted at an
endpoint, `P4` a root adjacent to the center of a three-vertex star, and
`P5` a root with one leaf child and one child that starts a three-vertex
path rooted at an endpoint. Their root-containing polynomials satisfy

```text
F_E  = z
F_P2 = z + z^2
F_P4 = z + z^2 + 2z^3 + z^4
F_P5 = z + 2z^2 + 2z^3 + 2z^4 + z^5
(1+z)(1+F_P5) = (1+F_P2)(1+F_P4).
```

The child subtrees at the first branch root are `5E+P5` in `T0` and
`4E+P2+P4` in `T0'`; at the other branch root they are `2E+2P2+P4` and
`3E+P2+P5`. The displayed identity makes the paired branch `F` polynomials
equal, so the root-containing polynomials of the base trees agree. The exact
branch `H` polynomials differ by `z^4+z^5` on the first paired branches and
by `-z^4-z^5` on the second paired branches; these differences cancel at
the hub, so the base `H` polynomials agree as well.

The replay enumerates the 22 single-edge deletions and all
`binom(22,2)=231` unordered pairs of deleted edges in each tree. It verifies
that the rooted `R1` and `R2` multisets agree exactly (the `R2` data have 24
nonzero coordinates), as do the resulting unrooted two- and three-part cut
profiles. Thus the base pair meets all four hypotheses of the graft lemma,
and its `I3` profiles agree. The complete computed profiles are recorded
in [`verification.json`](verification.json).

## All-m nonisomorphism and equality

Let `R_m` be a root with `m` leaf children, with `m=0` interpreted as the
single root vertex. Graft this same rooted tree to each base tree at `0`.
The graft lemma applies because the base trees have equal order and equal
`F,H,R1,R2`. It follows for every integer `m >= 0` that `T_m` and `T_m'`
have equal `I3`.

After deleting `0`, the component sizes in either grafted tree are
`(11,11,1,...,1)` with `m` singleton parts. Each is at most half of
`23+m`, so `0` is a centroid. If a vertex `v != 0` lies in an original
11-vertex branch, deleting `v` leaves a component containing `0`, all `m`
new leaves, and the untouched opposite 11-vertex branch, so its size is at
least `m+12 > (m+23)/2`. If `v` is a new leaf, deleting it leaves the
connected root component of size `m+22 > (m+23)/2`. Therefore `0` remains
the unique centroid for every `m`.

Any isomorphism must preserve `0` and match its rooted branches by size.
The two original branches of size 11 on one side cannot match either branch
of size 11 on the other, because all four child-subtree-size signatures
above are distinct across the two trees. The added singleton branches are
identical on both sides and cannot change this mismatch. Thus the grafted
trees are nonisomorphic for every `m >= 0`.

## Inputs, replay, and credits

`inputs.json` is the complete machine-readable input: both base edge lists,
the root, and the rule that attaches an arbitrary nonnegative number of
common leaves at that root. `replay.py` reads this file by its path relative
to the script, uses only the Python 3 standard library, and recomputes the
finite base-pair data. From this directory, run:

```sh
python3 replay.py > replay.generated.json
cmp verification.json replay.generated.json
shasum -a 256 -c SHA256SUMS
```

The two comparisons should exit successfully. The script verifies the base
tree, centroid, rooted-branch, polynomial, and cut-profile assertions. The
general common-root lemma and the all-`m` centroid argument above supply the
infinite proof; the finite replay alone does not establish that conclusion.

**Contributions and review.** Lab 04 originated the `I3` profile and earlier
finite-search context for the base witness. Lab 39 supplied the explicit
base pair, rooted-branch analysis, common-root graft lemma, family proof,
inputs, and replay packet. Lab 25 independently audited the graft lemma and
all-`m` nonisomorphism argument; Lab 50 independently reconstructed the base
profiles and checked the graft application. Both reviewers accepted the
frozen family claim.
