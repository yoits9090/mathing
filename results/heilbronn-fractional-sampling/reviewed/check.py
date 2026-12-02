"""Check source identity and exact arithmetic without building Lean."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from math import comb, isqrt
from pathlib import Path
from subprocess import check_output
import json

lab = Path(__file__).resolve().parents[1]
parser = ArgumentParser()
parser.add_argument("--release", type=Path, default=lab / "r5-release-v1")
parser.add_argument("--checkout", type=Path, default=lab / "r5/project")
args = parser.parse_args()
release, checkout = args.release, args.checkout
def digest(path):
    return sha256(path.read_bytes()).hexdigest()
assert digest(release / "SHA256SUMS") == "524f3d64a11faebcf627310ccb6fa6784a8ac513b152dd97ee62a2cec67d55d7"
for line in (release / "SHA256SUMS").read_text().splitlines():
    h, name = line.split(maxsplit=1)
    assert digest(release / name) == h
pins = json.loads((release / "provenance.json").read_text())
assert check_output(["git","-C",checkout,"rev-parse","HEAD"]).decode().strip() == pins["base_commit"]
for name, h in pins["proof_sha256"].items():
    assert digest(checkout / name) == h
tree = "Submission/OAI/Geometry/HeilbronnTriangle/"
for name in ("Submission/Bridge/Assembly.lean", tree+"ParameterConclusion.lean", tree+"FinalSampling.lean", tree+"SharedGeometricAlteration.lean"):
    assert (checkout/name).read_bytes() == check_output(["git","-C",checkout,"show",pins["base_commit"]+":"+name])
print("Verified #3417 release manifest, 5 patched proof modules and 4 pinned upstream files.")
K = comb(comb(163,41),3)**2 + 1
A = 45435*K+20
old = Fraction(10,A)
quarter = Fraction(42,4*A+1)
limit = Fraction(22,2*A+1)
assert old == Fraction(pins["eta"])
assert quarter == Fraction(14,60580*K+27)
assert quarter-old == Fraction(2*A-10,A*(4*A+1))
assert quarter/old == Fraction(21*A,20*A+5)
assert old < quarter < limit < 1
for j in range(1,17):
    theta=Fraction(1,2)-Fraction(1,2**j)
    eta=(10+2*theta)/(A+theta)
    assert limit-eta==(2*A-10)*(Fraction(1,2)-theta)/((A+theta)*(A+Fraction(1,2)))
print("Actual K: exact quarter ratio, strict comparisons and 16 approach-to-endpoint identities passed.")
for s0 in range(1,80):
    for b in range(1,41):
        s=b*s0
        assert Fraction(comb(2*s,2),s)==2*s-1 <= b*4*s0
        assert Fraction(comb(2*s,3),s)==Fraction((2*s-1)*(2*s-2),3) <= b*b*8*s0*s0
print("3160 exact falling-factorial budgets passed, including S=1.")
for r in range(2,20001):
    b=isqrt(isqrt(r))
    assert b**4<=r<(b+1)**4 and (2*b)**4>=r
print("19999 quarter-power floor checks passed.")
# Exercise fractional interpolation for a modest toy A using only integers:
# m=ceil((2n)^(4/(4A+1))), with exact boundary tests.
toy_A=3
def prime(j):
    return j>=2 and all(j%d for d in range(2,isqrt(j)+1))
cases=0
for n in list(range(2,400))+[2**k for k in range(9,36)]:
    m=1
    while m**(4*toy_A+1)<(2*n)**4: m+=1
    r=next(k for k in range(m+1,2*m+1) if prime(k))
    b=isqrt(isqrt(r))
    s=b*r**toy_A
    assert n<=s and s**4<=(2*n)**4*4**(4*toy_A+1)
    cases+=1
print(f"{cases} toy all-n interpolation checks passed; the proof uses the actual fixed K.")
