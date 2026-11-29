#!/usr/bin/env python3
"""Replay all h^2-surviving short-image coding witnesses in the TSV."""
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
        word = "".join(H[c] for c in word)
    return word


def first_small_square(word):
    for p in range(2, 6):
        for i in range(len(word) - 2 * p + 1):
            left = Counter(word[i:i + p])
            right = Counter(word[i + p:i + 2 * p])
            if left == right:
                return p, i, word[i:i + 2 * p]
    return None


def factors(word, length):
    return {word[i:i + length] for i in range(len(word) - length + 1)}


def closure_languages():
    reachable = {"a"}
    while True:
        nxt = reachable | {y for x in reachable for y in H[x]}
        if nxt == reachable:
            break
        reachable = nxt
    f2 = {H[x][i:i + 2] for x in reachable for i in range(2)}
    while True:
        nxt = f2 | {H[x][-1] + H[y][0] for x, y in f2}
        if nxt == f2:
            break
        f2 = nxt
    f4 = set()
    for xy in f2:
        f4 |= factors(H[xy[0]] + H[xy[1]], 4)
    f10 = set()
    for u in f4:
        f10 |= factors("".join(H[x] for x in u), 10)
    return f2, f4, f10


def main():
    required = list("abcdef") + ["period", "start", "factor"]
    with (ROOT / "h6_nonuniform_len12_residuals.tsv").open(newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        assert reader.fieldnames == required
        rows = list(reader)

    w2, w3 = iterate(2), iterate(3)
    assert len(w2) == 9 and len(w3) == 27 and w3.startswith(w2)
    source = iterate(8)
    f2, f4, f10 = closure_languages()
    assert len(source) == 3**8
    assert len(f2) == 14 and len(f4) == 30 and len(f10) == 74
    assert factors(source, 2) == f2
    assert factors(source, 4) == f4
    assert factors(source, 10) == f10
    assert len(rows) == 17_982
    seen = set()
    for row in rows:
        g = tuple(row[c] for c in "abcdef")
        assert g not in seen
        seen.add(g)
        assert all(1 <= len(x) <= 2 and set(x) <= set("012") for x in g)
        code = dict(zip("abcdef", g))
        out2 = "".join(code[c] for c in w2)
        assert first_small_square(out2) is None
        out3 = "".join(code[c] for c in w3)
        p, start, factor = int(row["period"]), int(row["start"]), row["factor"]
        assert 2 <= p <= 5
        assert len(factor) == 2 * p
        assert out3[start:start + 2 * p] == factor
        assert Counter(factor[:p]) == Counter(factor[p:])

    print(f"replayed all {len(rows)} distinct h6^2 survivors")
    print("each listed morphism has no K=2..5 square in g(h6^2(a))")
    print("each has an explicit equal-Parikh square in g(h6^3(a))")
    print(f"independently matched exact source closures |F2|={len(f2)} |F4|={len(f4)} |F10|={len(f10)}")


if __name__ == "__main__":
    main()
