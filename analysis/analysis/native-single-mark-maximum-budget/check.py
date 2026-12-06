from fractions import Fraction as F
from math import gcd, prod

def atan_partial(x, n):
    return sum((-1)**j * x**(2*j+1)/F(2*j+1) for j in range(n))

# Machin identity, lower by alternating-series bounds.
pi_lo = 16*atan_partial(F(1,5),6)-4*atan_partial(F(1,239),3)
assert pi_lo > F(333,106)
assert F(99,70)**2 > 2

cap = F(8,3)*F(99,70)*(F(5,2)-F(3,4)*F(333,106))
need = F(333,212)-1/(1-F(22689,10**8))
assert cap == F(2013,3710) < F(543,1000)
assert need > F(1141,2000) and need-cap > F(11,400)
assert need-F(8,45) > F(3927,10000)

s, t = 3**8+5**8, 3**16+5**8
h = t-s
M, a, D = 1512, 287, 10000
lo, hi = 6000000000, 6002000000

def factor(n):
    assert n > 0
    out = {}
    d = 2
    while d*d <= n:
        while n%d == 0:
            n //= d
            out[d] = out.get(d,0)+1
        d += 1
    if n > 1:
        out[n] = 1
    return out

def density(q):
    return F(2-int(h%q == 0), q)

rows = {}
for d in range(1,D+1):
    ff = factor(d)
    if all(q >= 11 and q%4 == 3 and e == 1 for q,e in ff.items()):
        rows[d] = prod(density(q)/(1-density(q)) for q in ff)
G = sum(rows.values())

for n, p, e, P, scaled in (
    (6001544087, 443, 1, 13546607, 283637),
    (6000402527,  11, 2, None,     28784),
):
    assert lo < n <= hi and n%M == a
    fu, fv = factor(n-s), factor(n-t)
    assert all(q%4 == 1 for q in fv)
    assert {q:v for q,v in fu.items() if q%4 == 3} == (
        {p:e, P:1} if P else {p:e})
    assert P is None or P > D
    assert 7 < p <= D
    Gp_full = sum(w for j,w in rows.items() if gcd(j,p) == 1)
    Gp_cut = sum(w for j,w in rows.items() if gcd(j,p) == 1 and p*j <= D)
    lam = -Gp_cut/((1-density(p))*G)
    assert 1+lam == (Gp_full-Gp_cut)/G
    assert (10**6*(1+lam)**2)//1 == scaled
    print(n, p, e, scaled)
print(cap, need)
