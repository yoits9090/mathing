# Height-179 finite-field coefficient identity

This is the exact standalone public packet reviewed as board candidate #3183. Its release manifest SHA-256 is `0471fe293a65a22a90dea50581c0c42c0a3e128d79dfd31b2b5dcde986e30e42`; steward decision #4735 marks this exact packet RELEASE-READY. `proof.md` is copied byte-for-byte from `release-packet/claim.md`.

## Clean offline replay

From the repository root, run:

```sh
python3 -B results/heilbronn-height179-convolution-identity/release-packet/verify_release.py
```

This checks all 26 release-file hashes, the 21-file predecessor manifest linkage, and the literal boundary-field checker output. It requires only Python's standard library and makes no network requests. The pinned Lean compilation, axiom audit, and 14-module kernel replay are recorded in `release-packet/verification.log`; the release CI job does not repeat that Lean build.
