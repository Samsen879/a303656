from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

X, Z, M = 2**120, 2**72, 432*343
ps0 = (11, 19, 23)
bits = list(product((0, 1), repeat=3))
def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))
def crt(a, m, b, d):
    return a + m*((b-a)*pow(m, -1, d) % d)
def local(z):
    return z % 7 != 0 or z % 49 == 0 and z % 343 != 0
def pick(es):
    return tuple(p for p, e in zip(ps0, es) if e)

def replay(A, B, cell, E, ps, n, hist):
    s, t = A**E[0]+B**E[1], A**E[2]+B**E[3]
    rs = tuple(p for p in ps if (n-s) % p == 0)
    qs = tuple(p for p in ps if (n-t) % p == 0)
    assert len(rs) == len(qs) == 2 and set(rs+qs) == set(ps)
    if prod(rs) < prod(qs):
        rs, qs, s, t = qs, rs, t, s
    x, y = rs
    R, Q, k = prod(rs), prod(qs), prod(ps0)
    K = R*Q
    assert all(prime(p) and p % 4 == 3 and p**5 > X for p in ps)
    assert prod(ps[1:]) <= 2**128 < K and K*min(ps) > Z*Z
    assert 0 < min(s,t) <= max(s,t) < X and gcd(K*k, (t-s)*M) == 1
    a = n % M
    assert a % 432 == cell and local(n-s) and local(n-t)
    n0 = crt(crt(a, M, s, R), M*R, t, Q)
    assert X < n0 <= 2*X and n0 == n
    def count(pp):
        states = [(n0, M*K)]
        for p in pp:
            states = [(crt(r,m,b,p),m*p) for r,m in states for b in (s,t)]
        return sum((2*X-r)//m - (X-r)//m for r,m in states)
    hits = [count(pick(es)) for es in bits]
    signed = sum(F((-1)**sum(es)*prod(pick(es)),2**sum(es))*v
                 for es,v in zip(bits,hits))
    assert signed == prod(1-F(p,2)*((n-s)*(n-t)%p==0) for p in ps0)
    for es in bits:
        d = prod(pick(es))
        c = k//d
        z = crt(crt((a-s)%M, M, 0, R*c), M*R*c, (t-s)%(Q*d), Q*d)
        rhs = (a-s)*pow(K*k,-1,M)*K*k + (t-s)*pow(M*R*c,-1,Q*d)*M*R*c
        assert (z-rhs) % (M*K*k) == 0
    splits = [(ps[0]*p,K//(ps[0]*p)) for p in ps[1:]]
    cap = max(Z//max(a,b) for a,b in splits)
    row = {1:F(1)}
    for p in range(11,cap+1,4):
        if prime(p) and gcd(p,k*(t-s)) == 1:
            row.update({m*p:g*F(2,p-2) for m,g in row.items() if m*p<=cap})
    coeffs = []
    for a,b in splits:
        total = F(0)
        for es in product((0,1,2),repeat=3):
            u = prod(p for p,i in zip(ps0,es) if i!=1)
            v = prod(p for p,i in zip(ps0,es) if i!=0)
            g = prod(F(2,p-2)-1 for p,i in zip(ps0,es) if i==2)
            total += g*sum(w for m,w in row.items() if m<=min(Z//(a*u),Z//(b*v)))
        coeffs.append(str(total))
    weighted = signed*(F(8,7)-F(hist[n%7],9))**-2
    print(A,B,cell,k,hits,weighted,coeffs)
    return x,y,Q,s,t

x,y,Q,s,t = replay(3,5,220,(41,33,33,41),
    (4304109499,4315119463,4322983723,4326129427),
    1428056216230616132961699010649753788,[0,2,2,1,2,1,1])
replay(7,13,4,(5,6,31,26),
    (4304109499,4315119463,4339236527,4375412123),
    2382805018087034177356007914479775828,[0,9,0,0,0,0,0])

r,c1,c2,j1,j2 = 4326129439,46607,53383,725341519,4045618468
assert prime(r) and r%4==3 and r**5>X
assert gcd((t-s)*M,c1*c2*r)==1
assert 0<j1<min(y,4304109499) and 0<j2<min(r,4304109499)
assert gcd(j1,c1*y*Q)==gcd(j2,c2*r*Q)==1
assert j1*c2*r-j2*c1*y == -3167*11*Q
address = j1*pow(c1*y,-1,Q)%Q
assert address == j2*pow(c2*r,-1,Q)%Q == 1601936782319997479
for yy,k,u,v,j in ((y,c1,209,223,j1),(r,c2,253,211,j2)):
    q,w = 4304109499,4322983723
    assert q*w==Q and u*v==k
    core = sorted((x,yy,q,w))
    K = prod(core)
    assert prod(core[1:])<=2**128<K and K*min(core)>Z*Z and j*X<M*K*k
    assert any(a*u<=Z and b*v<=Z
        for a,b in ((x*yy,Q),(Q,x*yy),(x*q,yy*w),(yy*w,x*q),
                    (x*w,yy*q),(yy*q,x*w)))
print("collision",address)
