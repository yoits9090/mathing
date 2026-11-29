#!/usr/bin/env python3
"""Aggregate Brandenburg--Meroni's bundled central C6 section f-vectors."""

from collections import Counter
from hashlib import sha256
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "c6-central-fvectors.txt"
EXPECTED_SHA256 = "dd6b4d48cae8127a9a9a5ced6a83a7d351e443d84403cda336bb48bcd7030708"

raw = DATA.read_bytes()
actual_sha256 = sha256(raw).hexdigest()
if actual_sha256 != EXPECTED_SHA256:
    raise SystemExit(f"input SHA-256 mismatch: {actual_sha256}")

rows = [
    tuple(map(int, line.split(",")))
    for line in raw.decode("ascii").splitlines()
    if line
]
if len(rows) != 133 or any(len(row) != 5 for row in rows):
    raise SystemExit(f"expected 133 five-entry f-vectors; got {len(rows)}")

target_rows = [row for row in rows if row[4] == 12]
totals = Counter(sum(row) + 1 for row in target_rows)
if not totals:
    raise SystemExit("no 12-facet central sections found")
minimum = min(totals)
minimizing_rows = [row for row in target_rows if sum(row) + 1 == minimum]
minimizing_vectors = sorted(set(minimizing_rows))
if len(target_rows) != 132 or minimum != 243 or len(minimizing_rows) != 1:
    raise SystemExit(
        f"unexpected aggregation: {len(target_rows)} target rows, minimum {minimum}, "
        f"minimizing types {len(minimizing_rows)}"
    )

print(f"input SHA-256: {actual_sha256}")
print(f"central C6 section types: {len(rows)}")
print(f"types with 12 facets: {len(target_rows)}")
print(f"minimum nonempty faces, including the whole section: {minimum}")
print(f"types attaining the minimum: {len(minimizing_rows)}")
print(f"minimizing proper-face f-vector(s): {minimizing_vectors}")
