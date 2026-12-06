from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod

X,s,t,J,b = 65536,32,368,432*49,1732
h = (t-s)//4
lo,hi = (X-b)//J+1,(2*X-b)//J
N = hi-lo+1
pts = [b+J*k for k in range(lo,hi+1)]
assert (s,t) == (3**3+5,3**5+5**3)
assert pts == [86404,107572,128740]
assert all(n%216==4 and (n-s)%16==(n-t)%16==4 for n in pts)
assert all((n-s)%7 and (n-t)%7 for n in pts) and h == 84

def factors(d):
    p,out = 2,[]
    while p*p <= d:
        if d%p == 0:
            out.append(p)
            d //= p
            assert d%p
        p += 1
    if d > 1:
        out.append(d)
    return out

def good_sqfree(d):
    p = 2
    n = d
    while p*p <= n:
        if n%p == 0:
            n //= p
            if n%p==0 or p<=7 or p%4!=3 or h%p==0:
                return False
        p += 1
    return n==1 or (n>7 and n%4==3 and h%n)

def roots(m):
    ps = factors(m)
    for mask in product((0,1),repeat=len(ps)):
        a = prod(p for p,i in zip(ps,mask) if i)
        c = m//a
        u = (s-b)*pow(J,-1,a)%a if a>1 else 0
        v = (t-b)*pow(J,-1,c)%c if c>1 else 0
        r = u+a*((v-u)*pow(a,-1,c)%c) if c>1 else u
        yield a,r%m

def tally(m,r):
    return (hi-r)//m-(lo-1-r)//m

def ramanujan_check(m,r):
    ps = factors(m)
    z = 0
    for mask in product((0,1),repeat=len(ps)):
        rr = [p for p,i in zip(ps,mask) if i]
        if rr:
            z += sum(prod(p-1 if (k-r)%p==0 else -1 for p in rr)
                     for k in range(lo,hi+1))
    assert F(z,m) == tally(m,r)-F(N,m)

Z = 48
D = [d for d in range(1,Z+1) if good_sqfree(d)]
v = {d:prod(F(2,p-2) for p in factors(d)) for d in D}
V = sum(v.values())
lam = {}
for d in D:
    ps = factors(d)
    lam[d] = (-1)**len(ps)*prod(F(p,p-2) for p in ps)*sum(
        v[e] for e in D if d*e<=Z and gcd(d,e)==1)/V
assert lam[1] == 1 and all(abs(x)<=1 for x in lam.values())

W = {}
for d,e in product(D,D):
    m = lcm(d,e)
    W[m] = W.get(m,F(0))+lam[d]*lam[e]
main = sum(w*F(N*2**len(factors(m)),m) for m,w in W.items())
rem = F(0)
for m,w in W.items():
    for _,r in roots(m):
        ramanujan_check(m,r)
        rem += w*(tally(m,r)-F(N,m))
actual = sum(sum(lam[d] for d in D if (n-s)*(n-t)%d==0)**2
             for n in pts)
assert main == N/V and actual == main+rem
print("full square, main, remainder",actual,main,rem)

p = 1399
for q,want in ((479,F(670109,670121)),(487,F(-12,681313))):
    m = p*q
    assert m > 2*X and max(p,q)<=1400 and good_sqfree(m)
    rr = list(roots(m))
    counts = [tally(m,r) for _,r in rr]
    for a,r in rr:
        ramanujan_check(m,r)
        if a in (1,m):
            assert tally(m,r) == 0
    err = F(sum(counts))-F(4*N,m)
    assert err == want
    print("high lcm, counts, error",m,counts,err)
