"""Verify the all-offset finite minimum and the constants in the tail argument."""
from fractions import Fraction


def minimum_cost(t):
    r = t * t // 4
    if r % 2 == 0:
        r -= 1
    h = r * t - 1
    q = r - 1
    assert q % 2 == 0
    costs = (4 * (h - batch * t) + 3 - 3 * offset
             for batch in range(1, q // 2 + 1) for offset in range(t))
    exact = min(costs)
    assert exact == 2 * h - t + 4
    assert 2 * exact >= 3 * h
    return h, exact


if __name__ == '__main__':
    for t in range(5, 64, 2):
        h, bound = minimum_cost(t)
        if t == 5:
            assert (h, bound) == (24, 47)
            print('t=5, h=24, i=10, d=4: 47 visits; 3h/2 = 36')
    mean = Fraction(1, 2)
    threshold = Fraction(1, 3)
    deviation = 1 - threshold / mean
    assert mean * deviation ** 2 / 2 == Fraction(1, 36)
    assert threshold * Fraction(3, 2) == Fraction(1, 2)
    print('all starts and first-success offsets verified for odd t=5..63')
    print('success threshold L/3; Chernoff exponent L/36; scans at least hL/2')
