#!/usr/bin/env python3
"""Exact standard-library audit of the base rooted pair for the graft lemma."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

INPUT = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf-8"))
N = INPUT["base_order"]
ROOT = INPUT["root"]
TREES = {
    name: [tuple(edge) for edge in edges]
    for name, edges in INPUT["base_trees"].items()
}
assert INPUT["graft"] == {
    "type": "attach_m_common_leaves_to_root",
    "parameter": "m",
    "minimum": 0,
    "root": ROOT,
}


def padd(a, b):
    out = [0] * max(len(a), len(b))
    for i, x in enumerate(a): out[i] += x
    for i, x in enumerate(b): out[i] += x
    return tuple(out)


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] += x * y
    return tuple(out)


def shift(poly):
    return (0,) + tuple(poly)


def one_plus(poly):
    return padd((1,), poly)


def adjacency(edges):
    adj = {v: set() for v in range(N)}
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    return adj


def rooted_data(adj, root, allowed):
    parent = {root: None}
    order = [root]
    for v in order:
        for w in sorted(adj[v]):
            if w in allowed and w != parent[v]:
                parent[w] = v
                order.append(w)
    assert set(order) == set(allowed)
    children = {v: [] for v in allowed}
    for v in order[1:]: children[parent[v]].append(v)
    sub, F, H = {}, {}, {}
    for v in reversed(order):
        sub[v] = 1 + sum(sub[w] for w in children[v])
        product = (1,)
        for w in children[v]: product = pmul(product, one_plus(F[w]))
        F[v] = shift(product)
        H[v] = F[v]
        for w in children[v]: H[v] = padd(H[v], H[w])
    return {
        "parent": parent,
        "children": children,
        "subtree_sizes": sub,
        "F": F[root],
        "H": H[root],
    }


def components(adj, blocked_edges):
    blocked = {frozenset(e) for e in blocked_edges}
    seen, comps = set(), []
    for start in adj:
        if start in seen: continue
        stack = [start]; seen.add(start); comp = set()
        while stack:
            v = stack.pop(); comp.add(v)
            for w in adj[v]:
                if frozenset((v,w)) in blocked or w in seen: continue
                seen.add(w); stack.append(w)
        comps.append(comp)
    return comps


def profiles(adj, edges, root):
    r1 = Counter()
    for edge in edges:
        comps = components(adj, (edge,))
        root_comp = next(c for c in comps if root in c)
        away = next(c for c in comps if root not in c)
        r1[len(away)] += 1
    r2 = Counter()
    for e1, e2 in combinations(edges, 2):
        comps = components(adj, (e1,e2))
        root_comp = next(c for c in comps if root in c)
        other = sorted((len(c) for c in comps if root not in c))
        r2[(len(root_comp), other[0], other[1])] += 1
    c2 = Counter()
    for d, count in r1.items(): c2[tuple(sorted((d,N-d), reverse=True))] += count
    c3 = Counter()
    for (q,x,y), count in r2.items(): c3[tuple(sorted((q,x,y), reverse=True))] += count
    return r1, r2, c2, c3


def centroid_set(adj):
    out = []
    n = len(adj)
    for v in adj:
        allowed = set(adj) - {v}
        seen, sizes = set(), []
        for start in allowed:
            if start in seen: continue
            stack = [start]; seen.add(start); size = 0
            while stack:
                u = stack.pop(); size += 1
                for w in adj[u]:
                    if w == v or w in seen: continue
                    seen.add(w); stack.append(w)
            sizes.append(size)
        if max(sizes, default=0) * 2 <= n:
            out.append(v)
    return out


def branch_data(adj, root=ROOT):
    branches = []
    for br in sorted(adj[root]):
        allowed = set()
        stack = [br]
        while stack:
            v = stack.pop()
            if v in allowed: continue
            allowed.add(v)
            stack.extend(w for w in adj[v] if w != root and w not in allowed)
        data = rooted_data(adj, br, allowed)
        data["root"] = br
        data["child_subtree_sizes"] = sorted(data["subtree_sizes"][w] for w in data["children"][br])
        branches.append(data)
    return branches


def serial_counter(counter):
    return [[list(k) if isinstance(k, tuple) else k, counter[k]] for k in sorted(counter)]


def main():
    assert N == 23 and ROOT in range(N)
    assert set(TREES) == {"T0", "T0_prime"}
    all_data = {}
    for name, edges in TREES.items():
        adj = adjacency(edges)
        assert len(edges) == N - 1
        assert len(components(adj, ())) == 1
        center = centroid_set(adj)
        assert center == [ROOT]
        root_data = rooted_data(adj, ROOT, set(adj))
        branches = branch_data(adj, ROOT)
        r1, r2, c2, c3 = profiles(adj, edges, ROOT)
        assert sum(r1.values()) == N - 1
        assert sum(r2.values()) == (N - 1) * (N - 2) // 2
        all_data[name] = {
            "centroids": center,
            "root_F_coefficients_by_degree": list(root_data["F"]),
            "root_H_coefficients_by_degree": list(root_data["H"]),
            "branch_data": [
                {
                    "root": b["root"],
                    "child_subtree_sizes": b["child_subtree_sizes"],
                    "F_coefficients_by_degree": list(b["F"]),
                    "H_coefficients_by_degree": list(b["H"]),
                }
                for b in branches
            ],
            "R1": serial_counter(r1),
            "R2": serial_counter(r2),
            "unrooted_two_part_cut_profile": serial_counter(c2),
            "unrooted_three_part_cut_profile": serial_counter(c3),
        }
    a, b = all_data["T0"], all_data["T0_prime"]
    assert a["root_F_coefficients_by_degree"] == b["root_F_coefficients_by_degree"]
    assert a["root_H_coefficients_by_degree"] == b["root_H_coefficients_by_degree"]
    assert a["R1"] == b["R1"]
    assert a["R2"] == b["R2"]
    assert a["unrooted_two_part_cut_profile"] == b["unrooted_two_part_cut_profile"]
    assert a["unrooted_three_part_cut_profile"] == b["unrooted_three_part_cut_profile"]
    branch_sizes_a = sorted(bd["child_subtree_sizes"] for bd in a["branch_data"])
    branch_sizes_b = sorted(bd["child_subtree_sizes"] for bd in b["branch_data"])
    assert branch_sizes_a != branch_sizes_b
    out = {
        "order": N,
        "edge_count": N - 1,
        "trees": all_data,
        "equal_root_F_H_R1_R2": True,
        "rooted_branch_child_size_multisets_differ": True,
        "two_edge_deletion_count_per_tree": 231,
        "distinct_R2_coordinates": len(all_data["T0"]["R2"]),
        "graft_family_claim": f"For every m>=0, identify the root of a common rooted m-leaf star with vertex {ROOT}; the common-root graft lemma then yields equal I3 at order {N}+m.",
    }
    print(json.dumps(out, separators=(",", ":")))


if __name__ == "__main__":
    main()
