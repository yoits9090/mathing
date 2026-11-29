#!/usr/bin/env python3
"""Replay two primitive replacement divisors using exact integer arithmetic."""

from __future__ import annotations

import json
from math import isqrt


LIMIT = 10_057
CASES = (
    {
        "n": 10_006,
        "selected": 27_701,
        "selected_first": 2_707,
        "replacement": 96_959,
        "replacement_first": 10_006,
    },
    {
        "n": 10_057,
        "selected": 4_271,
        "selected_first": 1_396,
        "replacement": 5_229_317_146_253,
        "replacement_first": 10_057,
    },
)


def partition_numbers(limit: int) -> list[int]:
    """Return p(0),...,p(limit) by Euler's generalized-pentagonal recurrence."""
    p = [0] * (limit + 1)
    p[0] = 1
    for n in range(1, limit + 1):
        total = 0
        j = 1
        while True:
            g_minus = j * (3 * j - 1) // 2
            if g_minus > n:
                break
            sign = 1 if j % 2 else -1
            total += sign * p[n - g_minus]
            g_plus = j * (3 * j + 1) // 2
            if g_plus <= n:
                total += sign * p[n - g_plus]
            j += 1
        p[n] = total
    return p


def first_occurrence(p: list[int], q: int, n: int) -> int | None:
    """Scan every positive index k<=n and return the first with q|p(k)."""
    for k in range(1, n + 1):
        if p[k] % q == 0:
            return k
    return None


def trial_division_certificate(q: int) -> dict[str, int | bool]:
    """Prove primality by testing every integer divisor from 2 through sqrt(q)."""
    if q < 2:
        return {"prime": False, "sqrt_bound": 0, "divisors_checked": 0}
    bound = isqrt(q)
    for d in range(2, bound + 1):
        if q % d == 0:
            return {
                "prime": False,
                "sqrt_bound": bound,
                "divisors_checked": d - 1,
                "least_factor": d,
            }
    return {
        "prime": True,
        "sqrt_bound": bound,
        "divisors_checked": max(0, bound - 1),
    }


def certify(p: list[int], n: int, q: int, expected_first: int) -> dict[str, object]:
    first = first_occurrence(p, q, n)
    primality = trial_division_certificate(q)
    assert p[n] % q == 0
    assert first == expected_first
    assert primality["prime"] is True
    return {
        "prime": q,
        "first_occurrence": first,
        "target_index": n,
        "p_target_remainder": p[n] % q,
        "p_target_quotient": str(p[n] // q),
        "trial_division": primality,
    }


def main() -> None:
    p = partition_numbers(LIMIT)
    rows = []
    for case in CASES:
        n = case["n"]
        selected = certify(p, n, case["selected"], case["selected_first"])
        replacement = certify(
            p, n, case["replacement"], case["replacement_first"]
        )
        assert selected["first_occurrence"] < n
        assert replacement["first_occurrence"] == n
        rows.append(
            {
                "target_index": n,
                "published_selected_prime": selected,
                "primitive_replacement_prime": replacement,
            }
        )

    print(
        json.dumps(
            {
                "partition_recurrence": "Euler generalized-pentagonal recurrence",
                "computed_through": LIMIT,
                "all_arithmetic": "exact integers",
                "first_occurrence_scan_steps": sum(2 * row["n"] for row in CASES),
                "rows": rows,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
