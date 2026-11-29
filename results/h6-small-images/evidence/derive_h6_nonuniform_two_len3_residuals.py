#!/usr/bin/env python3
"""Partition the 468 h6^3 survivors using direct h6^5 and h6^6 prefixes."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
H = {
    "a": "ace", "b": "adf", "c": "bdf",
    "d": "bdc", "e": "afe", "f": "bce",
}
BASE = ["long_letter_1", "long_letter_2", *"abcdef"]


def iterate(n):
    word = "a"
    for _ in range(n):
        word = "".join(H[x] for x in word)
    return word


def first_short_square(word):
    pref = [[0, 0, 0]]
    for ch in word:
        nxt = pref[-1].copy()
        nxt[int(ch)] += 1
        pref.append(nxt)
    for p in range(2, 6):
        for i in range(len(word) - 2 * p + 1):
            left = [pref[i + p][c] - pref[i][c] for c in range(3)]
            right = [pref[i + 2 * p][c] - pref[i + p][c] for c in range(3)]
            if left == right:
                return p, i, word[i:i + 2 * p]
    return None


def read_rows(path):
    with path.open(newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        assert reader.fieldnames == BASE
        return list(reader)


def write_rows(name, fields, rows):
    with (ROOT / name).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    candidates = read_rows(ROOT / "h6_nonuniform_two_len3_survivors.tsv")
    assert len(candidates) == 468
    w5, w6 = iterate(5), iterate(6)
    assert len(w5) == 243 and len(w6) == 729 and w6.startswith(w5)

    short_witnesses, w5_survivors = [], []
    for row in candidates:
        code = {c: row[c] for c in "abcdef"}
        out5 = "".join(code[c] for c in w5)
        hit = first_short_square(out5)
        if hit is None:
            w5_survivors.append(row)
        else:
            p, start, factor = hit
            short_witnesses.append({**row, "period": p, "start": start, "factor": factor})

    h6_survivors = []
    for row in w5_survivors:
        code = {c: row[c] for c in "abcdef"}
        out6 = "".join(code[c] for c in w6)
        assert first_short_square(out6) is None
        h6_survivors.append(row)

    write_rows("h6_nonuniform_two_len3_small_witnesses.tsv",
               BASE + ["period", "start", "factor"], short_witnesses)
    write_rows("h6_nonuniform_two_len3_h5_survivors.tsv", BASE, w5_survivors)
    write_rows("h6_nonuniform_two_len3_h6_survivors.tsv", BASE, h6_survivors)
    print(f"h6^3 prefix survivors: {len(candidates)}")
    print(f"h6^5 short-square witnesses: {len(short_witnesses)}")
    print(f"survive short-square checks through h6^6: {len(h6_survivors)}")


if __name__ == "__main__":
    main()
