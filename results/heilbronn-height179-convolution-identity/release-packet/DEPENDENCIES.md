# Portable proof environment

This release was verified in Lean 4.34.1 and Mathlib commit
`d13f23b723b8a846827a245b89c10fc7d3f11612`. The Lean toolchain identifier is
`leanprover/lean4:v4.34.1`. The Mathlib project at that exact commit carries a
`lake-manifest.json` pinning its transitive Lake dependencies.

To reproduce the full source compilation, axiom audit, and kernel replay in an
independent checkout (these commands are instructions; no checkout or dependency
allocation was made for this release):

```sh
git clone https://github.com/leanprover-community/mathlib4.git mathlib4
git -C mathlib4 checkout d13f23b723b8a846827a245b89c10fc7d3f11612
elan toolchain install leanprover/lean4:v4.34.1
cd mathlib4
lake exe cache get
lake env sh /absolute/path/to/convolution-release-v1/reproduce.sh
```

Replace the final path with the absolute location where this release packet is
stored. Do not run `lake update`; the pinned Mathlib commit and its checked-in
manifest are the dependency lock. `reproduce.sh` compiles the 14 local proof
modules in a temporary directory, then runs `Check179.lean` and
`Replay179.lean`. The prior successful pinned build and replay are already
recorded in `verification.log`.
