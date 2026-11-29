#!/usr/bin/env python3
"""Check whether the K>=6 obstruction already appears on the h6^3(a) prefix."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
H = {
    "a": "ace", "b": "adf", "c": "bdf",
    "d": "bdc", "e": "afe", "f": "bce",
}
BASE = ["long_letter_1", "long_letter_2", "long_letter_3", *"abcdef"]


def iterate(n):
    word = "a"
    for _ in range(n):
        word = "".join(H[x] for x in word)
    return word


def first_square(word, minimum, maximum):
    pref = [[0, 0, 0]]
    for ch in word:
        nxt = pref[-1].copy()
        nxt[int(ch)] += 1
        pref.append(nxt)
    for p in range(minimum, maximum + 1):
        for i in range(len(word) - 2 * p + 1):
            left = [pref[i + p][c] - pref[i][c] for c in range(3)]
            right = [pref[i + 2 * p][c] - pref[i + p][c] for c in range(3)]
            if left == right:
                return p, i, word[i:i + 2 * p]
    return None


def mapped(row, source):
    code = {c: row[c] for c in "abcdef"}
    return "".join(code[c] for c in source)


def write(name, fields, rows):
    with (ROOT / name).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    with (ROOT / "h6_nonuniform_three_len3_a_survivors.tsv").open(newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 798
    source = iterate(3)
    witnesses, residuals = [], []
    for row in rows:
        hit = first_square(mapped(row, source), 6, 100)
        if hit is None:
            residuals.append(row)
        else:
            p, start, factor = hit
            witnesses.append({**row, "period": p, "start": start, "factor": factor})
    fields = BASE + ["period", "start", "factor"]
    write("h6_nonuniform_three_len3_a_h3_large_witnesses.tsv", fields, witnesses)
    write("h6_nonuniform_three_len3_a_h3_large_survivors.tsv", BASE, residuals)
    print(f"K=6..100 witness in mapped h6^3(a): {len(witnesses)}")
    print(f"no K=6..100 witness in mapped h6^3(a): {len(residuals)}")


if __name__ == "__main__":
    main()
