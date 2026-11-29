#!/usr/bin/env python3
"""Reconstruct K=6 witnesses for the 282 h6^3 residual maps, independently of Lab 46."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
H = {"a": "ace", "b": "adf", "c": "bdf", "d": "bdc", "e": "afe", "f": "bce"}
SURVIVORS = ROOT / "h6_exact3_no_a_h6_3_survivors.tsv"
OUTPUT = ROOT / "h6_exact3_no_a_h6_3_k6_witnesses.tsv"
HEADER = ["long_1", "long_2", "long_3", *list("abcdef"),
          "period", "start", "factor", "first_half", "second_half", "P0", "P1", "P2"]

def iterate(depth):
    word = "a"
    for _ in range(depth):
        word = "".join(H[c] for c in word)
    return word

def parikh(word):
    return tuple(word.count(c) for c in "012")

def read_rows(path):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        return list(reader)

source3 = iterate(3)
source4 = iterate(4)
assert source3 == "acebdfafeadfbdcbceacebceafe"
assert source4.startswith(source3)
rows = read_rows(SURVIVORS)
assert len(rows) == 282
keys = [
    (tuple(int(row[f"long_{i}"]) for i in (1, 2, 3)), tuple(row[c] for c in "abcdef"))
    for row in rows
]
assert len(set(keys)) == 282

output_rows = []
for row in rows:
    mapped3 = "".join(row[c] for c in source3)
    for p in range(2, 6):
        assert not any(
            parikh(mapped3[i:i + p]) == parikh(mapped3[i + p:i + 2 * p])
            for i in range(len(mapped3) - 2 * p + 1)
        ), keys[len(output_rows)]

    witness = None
    for start in range(len(mapped3) - 12 + 1):
        factor = mapped3[start:start + 12]
        first, second = factor[:6], factor[6:]
        if parikh(first) == parikh(second):
            witness = (start, factor, first, second, parikh(first))
            break
    assert witness is not None, keys[len(output_rows)]
    start, factor, first, second, counts = witness
    out = {k: row[k] for k in ("long_1", "long_2", "long_3", *list("abcdef"))}
    out.update({
        "period": "6", "start": str(start), "factor": factor,
        "first_half": first, "second_half": second,
        "P0": str(counts[0]), "P1": str(counts[1]), "P2": str(counts[2]),
    })
    output_rows.append(out)

with OUTPUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=HEADER, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(output_rows)

starts = Counter(int(row["start"]) for row in output_rows)
print(f"input residual maps: {len(rows)}")
print(f"reconstructed mapped h6^3(a) K=6 witnesses: {len(output_rows)}")
print(f"unique source maps: {len(set(keys))}")
print(f"start-offset range (zero-based in mapped prefix): {min(starts)}..{max(starts)}")
print(f"period distribution: {{6: {len(output_rows)}}}")
print(f"first K=6 start-offset distribution: {dict(sorted(starts.items()))}")
