#!/usr/bin/env python3
"""Independent replay of the pair-plus-triangle additive rank certificate."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import sys


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def scale(c, a):
    return (c * a[0], c * a[1])


def sgn(x):
    if not x:
        raise AssertionError("zero sign at purported generic event")
    return 1 if x > 0 else -1


def crossing_center(coords, e, f):
    a, b = e
    c, d = f
    p = coords[a]
    q = coords[c]
    r = sub(coords[b], coords[a])
    s = sub(coords[d], coords[c])
    denominator = det(r, s)
    if not denominator:
        return None
    t = F(det(sub(q, p), s), denominator)
    u = F(det(sub(q, p), r), denominator)
    if not (0 < t < 1 and 0 < u < 1):
        return None
    return add(p, scale(t, r))


def check_base(coords):
    if set(coords) != set(range(16)) or len(set(coords.values())) != 16:
        raise AssertionError("base does not have 16 distinct positioned vertices")
    for a, b, c in combinations(range(16), 3):
        if det(sub(coords[b], coords[a]), sub(coords[c], coords[a])) == 0:
            raise AssertionError(("collinear vertex triple", (a, b, c)))
    centers = defaultdict(list)
    edges = tuple(combinations(range(16), 2))
    for e, f in combinations(edges, 2):
        if set(e) & set(f):
            continue
        p = crossing_center(coords, e, f)
        if p is not None:
            centers[p].append((e, f))
    origin = (F(0), F(0))
    if any(p != origin and len(pairs) != 1
           for p, pairs in centers.items()):
        raise AssertionError("extra repeated proper crossing center")
    expected = {
        tuple(sorted(((0, 1), (2, 3)))),
        tuple(sorted(((0, 1), (4, 5)))),
        tuple(sorted(((2, 3), (4, 5)))),
    }
    observed = {tuple(sorted(pair)) for pair in centers.get(origin, ())}
    if observed != expected:
        raise AssertionError(("wrong event edge pairs", observed))
    return len(centers)


def winding(coords, tri):
    a, b, c = (coords[i] for i in tri)
    area = det(sub(b, a), sub(c, a))
    if not area:
        raise AssertionError(("degenerate triangle", tri))
    sides = (
        det(sub(b, a), (-a[0], -a[1])),
        det(sub(c, b), (-b[0], -b[1])),
        det(sub(a, c), (-c[0], -c[1])),
    )
    if any(x == 0 for x in sides):
        raise AssertionError(("origin on triangle edge", tri))
    if all(sgn(x) == sgn(area) for x in sides):
        return sgn(area)
    return 0


def triple_partitions(items):
    items = tuple(sorted(items))
    if not items:
        yield ()
        return
    first, tail = items[0], items[1:]
    for pair in combinations(tail, 2):
        tri = tuple(sorted((first, *pair)))
        rest = tuple(x for x in tail if x not in pair)
        for suffix in triple_partitions(rest):
            yield (tri, *suffix)


def outside_data(coords):
    outside = tuple(range(6, 16))
    winds = {tri: winding(coords, tri) for tri in combinations(outside, 3)}
    sums = [0] * 10
    containing = [defaultdict(int) for _ in outside]
    for h_index, h in enumerate(outside):
        rest = tuple(x for x in outside if x != h)
        for partition in triple_partitions(rest):
            product = 1
            for tri in partition:
                product *= winds[tri]
                if not product:
                    break
            if not product:
                continue
            sums[h_index] += product
            for tri in partition:
                containing[h_index][tri] += product
    return outside, winds, sums, containing


def edge_eta(edge, h):
    a, b, c = tuple(sorted((*edge, h)))
    return 1 if edge in {(a, b), (b, c), (c, a)} else -1


def pair_order():
    edges = tuple(combinations(range(16), 2))
    return [(e, f) for e, f in combinations(edges, 2)
            if not set(e) & set(f)]


def local_row(labels, coords, outside, sums, containing,
              pair_index, triangle_index):
    position = {label: i for i, label in enumerate(labels)}
    roles = [tuple(sorted((labels[0], labels[1]))),
             tuple(sorted((labels[2], labels[3]))),
             tuple(sorted((labels[4], labels[5])))]
    direction = {e: sub(coords[position[e[1]]], coords[position[e[0]]])
                 for e in roles}
    moved = roles[2]
    v = (F(1), F(0))
    z = (F(0), F(0))
    outside_labels = labels[6:]
    row = defaultdict(int)
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        center_pair = tuple(sorted((roles[i], roles[j])))
        third = roles[k]
        e1, e2 = center_pair
        d1, d2 = direction[e1], direction[e2]
        v1 = v if e1 == moved else z
        v2 = v if e2 == moved else z
        vt = v if third == moved else z
        denominator = det(d2, d1)
        if not denominator:
            raise AssertionError("parallel center edges")
        alpha = F(det(d2, sub(v2, v1)), denominator)
        p_velocity = add(v1, scale(alpha, d1))
        crossing_sign = sgn(det(d1, d2))
        motion_sign = sgn(det(direction[third], sub(p_velocity, vt)))
        factor = crossing_sign * motion_sign

        row[pair_index[center_pair]] += factor * sum(
            edge_eta(third, h) * sums[jj]
            for jj, h in enumerate(outside_labels)
        )
        for h_index, h in enumerate(outside_labels):
            eta = edge_eta(third, h)
            tau = tuple(sorted((*third, h)))
            row[len(pair_index) + triangle_index[tau]] += (
                factor * eta * sums[h_index]
            )
            for positional_triangle, value in containing[h_index].items():
                assigned_triangle = tuple(sorted(
                    outside_labels[outside.index(position)]
                    for position in positional_triangle
                ))
                row[len(pair_index) + triangle_index[assigned_triangle]] += (
                    factor * eta * value
                )
    return {col: val % 3 for col, val in row.items() if val % 3}


def dict_to_bits(row):
    ones = twos = 0
    for col, val in row.items():
        if val % 3 == 1:
            ones |= 1 << col
        elif val % 3 == 2:
            twos |= 1 << col
    return ones, twos


def add_bits(a, b):
    a1, a2 = a
    b1, b2 = b
    aa, bb = a1 | a2, b1 | b2
    return ((a1 & ~bb) | (b1 & ~aa) | (a2 & b2),
            (a2 & ~bb) | (b2 & ~aa) | (a1 & b1))


def insert_basis(row, basis):
    ones, twos = dict_to_bits(row)
    while ones or twos:
        all_bits = ones | twos
        low = all_bits & -all_bits
        pivot = low.bit_length() - 1
        if pivot not in basis:
            if twos & low:
                ones, twos = twos, ones
            basis[pivot] = (ones, twos)
            return True
        b1, b2 = basis[pivot]
        if ones & low:
            ones, twos = add_bits((ones, twos), (b2, b1))
        else:
            ones, twos = add_bits((ones, twos), (b1, b2))
    return False


def gauge_vectors(pairs, pair_index, triangles, triangle_index):
    vectors = []
    # Constant triangle potential c=1.
    row = {}
    for p, col in pair_index.items():
        complement = set(range(16)) - set(p[0]) - set(p[1])
        row[col] = (-1) % 3
    for tri in triangles:
        row[len(pairs) + triangle_index[tri]] = 1
    vectors.append(row)
    # One vertex potential a_v=1 for each label v.
    for v in range(16):
        row = {}
        for p, col in pair_index.items():
            complement = set(range(16)) - set(p[0]) - set(p[1])
            if v in complement:
                row[col] = 2
        for tri in triangles:
            if v in tri:
                row[len(pairs) + triangle_index[tri]] = 1
        vectors.append(row)
    return vectors


def main(path):
    cert = json.load(open(path))
    pairs = pair_order()
    pair_index = {p: i for i, p in enumerate(pairs)}
    triangles = tuple(combinations(range(16), 3))
    triangle_index = {t: i for i, t in enumerate(triangles)}
    if cert["pair_variable_order"] != [[list(e), list(f)] for e, f in pairs]:
        raise AssertionError("pair variable ordering mismatch")
    if cert["triangle_variable_order"] != [list(t) for t in triangles]:
        raise AssertionError("triangle variable ordering mismatch")
    if len(pairs) != 5460 or len(triangles) != 560:
        raise AssertionError("wrong variable count")

    base_data = {}
    crossing_counts = {}
    for base_id, raw in cert["bases_by_id"].items():
        coords = {int(i): (F(x), F(y)) for i, (x, y) in raw.items()}
        crossing_counts[base_id] = check_base(coords)
        outside, winds, sums, containing = outside_data(coords)
        base_data[base_id] = (coords, outside, winds, sums, containing)
    basis = {}
    for index, equation in enumerate(cert["independent_equations"], 1):
        base_id = str(equation["base_id"])
        if base_id not in base_data:
            raise AssertionError(("unknown base id", base_id))
        labels = tuple(equation["labels_at_position"])
        if sorted(labels) != list(range(16)) or tuple(sorted(labels[6:])) != labels[6:]:
            raise AssertionError(("invalid labeling", labels))
        coords, outside, winds, sums, containing = base_data[base_id]
        stat = next(s for s in cert["base_stats"]
                    if str(s["base_id"]) == base_id)
        if ("outside_partition_sums" in stat
                and list(sums) != stat["outside_partition_sums"]):
            raise AssertionError(("outside partition sums mismatch", base_id))
        row = local_row(labels, coords, outside, sums, containing,
                        pair_index, triangle_index)
        if [list(item) for item in sorted(row.items())] != equation["row"]:
            raise AssertionError(("row mismatch", index, base_id))
        if not insert_basis(row, basis):
            raise AssertionError(("dependent retained row", index))

    # Verify the 16-dimensional zero-weight gauge lies in the row kernel.
    vectors = gauge_vectors(pairs, pair_index, triangles, triangle_index)
    for equation in cert["independent_equations"]:
        row = {int(c): int(v) for c, v in equation["row"]}
        for gauge in vectors:
            if sum(value * gauge.get(col, 0) for col, value in row.items()) % 3:
                raise AssertionError("a row does not annihilate the zero-weight gauge")
    gauge_basis = {}
    for vector in vectors:
        insert_basis(vector, gauge_basis)
    if len(gauge_basis) != 16:
        raise AssertionError(("wrong gauge dimension", len(gauge_basis)))

    variable_count = len(pairs) + len(triangles)
    rank = len(basis)
    if rank != 6004:
        raise AssertionError(("unexpected rank", rank))
    print(json.dumps({
        "verified": True,
        "bases": len(base_data),
        "proper_crossing_centers_by_base": crossing_counts,
        "independent_equations": len(cert["independent_equations"]),
        "variables": variable_count,
        "rank_mod3": rank,
        "parameter_nullity": variable_count-rank,
        "zero_weight_gauge_dimension": len(gauge_basis),
        "nonzero_witness_weight_nullity": variable_count-rank-len(gauge_basis),
    }, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) > 2:
        raise SystemExit("usage: python3 verify_q6_pair_triangle_additive_certificate.py [certificate.json]")
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])
        if not path.is_absolute():
            path = Path(__file__).resolve().parent / path
    else:
        path = Path(__file__).resolve().with_name("certificate.json")
    main(path)
