"""Evaluate the literal rows in F_p[T]/(T^3-T-1), including zero labels."""
from functools import cache
from itertools import product
from collections import Counter
from math import prod

options = (
    ((0,1,1), (0,3,1), (1,4,-1), (2,0,1)),
    ((0,1,1), (1,2,1), (2,0,-1)),
    ((0,3,-1), (0,1,1), (1,4,1), (2,0,1)),
)
sectors = Counter()
for triple in product(*options):
    if sum(row[1] for row in triple) == 5:
        sectors[tuple(row[0] for row in triple), prod(row[2] for row in triple)] += 1
assert sum(sectors.values()) == 8
assert sectors[(0,0,0),1] == sectors[(0,0,0),-1] == 1
print("Eligible lower triples:", sorted(sectors.items()))
print("Contributions per ordered assignment:", 8**2 * 9, "out of", 48**2 * 45)

def test(p):
    assert all((i**3-i-1) % p for i in range(p))
    labels = list(product(range(p), repeat=3))
    def mul(x,y):
        c = [0]*5
        for i,j in product(range(3), repeat=2):
            c[i+j] += x[i]*y[j]
        return ((c[0]+c[3])%p,(c[1]+c[3]+c[4])%p,(c[2]+c[4])%p)
    @cache
    def power(x,n):
        if n == 0:
            return (1,0,0)
        half = power(x,n//2)
        squared = mul(half,half)
        return mul(squared,x) if n%2 else squared
    @cache
    def trace(x):
        a,b,c = (power(x,p**i) for i in range(3))
        t = tuple((j+k+l)%p for j,k,l in zip(a,b,c))
        assert t[1:] == (0,0)
        return t[0]
    @cache
    def row(i,x):
        heights = Counter()
        for (e,u,m),(f,v,n) in product(options[i],repeat=2):
            val = power(x,e+p*f+(2-i)*p**2)
            h = 5*u+30*v
            if i<2:
                for j,c in enumerate(val):
                    heights[h+j] += m*n*c
            else:
                for s in range(5):
                    heights[h+4-s] += m*n*trace(mul(power((0,1,0),s),val))
        return {h:v%p for h,v in heights.items() if v%p}
    @cache
    def ordered(x,y,z):
        last = row(2,z)
        return sum(a*b*last.get(179-i-j,0) for i,a in row(0,x).items()
                   for j,b in row(1,y).items())%p
    def sub(x,y):
        return tuple((a-b)%p for a,b in zip(x,y))
    count=0
    # Check every ordered label triple in both fields.
    for x,y,z in product(labels,repeat=3):
        val = (ordered(x,y,z)+ordered(y,z,x)+ordered(z,x,y)
               -ordered(x,z,y)-ordered(y,x,z)-ordered(z,y,x))%p
        v = mul(mul(sub(y,x),sub(z,x)),sub(z,y))
        norm = power(v,1+p+p*p)
        assert norm[1:] == (0,0) and val == (-3*norm[0])%p
        assert bool(val) == (p!=3 and len({x,y,z})==3)
        count += bool(val)
    print(f"p={p}: all {len(labels)**3} ordered triples passed; {count} nonzero coefficients.")

for p in (2,3):
    test(p)
