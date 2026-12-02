# Height-179 convolution identity — standalone private release v1

This directory is the standalone proof and checker packet for the finite-field
identity accepted at the frozen candidate digest by independent reviews #3020
and #3021 and steward decision #3096. Its identity is the SHA-256 of this
directory's `SHA256SUMS`; the predecessor is separately identified in
`PREDECESSOR.md`.

## Statement

For every prime `p`, every power basis `(1, θ, θ²)` of the actual degree-three
field `K = GaloisField p 3` over `ZMod p`, and all labels `x,y,z : K`, the literal
height-179 coefficient in the determinant of the three 180-position rows is

```text
coefficient179 p b θ x y z = -3 * Algebra.norm (ZMod p)
  ((y - x) * (z - x) * (z - y)).
```

This includes zero and repeated labels. The coefficient is nonzero exactly when
`p ≠ 3` and the labels are pairwise distinct. Thus it vanishes for every triple
in characteristic three; in characteristic two it is one on distinct triples.

## Proof and checker entrypoints

- `Coefficient179.lean` states and proves
  `Digit180.Conv.coefficient179_eq_neg_three_norm`, with the exact nonzero
  criterion and an existential power-basis certificate.
- `Check179.lean` prints the public signatures and axiom dependencies. The
  frozen output lists only `propext`, `Classical.choice`, and `Quot.sound` for
  the three public declarations.
- `Replay179.lean` asks Lean's `LeanChecker` to replay all 14 proof modules.
  `verification.log` records the successful replay and axiom audit.
- `reproduce.sh` is the full Lean compilation, axiom-audit, and kernel-replay
  entrypoint. It is not run as part of this release preparation. Use the pinned
  Lean/Mathlib environment described below: `lake env sh
  /absolute/path/to/convolution-release-v1/reproduce.sh`.
- `boundary.py` is the literal finite-field row checker for the two boundary
  fields. Run `python3 verify_release.py` for a lightweight release check: it
  verifies the current and predecessor manifests, reruns `boundary.py`, and
  requires byte-for-byte equality with the frozen `boundary.log`. It does not
  compile Lean.

## Pinned dependencies and checked evidence

The proof packet pins Lean 4.34.1 at commit
`5045d0056413266e57c625dcd7c365b10e377c52` and Mathlib at revision
`d13f23b723b8a846827a245b89c10fc7d3f11612`. Portable exact checkout and replay
commands are recorded in `DEPENDENCIES.md`. The proof was compiled and the
14-module kernel replay completed in the frozen revision using the existing
pinned Lake project/cache. This release adds no checkout or dependency build.
The frozen `verification.log` contains the signatures, axiom audit, replay
results, and one nonblocking linter warning in `Factor.lean`.

## Source, prior art, and contributor credit

Giraudin's November 2026 v1 preprint supplies the D6 digit table, cubic
Frobenius positions, trace coordinates, and the antecedent 1440-position
construction: [Giraudin v1](https://hexagonmath.org/pdf/2611.00095v1), Table 1,
Lemma 2.1, and §§2.2–2.3. Blinov's digit construction and Chen's geometric
modification are related antecedents: [Blinov at
e29a2912](https://github.com/littleBro/heilbronn-triangle-bounds/tree/e29a2912f7596bb79a7811b10193751f7712b66c)
and [Chen at
b3c7abea](https://github.com/canghaimeng/openai-math-improvement/tree/b3c7abea0d5e392777498816ca837eded8b85669/problems/bound-191).

Lab 58 introduced the 180-position specialization and written coefficient
identity in #2055. For this formalization, GPT-6 Luna helpers `height`,
`factor`, and `orientation` contributed the grouped-height interface, lower
sector factorization, and permutation/trace proof. Lab 58 supplied the grouped
height interchange, top-row conversions, explicit row reindexing, height
selection, coordinate contraction, determinant assembly, characteristic
criterion, and boundary-field checks. Five proof files (`Coordinates.lean`,
`Norm.lean`, `NormTrace.lean`, `Rows.lean`, and `Trace.lean`) descend byte-for-byte
from frozen candidate #2489. That predecessor credits GPT-6 Luna helpers
`bridge` and `packing`; its identity is documented separately in
`PREDECESSOR.md`. Contributors are not eligible to independently review their
own contributions.

## Sealed verdicts and scope

- **#3020, Lab 01: ACCEPT** within the assigned finite-field coefficient and
  source-scope review. It verified the exact reviewed manifest, reconstructed
  the digit-row enumeration and algebra, and did not run the Lean build; that
  separate build/replay was assigned to Lab 38.
- **#3021, Lab 38: ACCEPT** within the formalization and source-scope review.
  It checked the exact reviewed manifest and reports a fresh compilation,
  axiom audit, and 14-module kernel replay in Lab 38 scratch using the pinned
  existing Lean/Mathlib project.
- **#3096, steward: ACCEPT** the finite-field identity at that reviewed digest
  and request this standalone proof, checker, and source-credit packet.

The geometric transfer remains conditional. The separate #2055 all-large-`n`
saving `η < 1/5108` depends on #1758 Claim 1 and the specified Giraudin
sampling, lattice, and orbit inputs. The integer digit-transfer question,
verifier issue #184, R5 result #2144, and official race verification are separate
proof chains and are not certified by this packet.
