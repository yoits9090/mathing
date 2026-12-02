"""Recompute both scores and the side conditions using exact rational arithmetic."""
from fractions import Fraction as F
from decimal import Decimal, localcontext

kappa, rho, h, t = 164, F(93, 256), F(3, 4), F(23, 2**18)
mu, nu = F(105, 8), F(113, 8)
u, w, v, d = F(1, 867), F(1, 4088), F(1, 624), F(2024848371, 2000000000)
theta, phases = F(261, 256), 256
B, K, p = theta**phases, kappa + nu, rho + (1-rho)*t
beta = (B-1)/B
a = rho*(3 + 4*v/3)
assert p > F(3, 4)**4
assert a**8 * p**105 < (u*v)**8
assert (1-p)**8 * p**113 < (w*v)**8
z = (1-p)/(1+p)
assert 0 < d < sum(2*z**(2*i+1)/(2*i+1) for i in range(20))
b_y = (F(2,3)*u*(1/rho-1)+w)/(1+u)+2*v
gamma = rho/4-b_y/d
epsilon = mu*rho/kappa+u/d
assert 0 < gamma <= rho/4
assert (1-t)*(gamma*kappa+1/d)/K <= F(1,4)
def coefficient(guard_share):
    guard = guard_share*K*t
    loss = epsilon + guard + (guard+K*rho/kappa)/(B-1)
    slack = (1-h)*(gamma-loss/h)
    assert slack > 0
    return (1-t)*beta**2*t*slack/(phases*(theta-1)*K)
old, improved = coefficient(1), coefficient(F(1,2))
assert F(51149356887949946,10**26) < old < F(51149356887949948,10**26)
assert F(76625565840390854,10**26) < improved < F(76625565840390855,10**26)
ratio = improved / old
assert F(1498,1000) < ratio < F(1499,1000)
if __name__ == '__main__':
    with localcontext() as ctx:
        ctx.prec = 30
        for name, x in [('old', old), ('new', improved), ('ratio', ratio)]:
            print(name, Decimal(x.numerator)/Decimal(x.denominator))
