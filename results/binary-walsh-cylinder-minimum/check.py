"""Exact reconstruction of agreement polynomials and the fixed-rule budget."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, isqrt


def submasks(bits):
    mask = bits
    while True:
        yield mask
        if mask == 0:
            break
        mask = (mask - 1) & bits


def rectangle_weights(t):
    # Coefficients scaled by |H|. Select the shorter of S and its
    # complement, breaking a tie in favor of the set omitting bit zero.
    length = 2 * t
    weights = Counter()
    for character in range(1 << length):
        size = character.bit_count()
        if size > t or (size == t and character & 1):
            continue
        for support in submasks(character):
            degree = support.bit_count()
            weights[support] += (-1) ** (size - degree) * 2 ** degree
    return weights


def verify_masks(t):
    weights = rectangle_weights(t)
    length = 2 * t
    full = (1 << length) - 1
    scale = 1 << (length - 1)
    values = []
    for agree in range(full + 1):
        paid = sum(weights[s] for s in submasks(agree))
        # Each pair belongs to a unique first-difference cut rectangle.
        repair = -paid if (length - agree.bit_count()) % 2 else 0
        assert paid + repair == scale * (agree == full)
        values.append(paid)
    top = [s for s in range(full + 1) if s.bit_count() == t]
    assert all(weights[s] + weights[s ^ full] == 2 ** t for s in top)
    active = sum(weights[s] != 0 for s in top)
    assert 2 * active == comb(length, t)
    return values, active


def verify_letter_pairs(t, q, values):
    length = 2 * t
    words = list(product(range(q), repeat=length))
    scale = 1 << (length - 1)
    free_weights = {}
    for x in words:
        for y in words:
            agree = sum((a == b) << i for i, (a, b) in enumerate(zip(x, y)))
            key = []
            for a, b in zip(x, y):
                if a == b:
                    key.append(("equal", a))
                else:
                    bit = (a ^ b).bit_length() - 1
                    key.append(("cut", bit, a >> bit))
            if (length - agree.bit_count()) % 2:
                correction = free_weights.setdefault(tuple(key), -values[agree])
            else:
                correction = 0
            assert values[agree] + correction == scale * (x == y)
    return len(words) ** 2


def recurrence(k, width, parent, child, calls, cutoff, prices):
    # Least integer per-vector price satisfying the two premises of step_of_cover.
    if k < cutoff:
        return (k + 1) << k
    v = child * (k // parent)
    batch = 1 << (k - v)
    price = (batch * prices[v] + (batch % width) * ((v + 1) << v)
             + ((cutoff + 1) << v) + 1)
    numerator = (width + 1) * (1 << k) + 1 + calls * price
    return (numerator + width - 1) // width


def verify_critical_budget():
    # An exact-rate test with nonzero remainders (W=3) and k mod m varying.
    width, parent, child, calls, cutoff = 3, 8, 2, 6, 8
    assert calls ** 2 * child == width ** 2 * parent
    prices = []
    maximum = Fraction(0)
    for k in range(2001):
        price = recurrence(k, width, parent, child, calls, cutoff, prices)
        prices.append(price)
        if k:
            ratio_squared = Fraction(price ** 2, k * 2 ** (2 * k))
            maximum = max(maximum, ratio_squared)
    assert maximum < 100
    print(f"critical budget: k=1..2000, max squared normalized cost < 100 ({float(maximum):.6f})")


if __name__ == "__main__":
    for t in range(1, 8):
        values, active = verify_masks(t)
        print(f"L={2*t:2}, masks={len(values):5}, active top supports={active}/{comb(2*t,t)}")
        if t <= 2:
            print("  checked ordered ternary pairs:", verify_letter_pairs(t, 3, values))
    for n, b in [(1, 32), (2, 256), (3, 512)]:
        q, t = 2 ** b, 2 * n
        length = 2 * t
        M = 2 * q ** t + 1
        D = 2 + length * q
        A = 2 * (M + D - 1)
        assert q >= max(384, 4*n+2, 2*n*b+3, (b+1)**length)
        p = isqrt(32*M*M.bit_length())
        # Lower bound P/W counting just the retained top supports.
        lower = Fraction(10 * p * 2 * D * M * (comb(length,t)//2), q ** t)
        assert lower ** 2 > A
        print(f"n={n}, b={b}, asymmetric charged subtotal squared > A")
    verify_critical_budget()
