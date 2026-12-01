"""Reconstruct both continuous upper bounds via direct finite K, A, E, D at P=256."""
from fractions import Fraction
from pathlib import Path
import json
from flint import arb, fmpq, ctx

ctx.prec = 160
def exact(v):
    z = Fraction(v)
    return arb(fmpq(z.numerator,z.denominator))

params=json.loads(Path(__file__).with_name("point.json").read_text())
tau,eta,k,p,q=map(exact,(params[z] for z in ("tau0","eta","kappa","p","q_m")))
delta=eta-tau
a=delta/(2*tau-eta)
rho_c=eta-exact("0.0000025")
log_two=arb(2).log()
def log2(x):
    return x.log()/log_two
def exp2(x):
    return (x*log_two).exp()

# The two strip norms are bounds on the score fields, independent of tau and eta.
assert p*(delta+exact("1.326")) < 21
assert q*(a*exact("19.178")+exact("1.326")) < 21
P=256
angles=[arb(fmpq(2*i,P)) for i in range(P)]
cosines=[v.cos_pi() for v in angles]
sines=[v.sin_pi() for v in angles]
def densities(key):
    c=list(map(exact, params[key]))
    logs=[sum(c[j-1]*cosines[j*i%P]+c[15+j]*sines[j*i%P] for j in range(1,17)) for i in range(P)]
    values=[exp2(z) for z in logs]
    normal=sum(values)/P
    starred_log_norm=log2(sum(exp2(k*z) for z in logs)/P)
    return [v/normal for v in values], [log2(v/normal) for v in values], [k*z-starred_log_norm for z in logs]

f,lf,lfs=densities("rc")
g,lg,lgs=densities("sc")
m1,m2=arb(0),arb(0)
for x in range(P):
    mass=[f[(x+w)%P]*g[w] for w in range(P)]
    total=sum(mass)
    lq=log2(total/P)
    D=A=E=arb(0)
    for w,mass_w in enumerate(mass):
        y=(x+w)%P
        D+=mass_w*(lf[y]+lg[w]-lq)
        A+=mass_w*lfs[y]
        E+=mass_w*lgs[w]
    u=(A+E-D)/total
    v=(2*D-A-E)/total
    amp=2+2*cosines[x]
    m1+=amp*exp2(p*(delta-u))
    m2+=amp*exp2(q*(a*v-u))
for i,m in enumerate([m1/P,m2/P],start=1):
    upper=log2(exp2(arb(2)**-44)*m+arb(2)**-48)
    assert upper<rho_c
    print(f"M{i} direct log2 finite = {log2(m).str(20)}, continuous log2 upper <= {upper.upper().str(20)}.")
