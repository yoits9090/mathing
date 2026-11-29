"""Check the finite cover and tail comparison from the unmodified v1.7 table."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import sector_bounds as arithmetic
from verify_gap_improvement import exp_upper as taylor_upper

ROOT = Path(__file__).resolve().parent
DELTA = Q(15161907, 100000000)
arithmetic.GRID = 10**1000
arithmetic.ROOT_MARGIN = Q(1, 10**450)


def check(condition, label):
    if not condition:
        raise ValueError(label)
    print(label)


def exp_upper(x):
    steps = 0
    while x > 1:
        x /= 2
        steps += 1
    result = arithmetic.significant_upper(taylor_upper(x), 40)
    for _ in range(steps):
        result = arithmetic.significant_upper(result * result, 40)
    return result


def finite_interval(level, first, last):
    n = level["n"]
    check(n <= first <= last, f"level {level['name']} valid on {first}..{last}")
    c, rho0, rho1 = (Q(level[key]) for key in ("c", "rho0", "rho1"))
    assert all(0 < x < 1 for x in (c, rho0, rho1))
    a = arithmetic.rounded(Q(level["r"]) * arithmetic.power(rho0, first - n))
    b = arithmetic.rounded(Q(level["s"]) * arithmetic.power(rho1, first - n))
    assert b < 1
    floor = arithmetic.rounded(arithmetic.power(c, last, False) * (1 - b) / (1 + a)**2, False)
    e = exp_upper(Q(level["beta"]) * DELTA)
    check(floor > (1 + e*e) / (1 + e)**2, "strict finite purity comparison passes")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    table = (ROOT / "quarter_refinement.json").read_bytes()
    blob = b"blob " + str(len(table)).encode() + b"\0" + table
    check(hashlib.sha1(blob).hexdigest() == "3b15f68339550d1263941f55c7bce9b55bf8806e", "upstream table blob matches")
    data = json.loads(table)
    levels = {level["name"]: level for level in data["levels"]}
    finite_interval(levels["5"], 2304, 11515)
    finite_interval(levels["7"], 11516, 32255)
    tail = data["tail"]
    w = Q(tail["w0"])
    beta = Q(tail["beta0"])
    B = Q(tail["B"])
    C = Q(tail["C"])
    check(tail["start"] == 32256 and beta == 12544 and B == Q(15, 2) and C == 6, "tail scale and constants match")
    w_max = Q(1, 10**6)
    check(0 < w <= w_max and C*w_max < 1 and B*w_max < Q(1, 2), "uniform invariant domain")
    check(B / (2-3*B*w_max) < C, "concentration gives excited-to-ground ratio < 6w on every scale")
    check(exp_upper(beta*DELTA)*C*w < 1, "strict all-scale exponential comparison at 0.15161907")


if __name__ == "__main__":
    main()
