"""Exact checks of the logarithmic-range inequalities and witness strata."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt, lcm


def analytic(k, digits):
    # delta=alpha=1/4. Exponents divisible by six avoid irrational roots.
    m = 10**digits
    root = 10**(digits//3)
    sqrt_m = 10**(digits//2)
    assert root**3 == sqrt_m**2 == m
    gap = F(3,16)**k/2
    # Each falling numerator factorial loses at most 4k/m per factor.
    assert 8*k*k < m//2 and 4*k*k < m//2
    d = (2*k*(k+2)*3*digits*16**k + 3**k-1)//3**k
    x = F(d*(isqrt(k)+1),sqrt_m)
    assert x < 1
    strata = 2*4**k * 2*x
    log_typical = k*(F(48,root)+F(16*k,m))
    assert log_typical < 1
    typical_excess = 2*log_typical
    # exp(-2 root) <= s!/(2 root)^s <= m^(-s/4).
    s = 12*k
    assert s**12 <= m
    tail = F(8*4**k,m)  # includes the full (2K)^2 tilt, weakened using m^(-k) <= 1/m
    assert max(strata, typical_excess, tail) < gap/16
    # Bounds on natural logs: log(10)<3, log(16/3)>1.
    assert k*k > 3*digits  # outside the previous sqrt(log(m)/B) guarantee
    print(f"m=10^{digits}, k={k}: three errors < (3/16)^k/32; beyond prior square-root range")


def enumeration(weights, t, k):
    m = len(weights)
    # All collisions meet H since the exterior consists of distinct binary powers.
    H = {0,1,2,3,4}
    witnesses = list(combinations(range(m),t))
    values = [sum(weights[i] for i in group) for group in witnesses]
    fibers = Counter(values)
    scale = lcm(*fibers.values())
    mass = Counter()
    for group,s in zip(witnesses,values):
        for sub in combinations(group,k):
            mass[sub] += scale//fibers[s]
    norm = scale*len(fibers)*comb(t,k)
    by_j = defaultdict(Counter)
    for sub,n in mass.items():
        j = len(H.intersection(sub))
        by_j[j][sum(weights[i] for i in sub)] += n
    total = Counter()
    for j, counts in by_j.items():
        total.update(counts)
        lhs = F(sum(n*n for n in counts.values()),norm**2)
        N = comb(len(H),j)*comb(m-len(H),k-j)
        assert lhs <= F(comb(len(H),j)*N,comb(t,k)**2)
    q = F(len(fibers)*comb(m,k)*sum(n*n for n in total.values()),comb(m,t)*norm**2)
    assert q <= 1
    return q


if __name__ == '__main__':
    for k, digits in [(60,360),(135,600),(270,1200)]:
        analytic(k,digits)
    for k in (2,3,4):
        weights = [1,1,2,4,5]+[2**i for i in range(3,12)]
        print(f"actual merged fibers, m=14, t=7, k={k}: Q={enumeration(weights,7,k)}")
