#!/usr/bin/env python3
"""Independent validation of Lab 14 exact-five residual K>=6 certificates."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WITNESSES = ROOT / "h6_exact5_lab14_h3_large_witnesses.tsv"
UNRESOLVED = ROOT / "h6_exact5_lab14_h3_unresolved.tsv"
SUMMARY = ROOT / "h6_exact5_lab14_h3_summary.tsv"
H = {"a": "ace", "b": "adf", "c": "bdf", "d": "bdc", "e": "afe", "f": "bce"}
BASE = ["short_position", *"abcdef"]
WITNESS_FIELDS = BASE + ["period", "start", "factor"]
SUMMARY_FIELDS = ["short_position", "total", "local_K3", "first_K2_to_K5", "first_K6_plus", "unresolved"]


def read(path, fields):
    with path.open(newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        assert reader.fieldnames == fields, (path.name, reader.fieldnames)
        return list(reader)


def iterate(n):
    word = "a"
    for _ in range(n):
        word = "".join(H[c] for c in word)
    return word


def parikh(w):
    return tuple(w.count(c) for c in "012")


def mapped(row, source):
    return "".join(row[c] for c in source)


def has_square(word, minimum, maximum):
    for period in range(minimum, maximum + 1):
        for start in range(len(word) - 2 * period + 1):
            if parikh(word[start:start + period]) == parikh(word[start + period:start + 2 * period]):
                return True
    return False


def main():
    source = iterate(3)
    assert source == "acebdfafeadfbdcbceacebceafe"
    witnesses = read(WITNESSES, WITNESS_FIELDS)
    unresolved = read(UNRESOLVED, BASE)
    summary = read(SUMMARY, SUMMARY_FIELDS)
    assert len(summary) == 3 and {r["short_position"] for r in summary} == set("abc")
    assert not unresolved

    periods = Counter()
    by_profile = Counter()
    witness_keys = set()
    for row in witnesses:
        short = row["short_position"]
        assert short in "abc"
        long_letters = set("abcdef") - {short}
        assert all(len(row[c]) == 3 for c in long_letters)
        assert len(row[short]) in (1, 2)
        assert all(set(row[c]) <= set("012") for c in "abcdef")
        out = mapped(row, source)
        period, start, factor = int(row["period"]), int(row["start"]), row["factor"]
        assert 6 <= period <= 100 and 0 <= start <= len(out) - 2 * period
        assert out[start:start + 2 * period] == factor
        assert parikh(factor[:period]) == parikh(factor[period:])
        assert not has_square(out, 2, 5), "saved large witness must be a K=2..5 residual"
        map_key = (short, *(row[c] for c in "abcdef"))
        assert map_key not in witness_keys
        witness_keys.add(map_key)
        periods[period] += 1
        by_profile[short] += 1

    for row in summary:
        short = row["short_position"]
        assert int(row["total"]) == 172_186_884
        assert int(row["local_K3"]) == 115_584_228
        assert int(row["unresolved"]) == 0
        assert int(row["first_K6_plus"]) == by_profile[short]
        assert int(row["first_K2_to_K5"]) + int(row["first_K6_plus"]) + int(row["local_K3"]) == int(row["total"])

    total_large = sum(by_profile.values())
    print("validated all saved K=6..100 exact-five factors, offsets, and equal Parikh halves")
    print("all three owned profiles have 172,186,884 maps; local K=3=115,584,228 each; unresolved=0")
    print(f"large-certificate rows: {total_large}; period distribution={dict(sorted(periods.items()))}")


if __name__ == "__main__":
    main()
