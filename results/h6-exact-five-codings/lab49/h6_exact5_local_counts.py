#!/usr/bin/env python3
"""Exact adjacent-long K=3 local-prune counts for the six exact-five profiles."""
from collections import Counter
from itertools import combinations, product

H = {"a": "ace", "b": "adf", "c": "bdf", "d": "bdc", "e": "afe", "f": "bce"}
LETTERS = "abcdef"
SHORT_DOMAIN = [*"012", *(a + b for a, b in product("012", repeat=2))]

source = "a"
for _ in range(3):
    source = "".join(H[c] for c in source)
assert source == "acebdfafeadfbdcbceacebceafe"

edges = {frozenset(source[i:i + 2]) for i in range(len(source) - 1)}
long_class_counts = Counter(
    tuple(word.count(c) for c in "012")
    for word in map("".join, product("012", repeat=3))
)
assert len(long_class_counts) == 10 and sum(long_class_counts.values()) == 27

rows = []
for short_letter in LETTERS:
    profile = "".join(c for c in LETTERS if c != short_letter)
    long_edges = [edge for edge in edges if edge <= set(profile)]
    safe_weight = 0
    for signatures in product(long_class_counts, repeat=5):
        assignment = dict(zip(profile, signatures))
        if any(assignment[u] == assignment[v] for edge in long_edges for u, v in [tuple(edge)]):
            continue
        weight = 1
        for sig in signatures:
            weight *= long_class_counts[sig]
        safe_weight += weight
    total_long = 27 ** 5
    assert safe_weight <= total_long
    total_maps = total_long * len(SHORT_DOMAIN)
    killed_k3 = (total_long - safe_weight) * len(SHORT_DOMAIN)
    survivors = safe_weight * len(SHORT_DOMAIN)
    rows.append((profile, short_letter, len(long_edges), total_maps, killed_k3, survivors))

for row in rows:
    print("profile=%s short=%s long_edges=%d total=%d K3_local=%d left=%d" % row)
print("total_maps=%d K3_local=%d left=%d" % (
    sum(r[3] for r in rows), sum(r[4] for r in rows), sum(r[5] for r in rows)
))
assert sum(r[3] for r in rows) == 6 * 27 ** 5 * 12
