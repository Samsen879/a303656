from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path

p = Path("folded_pair.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "426b0cea5432b11ca428e370b5025cf01e3c80b6d937fdb315ac6a01b855ccdc"
)
g = run_path(str(p))
m0,m1,facts,rows = (g[k] for k in ("m0","m1","facts","rows"))
assert 73 in facts[0] and m1%73 != 0  # equal scaled first norms are impossible

for m,rs in zip((m0,m1),rows):
    Q,u,z,w = next(iter(rs))
    A = Q*Q+u*u
    s = -3*pow(u,-1,Q)%Q
    t = (3+u*s)//Q
    k = (A-2*(Q*s+u*t))//(2*A)
    s,t = s+k*Q,t+k*u
    j = (z-2*s)//Q
    assert (z,w) == (2*s+j*Q,2*t+j*u)
    aa,bb = (Q-w,u+z),(Q+w,u-z)
    assert sum(x*x for x in aa) == m
    assert sum(x*x for x in bb) == m+24

    vals = []
    for ratio in (1-F(24,m),F(1)):
        top = tuple((x+ratio*y)/2 for x,y in zip(aa,bb))
        bottom = ((aa[1]-ratio*bb[1])/2,(ratio*bb[0]-aa[0])/2)
        origin = tuple((x-j*y)/2 for x,y in zip(bottom,top))
        vals.append(top+origin)
    lo,hi = tuple(map(min,zip(*vals))),tuple(map(max,zip(*vals)))
    assert 0 < lo[1] <= hi[1] < lo[0] and min(lo[2:]) > 0
    amin,amax = sum(x*x for x in lo[:2]),sum(x*x for x in hi[:2])
    assert F(2*m,10**6) < amin <= amax < F(2*m,1000)
    assert F(2*m,10**8) < sum(x*x for x in lo[2:])
    assert sum(x*x for x in hi[2:]) < 2*m
    assert 2*sum(x*y for x,y in zip(hi[:2],hi[2:])) < amin
    D = m*(m+24)
    assert (m+11)**2 < D < (m+12)**2 and (m+12)**2-D == 144

cap = F(300*m1,m1-m0)**3
assert cap//1 == 80569548052079227 and cap < F(5,2)**87
assert all(5 not in fs for fs in (facts[0],facts[2]))
print("PASS native geometric margins, Pell reduction, and exact scale cutoff")
