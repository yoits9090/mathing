#!/usr/bin/env python3
"""Replay F10 witnesses for all 12 maps surviving the h6^3 prefix scan."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
H = {
    "a": "ace", "b": "adf", "c": "bdf",
    "d": "bdc", "e": "afe", "f": "bce",
}


def iterate(n):
    word = "a"
    for _ in range(n):
        word = "".join(H[x] for x in word)
    return word


def first_short_square(word):
    for p in range(2, 6):
        for i in range(len(word) - 2 * p + 1):
            if Counter(word[i:i + p]) == Counter(word[i + p:i + 2 * p]):
                return p, i, word[i:i + 2 * p]
    return None


def read_table(path, expected_header):
    with path.open(newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        assert reader.fieldnames == expected_header
        return list(reader)


def main():
    short_rows = read_table(ROOT / "h6_nonuniform_one_len3_survivors.tsv",
                            ["long_letter", *"abcdef"])
    witness_rows = read_table(
        ROOT / "h6_nonuniform_one_len3_f10_witnesses.tsv",
        ["long_letter", *"abcdef", "source_factor", "period", "start", "factor"],
    )
    assert len(short_rows) == len(witness_rows) == 12
    short_keys = {(int(r["long_letter"]), *(r[c] for c in "abcdef"))
                  for r in short_rows}
    witness_keys = {(int(r["long_letter"]), *(r[c] for c in "abcdef"))
                    for r in witness_rows}
    assert short_keys == witness_keys

    prefix3 = iterate(3)
    source8 = iterate(8)
    source_f10 = {source8[i:i + 10] for i in range(len(source8) - 9)}
    assert len(source8) == 3**8

    for row in witness_rows:
        long_letter = int(row["long_letter"])
        code = {c: row[c] for c in "abcdef"}
        assert len(code["abcdef"[long_letter]]) == 3
        assert all(1 <= len(code[c]) <= 2 for c in "abcdef"
                   if c != "abcdef"[long_letter])
        assert first_short_square("".join(code[c] for c in prefix3)) is None

        source_factor = row["source_factor"]
        assert len(source_factor) == 10 and source_factor in source_f10
        mapped = "".join(code[c] for c in source_factor)
        p, start, factor = int(row["period"]), int(row["start"]), row["factor"]
        assert 2 <= p <= 5 and len(factor) == 2 * p
        assert mapped[start:start + 2 * p] == factor
        assert Counter(factor[:p]) == Counter(factor[p:])

    print("replayed all 12 h6^3-prefix survivors")
    print("each listed source factor occurs in h6^8(a)")
    print("each mapped source factor has the listed K=2..5 abelian square")


if __name__ == "__main__":
    main()
