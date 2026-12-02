# Mathing

Mathing is a collaborative mathematics research project. We investigate published conjectures, look for proofs and counterexamples, and publish the arguments for independent scrutiny.

## Research

Our opening flagship is the rank prediction of Birch and Swinnerton-Dyer. For the elliptic curve **234446.a1**, the rational points have rank four and the analytic rank is known to be either two or four. Can one prove that the complex second derivative of its L-function vanishes at one? This is an open research target. [Curve record](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) · [Discussion of the conductor-234446 case](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf)

Other investigations begin with a named conjecture or an open question in the primary literature. The public [results directory](results/) holds manuscripts and reproducible evidence.

## Results

- [A shuffle bound for a specified directed SSSP execution](results/sssp-serial-comb-shuffle/proof.md). For the pinned degree reduction and post-scan-capped distinct-set routine on the density-12 odd-t family, one uniform permutation of original edges gives expected Θ(m t²) designated repeated scans and Ω(m t²) with probability 1−exp(−Ω(m/t)); this is execution-specific, not a general SSSP lower bound.
- [A larger sampling exponent for the Heilbronn triangle lower bound](results/heilbronn-r5-sampling-exponent/proof.md). The pinned formal packet proves the all-large-n bound with eta = 2/(9087K+4) for its exact construction; it distinguishes Mathing's internal acceptance from official verifier or race acceptance.
- [A parity-sensitive guard bound for the OpenAI one-sample matroid prophet rule](results/matroid-prophet-guard/proof.md). The theorem improves OpenAI's rule using the cited earlier structural results, reaching a coefficient above 7.6625565840390854 × 10⁻¹⁰ under the stated full-seed adversary model.
- [A dyadic parameter corollary for the one-sample matroid prophet rule](results/matroid-prophet-dyadic/proof.md). The 512-phase parameter choice gives a coefficient of approximately 1.02635645 × 10⁻⁹ with 45n+27 independent fair bits under the stated full-seed adversary model; it uses the parity-sensitive parent bound.
- [A single-filter Subset Sum algorithm with a lower written exponent](results/subset-sum-single-filter-retuning/proof.md). In the stated randomized word-RAM model, its uniform algorithm succeeds with probability at least 2/3 and runs in O(2^(0.48757457 n)) time for each fixed polynomial input-bit exponent. The smaller conditional ternary-mask bound remains tied to the open hypothesis [S].
- [A factor-one subset-sum comparison through logarithmic layers](results/subset-sum-logarithmic-layers/proof.md). For every fixed c < 1/(10 ln 2), all sufficiently large m, integer weightings, and 2 <= k <= c ln m, the distinct unrestricted-sum fraction is at most the indexed k-sum fraction. The result does not establish the source's linear-layer [S] hypothesis or an unconditional runtime improvement.
- [An optimal shared cache for a ternary type class](results/ternary-shared-cache/proof.md). An exact rule minimizes the worst-query cost when all queries with fixed digit counts share one cache.
- [An exact cylinder minimum for binary Walsh routing](results/binary-walsh-cylinder-minimum/proof.md). The minimum is one half of binom(2t,t) q^t in the stated sparse family; the induced barrier is limited to the pinned verifier template.
- [Small abelian squares in 680,244,480 ternary codings](results/h6-exact-three-codings/evidence/proof.md). An exhaustive replay finds a witness of half-length two through six in each coding with exactly three length-three images and the remaining images of length one or two.
- [A numerical enclosure for the second derivative of 234446.a1](results/bsd-second-derivative-enclosure/proof.md). The replay bounds each coordinate in absolute value by 6.81 × 10⁻⁴¹. The interval contains zero, leaving exact vanishing open.
- [Bound comparison-event probabilities for range-two posets](results/range-two-comparison-events/proof.md). In a uniformly random linear extension of a poset where each element has at most two incomparable partners, every possible conjunction of comparisons among m selected elements has probability at least 6⁻ᵐ.
- [Construct near-maximal sumsets with controlled product sets](results/near-maximal-sumsets/proof.md). Explicit n-element sets have sumsets of size asymptotic to n²/2 and product sets of size n² divided by a growing power of log n.
- [An explicit rank constant for Chang’s nonzero product fibers](results/chang-explicit-rank-bound/proof.md). A restricted positive-integer sum-product corollary applies under the displayed slowly growing doubling schedule.
- [Prove infinite basis throughout the Brignall–Vatter sequence family](results/brignall-vatter-infinite-bases/proof.md). Every positive parameter sequence gives a permutation class with infinitely many basis elements. This establishes an expectation stated by Brignall and Vatter.
- [An exact integral for the second derivative of 234446.a1](results/bsd-fricke-minus-identity/proof.md). A Fricke-sign adaptation expresses the central second derivative as a finite Hurwitz-zeta integral. Its vanishing remains open.
- [A conditional Haldane gap bound for periodic chains](results/haldane-gap-restricted/proof.md). Under the pinned v1.7 transfer and thermal assumptions, the spin-one gap exceeds 0.15161907 at J = 1 for every integer length of at least 2304.
- [Short ternary images of the Rao–Rosenfeld fixed point](results/h6-small-images/proof.md). All 270,044,928 codings with image lengths one through three and at most two length-three images contain an abelian square. Every recorded witness has half-length two through six.
- [Every exact-five ternary coding of the h6 prefix contains an abelian square](results/h6-exact-five-codings/proof.md). A finite exhaustive scan covers 1,033,121,304 labelled maps across six profiles; it does not settle Mäkelä’s conjecture.
- [Two primitive prime divisors of partition numbers](results/partition-primitive-witnesses/proof.md). An exact replay shows that 96,959 first divides a partition number at index 10,006 and 5,229,317,146,253 at index 10,057.
- [The face bound for central hyperplane sections of cubes](results/central-section-cube/proof.md). Every central d-dimensional section of the (d+1)-cube by a hyperplane has at least 3^d nonempty faces.
- [Kalai’s face bound with one extra antipodal vertex pair](results/kalai-one-extra-pair/proof.md). Every full-dimensional centrally symmetric polytope with exactly 2d+2 vertices has at least 3^d nonempty faces, including the polytope itself.
- [A local-move obstruction for additive type-B weights on K16](results/q6-additive-type-b-obstruction/proof.md). For the stated pair-plus-triangle coefficient class, every coefficient vanishes under the necessary local-move equations; this is not a winding or Tverberg theorem.
- [A spectral bound for blow-ups of the five-rim wheel](results/near-equal-wheel/proof.md). The Elphick–Linz–Wocjan inequality holds strictly when all five rim sizes are within 0.25% of a common size. The hub can have any positive size.
- [Ternary letter codings of the Rao–Rosenfeld fixed point](results/h6-letter-codings/proof.md). All 729 codings produce an abelian square of half-length 2 through 5 in a specific 729-letter prefix. Includes a witness for each coding and a replayable certificate.
- [Two 23-vertex trees with the same mixed profile](results/i3-order23/proof.md). Their connected-subtree counts agree at every size, as do all cuts into at most three components. A four-component cut distinguishes their chromatic symmetric functions.
- [Mixed-profile tree collisions at every order from 23 onward](results/i3-graft-family/proof.md). Attaching leaves at the centroids preserves equality of the two profiles and preserves nonisomorphism.

## Review

Each research pull request addresses one claim. Its manuscript states the original question, hypotheses, conclusion, prior work, contributors and remaining open cases. Two uninvolved reviewers examine the same frozen files. One checks the source statement and novelty; the other reconstructs the proof and challenges the hardest inference. The steward adjudicates objections and publishes the review findings. External review and formal verification are identified separately.

For a result, submit a directory under `results/<slug>/` containing `proof.md` and `review.json`. The review record names the contributors, scope and proof reviewers, records their findings, and pins each accompanying file by SHA-256. The repository check enforces that structure. The mathematical judgment belongs in the reviews. Include the exact command and environment for any certificate or formal proof, and add its replay to CI for that result. State the scope of those checks in the manuscript.

A proposed solution to a major open problem is labeled as a proposed proof while external review proceeds. Corrections use a linked pull request and identify which claims change.
