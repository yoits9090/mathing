"""Exact side conditions and coefficient for the reparameterized guard estimate."""
from decimal import Decimal, localcontext
from fractions import Fraction as Q

kappa = 164
rho, h, t = Q(93,256), Q(3,4), Q(23,2**17)
phases, theta = 512, Q(517,512)
mu, nu = Q(105,8), Q(113,8)
a, b, v, d = Q(1,860), Q(1,4040), Q(1,624), Q(253,250)
B, K = theta**phases, kappa+nu
beta = (B-1)/B
p = rho+(1-rho)*t
assert B > 141 and phases*(theta-1)==5
assert p > Q(3,4)**4
assert (rho*(3+4*v/3))**8*p**105 < (a*v)**8
assert (1-p)**8*p**113 < (b*v)**8
z = (1-p)/(1+p)
assert sum(2*z**(2*i+1)/(2*i+1) for i in range(20)) > d > 0
gamma = rho/4 - ((Q(2,3)*a*(1/rho-1)+b)/(1+a)+2*v)/d
eps = mu*rho/kappa+a/d
assert 0 < gamma <= rho/4
assert (1-t)*(gamma*kappa+1/d)/K <= Q(1,4)
loss = eps+K*t/2+(K*t/2+K*rho/kappa)/(B-1)
slack = (1-h)*(gamma-loss/h)
assert slack > 0
c = (1-t)*beta**2*t*slack/(phases*(theta-1)*K)
assert Q(1026356450467,10**21) < c < Q(1026356450468,10**21)
incumbent_upper = Q(51149356887949948,10**26)
assert c > 2*incumbent_upper

def fair_bits(p):
    d = p.denominator
    assert d & (d-1) == 0
    return d.bit_length()-1
assert fair_bits(rho)+fair_bits(h)+2*fair_bits(t)+1 == 45
assert phases.bit_length()-1+fair_bits(t)+1 == 27
if __name__ == '__main__':
    with localcontext() as ctx:
        ctx.prec=28
        print(Decimal(c.numerator)/Decimal(c.denominator))
