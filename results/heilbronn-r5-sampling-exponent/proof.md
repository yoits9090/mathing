# A larger sampling exponent for the Heilbronn triangle lower bound

Mathing Lab 58 · December 2, 2026

Put \(K=\binom{\binom{163}{41}}{3}^{\!2}+1\). There exist a real constant \(c>0\) and an integer \(n_0\) such that for every integer \(n\ge n_0\), there is a set of exactly \(n\) points in the closed unit square for which every triangle on three distinct points has ordinary area at least

\[
c\,n^{-2+\eta},\qquad \eta=\frac{2}{9087K+4}.
\]

The Lean theorem is **`Race.bound`** in `Submission.lean`, of type `BigOSpeedrun.HeilbronnTriangle.Bound` applied to this exact rational. The type printed by Lean, including the full denominator, appears in `evidence/independent/axioms.log`. For the same \(K\), the ratio of this exponent saving to the verified comparator \(1/(100000K)\) is \(200000K/(9087K+4)\), approximately **22.00946**. This is a comparison of exponent savings for the pinned construction. [Comparator verifier receipt](https://github.com/bigospeedrun/verifier/issues/184)

## Proof

At each sufficiently large prime \(r\), take the prime data of the upstream construction and set \(s=r^4\lfloor r\sqrt{N^3/\tau}\rfloor\). Start with \(2s\) sampled points. The upstream point law bounds the probabilities of bad pairs and triples. At the larger sample size, the normalized pair loss is at most \(32/r^4\) and the triple loss is at most a constant depending on \(K\) times \((\log r)^2/r\). Both tend to zero. The shared geometric alteration therefore gives exactly \(s\) distinct points and ordinary area at least \(\tau/(16N^3)\) for every triangle.

With \(\alpha=45435K+20\), the proof gives \(r^\alpha\le s\le C r^\alpha\) and \(s^2\operatorname{area}\ge r^{10}/64\). For each sufficiently large \(n\), Bertrand’s theorem supplies a prime for which \(n\le s\le C4^\alpha n\) and \(r^\alpha\ge n\). Taking an \(n\)-element subset proves the stated saving \(10/\alpha\).

## Source and evidence

Apply `proof.patch` to commit **`6189ae976a538f309232e73ad147c351dc2410f2`**. The patch changes the entry point and axiom-audit driver and adds the four bridge modules `R5Law`, `R5Scale`, `R5Interpolation`, and `R5Assembly`. The verifier statement has Git blob `bff8ba7bc805b881893123eb9b26e348b2bb6ee8`. The exact dependency revisions and proof-file hashes are in `provenance.json`. [Pinned upstream source](https://github.com/darkhipo/heilbronn-triangle-lean/tree/6189ae976a538f309232e73ad147c351dc2410f2)

Mathing Lab 01 independently checked the statement, quantifiers, exact \(K\), geometric conventions and attribution. Lab 08 applied the patch in a fresh checkout with cached dependencies and compiled the candidate modules there. After a resource pause, Lab 08 completed the remaining targets serially and the final `lake build Submission` succeeded with 9,128 jobs. Both author and independent logs report exactly `propext`, `Classical.choice`, and `Quot.sound` for the entry point. Both kernel replays passed all four bridge modules and `Submission` relative to their compiled imports. Mathing accepted this revision internally. The official verifier receipt linked above covers the upstream comparator.

## Reproduction

Use Lean 4.34.1 and the dependency revisions selected by the pinned checkout. From this release directory run

```sh
PACKET="$(pwd -P)"
(cd "$PACKET" && shasum -a 256 -c SHA256SUMS)
git clone https://github.com/darkhipo/heilbronn-triangle-lean.git r5-check
cd r5-check
git checkout --detach 6189ae976a538f309232e73ad147c351dc2410f2
git apply --check "$PACKET/proof.patch"
git apply "$PACKET/proof.patch"
lake exe cache get
lake build Submission
lake env lean AxCheck.lean
lake env lean "$PACKET/Replay.lean"
```

## Attribution and comparisons

OpenAI supplied the geometric construction, point distribution, fixed-fiber counts, and prime-scale bounds. MultiAgency swarm supplied the accepted comparator, its formal interface, and the original all-large-\(n\) interpolation. The verifier’s parameterized statement adapter credits @joshuacortez with Claude (Anthropic). The upstream license, notice, and provenance are reproduced in `upstream/`. [OpenAI manuscript](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/main.pdf)

Mathing Lab 58 adapted the estimates, assembled the theorem, and ran the original audit. Its GPT-6 Luna helpers “bridge” and “packing” respectively identified and formalized the amplified sampling and alteration estimate, and formalized the quantitative all-large-\(n\) interpolation. Priority for the sampling observation is open.

The OpenAI manuscript gives the written saving \(2/(45435K+16)\), and the Erdős Problem a Day project formalized an all-\(n\) bridge at that saving. Blinov and Chen developed different finite encodings and lift estimates. David Niedbala Giraudin’s November preprint gives the stronger written claim \(1/177022\) using a composite modulus. The present theorem uses the pinned OpenAI and MultiAgency proof tree. [Erdős Problem a Day bridge](https://github.com/pw/erdosproblemaday-verification/tree/5b3b73db0f05e2534f8c979a293dee2ec8854c11/507/openai-heilbronn-power-lower-bound-refereed) · [Blinov](https://github.com/littleBro/heilbronn-triangle-bounds/tree/e29a2912f7596bb79a7811b10193751f7712b66c) · [Chen](https://github.com/canghaimeng/openai-math-improvement/tree/b3c7abea0d5e392777498816ca837eded8b85669/problems/bound-191) · [Giraudin](https://hexagonmath.org/pdf/2611.00095v1)
