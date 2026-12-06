from array import array
from fractions import Fraction as F
from math import isqrt, lcm

D, N = 10**24, 2**24
Z, W = 2**60, 2**48
p = 1152921504606843299
h = (p-1)//2
u, v = 1440276711961887148, 109237978373232374
U = (594*2**62//1000-2)//2
V = (396*2**62//1000-1)//18

def cd(a,b):
    return -(-a//b)

def ticks(x):
    return cd(D*x.numerator,x.denominator)

def sr(x):
    return F(isqrt(x.numerator*D*D//x.denominator)+1,D)

def eta(P,U,V,n3,n5,d3,d5):
    # Upper bound for p*||Pi_prim Delta||^2 / k.
    mixed = sr(F(45*42,U*V))*sr(sr(d3*d5))
    return P*P*(mixed+sr(d5)/n3+sr(d3)/n5)**2

hi = eta(Z,U,V,W*(2**16+1),W*(61440+1),F(1,U),F(1,V))
assert ticks(hi) == 48608412712

spf = array("I",range(N+1))
for r in range(2,isqrt(N)+1):
    if spf[r] == r:
        for q in range(r*r,N+1,r):
            if spf[q] == q:
                spf[q] = r

def order(base,q):
    n = k = (q-1)//2
    assert pow(base,k,q) == 1
    while n > 1:
        r = spf[n]
        while n % r == 0:
            n //= r
        while k % r == 0 and pow(base,k//r,q) == 1:
            k //= r
    return k

cnt = bcnt = mass = band = 0
pairs = []
H = 2**32
for q in range(35803,N,4):
    if spf[q] != q:
        continue
    a = order(9,q)
    if a <= 2**16 and q > H//35803:
        continue
    b = order(5**18,q)
    w = cd(D*q*q,(q-1)**2)
    if q <= H//35803:
        pairs.append((q,a,b,w))
    if a <= 2**16 or b <= 61440:
        continue
    cnt += 1
    mass += w
    if 2**21 < q <= 2**22 and a >= 2**19 and b >= 2**17:
        n3,n5 = h*a,h*b
        assert n3 > u and n5 > v
        assert h % a != 0 and h % b != 0
        bcnt += 1
        band += ticks(eta(p,u,v,n3,n5,F(1,u)-F(1,n3),
                          F(1,v)-F(1,n5))*F(q*q,(q-1)**2))

assert (cnt,bcnt,band) == (502000,52494,2113204309140394)
single = ticks(hi*F(mass,D))
assert single == 24401435809777028

pcnt = pmass = 0
for i,(q,a,b,w) in enumerate(pairs):
    if q*q > H:
        break
    for j in range(i+1,len(pairs)):
        r,c,e,z = pairs[j]
        if q*r > H:
            break
        if lcm(a,c) <= 2**16 or lcm(b,e) <= 61440:
            continue
        pcnt += 1
        pmass += w*z
pair = ticks(hi*F(pmass,D*D))
assert (pcnt,pair) == (2274915,110588325840801657)
assert 5026010435271998170+single+pair == 5161000196922576855
