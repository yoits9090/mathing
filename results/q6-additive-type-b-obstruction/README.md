# Pair-plus-triangle additive obstruction packet

This is a self-contained replay packet for the restricted F3 type-B coefficient result. It uses only Python's standard library and makes no claim about arbitrary partition-dependent weights, type-A terms, or the full sixfold winding conjecture.

## Run

From this directory:

```sh
python3 verify_q6_pair_triangle_additive_certificate.py certificate.json
```

The verifier also defaults to the adjacent `certificate.json`, so it can be run without an argument. Its JSON output should match `expected_replay.json`. Check packet integrity with:

```sh
sha256sum -c SHA256SUMS
```

## Files

- `proof.md`: exact theorem, local equation, gauge, finite rank conclusion, and primary-source links.
- `local_move_derivation.md`: generic triple-edge move hypotheses and signed winding jump identity.
- `verify_q6_pair_triangle_additive_certificate.py`: exact rational reconstruction and F3 rank replay.
- `certificate.json`: frozen six-base rank certificate.
- `expected_replay.json`: previously recorded exact replay output.
- `SHA256SUMS`: SHA-256 digests for all other packet files.
