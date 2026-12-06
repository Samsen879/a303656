from fractions import Fraction as F
from math import isqrt

X, D, E = 2**15, 2**5, 2**12
prime = bytearray(b"\1") * (4*X+1)
prime[0] = prime[1] = 0
for p in range(2, isqrt(4*X)+1):
    if prime[p]:
        prime[p*p::p] = b"\0" * ((4*X-p*p)//p+1)

def ps(a, b):
    return [p for p in range(a+1,b+1) if p%4 == 3 and prime[p]]

ds = ps(D, 2*D)

def verify(h, q, r, es):
    def sign(d, e):
        return (-1 if d == ds[0] else 1) * (1 if e <= es[len(es)//2] else -1)

    crt = signed = direct = direct_signed = 0
    for d in ds:
        for e in es:
            m = d*e
            assert m > X
            x = d*((-h)*pow(d,-1,e) % e)
            if q > 1:
                x += m*((r-x)*pow(m,-1,q) % q)
            m *= q
            hit = (2*X-x)//m - (X-x)//m
            assert hit in (0,1)
            assert h%d or hit == 0
            crt += hit
            signed += sign(d,e)*hit

    for e in es:
        for k in range((X+h)//e+1, (2*X+h)//e+1):
            n = k*e-h
            if n % q == r:
                for d in ds:
                    if n % d == 0:
                        direct += 1
                        direct_signed += sign(d,e)

    assert (crt,signed) == (direct,direct_signed)
    M = F(X,q)*sum(F(1,d) for d in ds)*sum(F(1,e) for e in es)
    return len(es), crt, signed, int(10**6*M)

cases = [(3,5,(1,0),(2,0)), (7,13,(1,0),(2,0)),
         (3,5,(6,1),(9,6)), (7,13,(3,3),(5,4))]
for A,B,lo,hi in cases:
    f = lambda cd: A**cd[0] + B**cd[1]
    h = f(hi)-f(lo)
    print("bulk", h, [d for d in ds if h%d == 0],
          verify(h,12,6,ps(E,2*E)))
    if h in (6,42):
        print("k=1", h, verify(h,1,0,ps(X+h,2*X+h)))

for h,Q,r in [(1,5,3),(2*X,15,12),(ds[-1]*2,8,1)]:
    print('uniform extra control',h,Q,r,verify(h,Q,r,ps(E,2*E)))
