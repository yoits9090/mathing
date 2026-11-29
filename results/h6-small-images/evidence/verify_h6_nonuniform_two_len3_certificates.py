#!/usr/bin/env python3
"""Replay the residual stages for the exactly-two-length-3 coding sweep."""
import csv
from collections import Counter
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


def read_rows(name, fields):
    with (ROOT / name).open(newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        assert reader.fieldnames == fields, (name, reader.fieldnames)
        return list(reader)


def key(row):
    return (row["long_letter_1"], row["long_letter_2"], *(row[c] for c in "abcdef"))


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


def main():
    h3_rows = read_rows("h6_nonuniform_two_len3_survivors.tsv", BASE)
    h5_witnesses = read_rows(
        "h6_nonuniform_two_len3_small_witnesses.tsv",
        BASE + ["period", "start", "factor"],
    )
    h5_rows = read_rows("h6_nonuniform_two_len3_h5_survivors.tsv", BASE)
    h6_rows = read_rows("h6_nonuniform_two_len3_h6_survivors.tsv", BASE)
    large_witnesses = read_rows(
        "h6_nonuniform_two_len3_large_witnesses.tsv",
        BASE + ["period", "start", "factor"],
    )

    assert len(h3_rows) == 468
    assert len(h5_witnesses) == 114 and len(h5_rows) == 354
    assert len(h6_rows) == len(large_witnesses) == 354
    assert {key(r) for r in h3_rows} == {key(r) for r in h5_witnesses} | {key(r) for r in h5_rows}
    assert {key(r) for r in h5_rows} == {key(r) for r in h6_rows}
    assert len({key(r) for r in h3_rows}) == len(h3_rows)

    w3, w5, w6 = iterate(3), iterate(5), iterate(6)
    assert len(w3) == 27 and len(w5) == 243 and len(w6) == 729
    assert w5.startswith(w3) and w6.startswith(w5)

    h5_witness_map = {key(r): r for r in h5_witnesses}
    for row in h3_rows:
        g = {c: row[c] for c in "abcdef"}
        long_letters = [i for i, c in enumerate("abcdef") if len(g[c]) == 3]
        declared = [int(row["long_letter_1"]), int(row["long_letter_2"])]
        assert len(long_letters) == 2 and long_letters == declared
        assert 0 <= declared[0] < declared[1] < 6
        long_set = {"abcdef"[declared[0]], "abcdef"[declared[1]]}
        assert all(1 <= len(g[c]) <= 2 for c in "abcdef" if c not in long_set)
        assert first_short_square("".join(g[c] for c in w3)) is None
        out5 = "".join(g[c] for c in w5)
        hit = first_short_square(out5)
        if hit is None:
            assert key(row) in {key(r) for r in h5_rows}
        else:
            saved = h5_witness_map[key(row)]
            assert (int(saved["period"]), int(saved["start"]), saved["factor"]) == hit

    large_map = {key(r): r for r in large_witnesses}
    period_counts = Counter()
    max_end = 0
    for row in h6_rows:
        g = {c: row[c] for c in "abcdef"}
        out6 = "".join(g[c] for c in w6)
        assert first_short_square(out6) is None
        saved = large_map[key(row)]
        p, start, factor = int(saved["period"]), int(saved["start"]), saved["factor"]
        assert 6 <= p <= 100 and len(factor) == 2 * p
        assert out6[start:start + 2 * p] == factor
        assert Counter(factor[:p]) == Counter(factor[p:])
        period_counts[p] += 1
        max_end = max(max_end, start + 2 * p)

    print("replayed the 468 distinct h6^3 prefix survivors")
    print("114 receive a K=2..5 witness by h6^5(a); 354 survive through h6^6(a)")
    print(f"all 354 receive a K=6..100 witness: {dict(sorted(period_counts.items()))}")
    print(f"latest exclusive witness end in g(h6^6(a)): {max_end}")


if __name__ == "__main__":
    main()
