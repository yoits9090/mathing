"""Exact checks of joint-type incidence and row-class rounding. Standard library."""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from math import comb, factorial, prod

def word_type(w):
    return tuple(w.count(i) for i in range(3))

def check(length):
    words = list(product(range(3), repeat=length))
    types = {word_type(w) for w in words}
    tests = 0
    for p in types:
        outputs = [w for w in words if word_type(w) == p]
        joint = {}
        for x in outputs:
            for r in product(*(range(i+1) for i in x)):
                matrix = tuple(sum(pair == cell for pair in zip(x, r))
                               for cell in product(range(3), repeat=2))
                joint.setdefault(matrix, []).append((x,r))
        for m, edges in joint.items():
            dx = Counter(x for x, r in edges)
            dr = Counter(r for x, r in edges)
            s = tuple(sum(m[3*i+j] for i in range(3)) for j in range(3))
            row_class = [r for r in words if word_type(r) == s]
            d = prod(factorial(v) for v in p) // prod(factorial(v) for v in m)
            e = prod(factorial(v) for v in s) // prod(factorial(v) for v in m)
            assert dx == Counter({x:d for x in outputs})
            assert dr == Counter({r:e for r in row_class})
            for size in range(len(row_class)+1):
                for subset in combinations(row_class, size):
                    bank = set(subset)
                    missed = sum(r not in bank for _,r in edges)
                    assert Fraction(missed,len(outputs)) == d*(1-Fraction(size,len(row_class)))
                    tests += 1
        if length == 2:
            degree = {w:sum(all(i<=j for i,j in zip(w,x)) for x in outputs) for w in words}
            def choose(n,k):
                return comb(n,k) if 0<=k<=n else 0
            for w, d in degree.items():
                r0, _, r2 = word_type(w)
                assert d == choose(r0,p[0])*choose(length-p[0]-r2,p[2]-r2)
            prices = [(1,1), (1,2), (2,1), (2,3)]
            test_cases = []
            for a,b in prices:
                for forced in (set(), {w for w in words if sum(w)<=1}):
                    opt = forced | {w for w,d in degree.items() if b*d>a*len(outputs)}
                    value = a*len(opt)+b*max(sum(r not in opt for r in product(*(range(j+1) for j in x))) for x in outputs)
                    test_cases.append((a,b,forced,value))
            for mask in range(1 << len(words)):
                bank = {w for i,w in enumerate(words) if (mask >> i) & 1}
                freq = Counter(map(word_type,bank))
                total = Counter(map(word_type,words))
                rounded = {w for w in words if 2*freq[word_type(w)] >= total[word_type(w)]}
                def counts(b):
                    return [sum(r not in b for r in product(*(range(i+1) for i in x))) for x in outputs]
                cm, cr = counts(bank), counts(rounded)
                for a,b,forced,value in test_cases:
                    if forced <= bank:
                        assert value <= a*len(bank)+b*max(cm)
                assert len(rounded) <= 2*len(bank)
                assert len(set(cr)) == 1 and cr[0]*len(outputs) <= 2*sum(cm)
    print('length',length,'conditional-class/bank checks',tests)

if __name__=='__main__':
    for n in (1,2,3,4):
        check(n)
