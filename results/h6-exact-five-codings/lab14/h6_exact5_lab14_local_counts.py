#!/usr/bin/env python3
"""Independent exact local K=3 counts for one length-1 image position."""
from collections import Counter
from itertools import product
from math import factorial

H6 = {"a": "ace", "b": "adf", "c": "bdf", "d": "bdc", "e": "afe", "f": "bce"}
LETTERS = "abcdef"


def iterate(n):
    word = "a"
    for _ in range(n):
        word = "".join(H6[c] for c in word)
    return word


def parikh_classes():
    classes = []
    for n0 in range(4):
        for n1 in range(4 - n0):
            n2 = 3 - n0 - n1
            multiplicity = factorial(3) // (factorial(n0) * factorial(n1) * factorial(n2))
            classes.append(((n0, n1, n2), multiplicity))
    assert len(classes) == 10 and sum(m for _, m in classes) == 27
    return classes


def main():
    source = iterate(3)
    assert source == "acebdfafeadfbdcbceacebceafe"
    edges = sorted({tuple(sorted(edge)) for edge in zip(source, source[1:])})
    classes = parikh_classes()
    total = 12 * 27**5
    assert total == 172_186_884
    totals = Counter()

    for short in LETTERS:
        vertices = [c for c in LETTERS if c != short]
        induced = [(x, y) for x, y in edges if x in vertices and y in vertices]
        good = 0
        for assignment in product(range(len(classes)), repeat=5):
            color = dict(zip(vertices, assignment))
            if any(color[x] == color[y] for x, y in induced):
                continue
            weight = 1
            for class_index in assignment:
                weight *= classes[class_index][1]
            good += weight
        remaining = 12 * good
        killed = total - remaining
        totals[short] = remaining
        print(f"short={short} edges={len(induced)} total={total} local_K3={killed} remaining={remaining}")

    assert set(totals.values()) == {56_602_656}
    assert sum(totals[c] for c in "abc") == 169_807_968
    assert sum(totals[c] for c in "def") == 169_807_968
    print("disjoint split {a,b,c}|{d,e,f}: 169,807,968 post-local maps per side")


if __name__ == "__main__":
    main()
