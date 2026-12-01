from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, isqrt, lcm

X = 5**2880
s, t = 3**1000 + 5**224, 3**2000 + 5**296
M, D, p, q = 1512, 725, 19, 31
x, Y = 3*X//5 + 5, M*8192 + 17
assert (t-s) % p and (t-s) % q and s % 7 and t % 7
assert (t-s) % 864 == 0
for b, j, lo, hi in [(3,1000,9,12), (3,2000,18,24),
                     (5,224,3,6), (5,296,3,6)]:
    assert X**lo <= b**(40*j) <= X**hi

pr = [u for u in range(7, D+1, 4) if gcd(u,M) == 1
      and all(u % v for v in range(2,isqrt(u)+1))]
g = {u:F(1+(s%u != t%u),u) for u in pr}
rows = {1:(1,F(1),F(1))}
for u in pr:
    for d,(mu,w,v) in list(rows.items()):
        if d*u <= D:
            rows[d*u] = (-mu,w*g[u]/(1-g[u]),v/(1-g[u]))

def G(B,k):
    return sum(w for d,(_,w,_) in rows.items() if d<=B and gcd(d,k)==1)

norm = G(D,1)
def coeff(B,k):
    return {d:mu*v*G(B//d,k*d)/norm for d,(mu,_,v) in rows.items()
            if d<=B and gcd(d,k)==1}

P = coeff(D,1)
lo, hi = D//(p*q), D//q
H = coeff(lo,p*q)
for d,v in coeff(hi,p*q).items():
    H[d] = H.get(d,0)-v

def bilinear(P,H,kernel):
    return sum(u*v*kernel(lcm(d,e))
               for d,u in P.items() for e,v in H.items())

@cache
def local(d):
    a = F(1,p*q)
    for u in pr:
        if u not in (p,q) and d%u==0:
            a *= g[u]
    return a

W = (G(hi,p*q)-G(lo,p*q))/(p*q*norm**2)
R = (G(D,p*q)-G(D//p,p*q))/(p*q*norm**2)
assert bilinear(P,H,local) == bilinear(H,H,local) == W
assert bilinear(P,P,local) == W+R and min(W,R)>0

for r in (287,1043):
    j0, j1 = (x-r)//M, (x+Y-r)//M

    @cache
    def endpoint(d):
        roots, m = [0], 1
        for u in [p,q] + [v for v in pr if v not in (p,q) and d%v==0]:
            vals = [s] if u==p else [t] if u==q else [s,t]
            addresses = {(v-r)*pow(M,-1,u)%u for v in vals}
            roots = [v+m*((w-v)*pow(m,-1,u)%u)
                     for v,w in product(roots,addresses)]
            m *= u
        return sum((j1-v)//m-(j0-v)//m for v in roots)

    def ev(poly,m):
        return sum(v for d,v in poly.items() if m%d==0)

    A = B = C = hits = 0
    for j in range(j0+1,j1+1):
        n = r+M*j
        if (n-s)%p or (n-t)%q:
            continue
        hits += 1
        m = (n-s)*(n-t)
        u,v = ev(P,m),ev(H,m)
        A += u*v
        B += v*v
        C += u*u
    assert hits == endpoint(1)
    assert (A,B,C) == (bilinear(P,H,endpoint), bilinear(H,H,endpoint),
                       bilinear(P,P,endpoint))
    assert 0 < A*A <= B*C
    print(r%216,j1-j0,hits,*(int(v*10**6) for v in (W,R,A,B,C)))
