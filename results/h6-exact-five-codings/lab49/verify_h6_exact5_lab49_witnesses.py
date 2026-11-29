#!/usr/bin/env python3
"""Verify exact-five K>5 witnesses and any residuals from Lab 49's h6^3 scan."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
H = {"a": "ace", "b": "adf", "c": "bdf", "d": "bdc", "e": "afe", "f": "bce"}
PROFILES = {"abcef": "d", "abcdf": "e", "abcde": "f"}
LARGE = ROOT / "h6_exact5_lab49_h6_3_large_witnesses.tsv"
RESIDUAL = ROOT / "h6_exact5_lab49_h6_3_residuals.tsv"
SUMMARY = ROOT / "h6_exact5_lab49_search_summary.txt"
HEADER = ["long_profile", "short_position", *[f"g_{c}" for c in "abcdef"],
          "period", "start0", "factor", "count0", "count1", "count2"]
RESIDUAL_HEADER = ["long_profile", "short_position", *[f"g_{c}" for c in "abcdef"]]

def iterate(depth):
    word = "a"
    for _ in range(depth):
        word = "".join(H[c] for c in word)
    return word

def parikh(word):
    return tuple(word.count(c) for c in "012")

def read_tsv(path):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        return reader.fieldnames, list(reader)

def map_key(row):
    return (row["long_profile"], row["short_position"], *(row[f"g_{c}"] for c in "abcdef"))

def mapped(source, row):
    return "".join(row[f"g_{c}"] for c in source)

def first_witness(word):
    for p in range(2, min(100, len(word) // 2) + 1):
        for start in range(len(word) - 2 * p + 1):
            first, second = word[start:start + p], word[start + p:start + 2 * p]
            if parikh(first) == parikh(second):
                return p, start, word[start:start + 2 * p], parikh(first)
    return None

source = iterate(3)
assert source == "acebdfafeadfbdcbceacebceafe"
large_header, large_rows = read_tsv(LARGE)
residual_header, residual_rows = read_tsv(RESIDUAL)
assert large_header == HEADER, large_header
assert residual_header == RESIDUAL_HEADER, residual_header
large_keys = [map_key(r) for r in large_rows]
residual_keys = [map_key(r) for r in residual_rows]
assert len(large_keys) == len(set(large_keys))
assert len(residual_keys) == len(set(residual_keys))
assert not (set(large_keys) & set(residual_keys))

periods = Counter()
profile_counts = Counter()
for row in large_rows:
    profile, short = row["long_profile"], row["short_position"]
    assert profile in PROFILES and PROFILES[profile] == short
    images = {c: row[f"g_{c}"] for c in "abcdef"}
    assert all(images[c] and set(images[c]) <= set("012") for c in "abcdef")
    assert all(len(images[c]) == 3 for c in profile)
    assert 1 <= len(images[short]) <= 2

    # Recheck the adjacent-long K=3 filter that precedes the broad scan.
    for x, y in zip(source, source[1:]):
        if x in profile and y in profile:
            assert parikh(images[x]) != parikh(images[y]), (profile, images)

    word = "".join(images[c] for c in source)
    p, start = int(row["period"]), int(row["start0"])
    factor = row["factor"]
    counts = tuple(int(row[f"count{i}"]) for i in range(3))
    assert p > 5 and start >= 0 and start + 2 * p <= len(word)
    assert factor == word[start:start + 2 * p]
    assert parikh(factor[:p]) == parikh(factor[p:]) == counts
    assert first_witness(word) == (p, start, factor, counts)
    periods[p] += 1
    profile_counts[profile] += 1

for row in residual_rows:
    profile, short = row["long_profile"], row["short_position"]
    assert profile in PROFILES and PROFILES[profile] == short
    images = {c: row[f"g_{c}"] for c in "abcdef"}
    assert all(len(images[c]) == 3 for c in profile)
    assert 1 <= len(images[short]) <= 2
    word = "".join(images[c] for c in source)
    assert first_witness(word) is None, (profile, images)

summary = SUMMARY.read_text()
for token in (
    "maps=516560652", "local_K3=346752684", "scanned_after_local=169807968",
    f"prefix_K6_to100={len(large_rows)}", f"residual={len(residual_rows)}",
):
    assert token in summary, token

print(f"PASS: {len(large_rows)} explicit first witnesses with K>5 verify on g(h6^3(a)).")
print(f"PASS: {len(residual_rows)} maps remain without a square at any feasible half-length.")
print("large-witness half-lengths:", dict(sorted(periods.items())))
print("large-witness profiles:", dict(sorted(profile_counts.items())))
