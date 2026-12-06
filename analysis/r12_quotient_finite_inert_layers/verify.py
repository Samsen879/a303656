from collections import defaultdict
from fractions import Fraction as F
from math import isqrt, prod

theta = F(571, 250)
L = 1 + sum(1/(j*(2*j-1)*theta**j) for j in range(2, 9)) + 1/(840*theta**4)

def atan_inv(d, N):
    return sum(F((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(N))

pi_hi = F(355, 113)
assert 16*atan_inv(5, 7)-4*atan_inv(239, 2) < pi_hi
assert 4*theta*L**2 > pi_hi**2 * F(100003,100000)**2
print("squared gap at 10^9", int(10**9*(4*theta*L**2/pi_hi**2-1)))

def primes(a, b):
    return [p for p in range(a+1, b+1) if p%4 == 3
            and all(p%d for d in range(2, isqrt(p)+1))]

X, D, E, R = 2**16, 32, 4096, 31
P = primes(1, R)
S = {}
for d in range(1, R+1):
    ps = tuple(p for p in P if d%p == 0)
    if prod(ps) == d:
        S[d] = ps
w = {d:F(1,prod(p-1 for p in ps)) for d,ps in S.items()}
V = sum(w.values())
lam = {d:(-1)**len(ps)*d*w[d]*sum(w[m] for m in S
       if d*m <= R and not set(ps).intersection(S[m]))/V
       for d,ps in S.items()}

def amplitude(k):
    a = sum(c for d,c in lam.items() if k%d == 0)
    b = sum(w[d]*prod(1-p for p in ps if k%p == 0)
            for d,ps in S.items())/V
    assert a == b
    return a

ds, es = primes(D,2*D), primes(E,2*E)
for h in (3**2-3, 7**2-7):
    layers = defaultdict(F)
    for e in es:
        for k in range((X+h)//e+1, (2*X+h)//e+1):
            ps = [p for p in P if k%p == 0]
            j = -1 if any(k%(p*p) == 0 for p in ps) else len(ps)
            layers[j] += amplitude(k)**2*sum((k*e-h)%d == 0 for d in ds)
    crt = 0
    for d in ds:
        for e in es:
            assert d*e > X and e > R
            z = d*(-h*pow(d,-1,e)%e)
            n = z+((X-z)//(d*e)+1)*d*e
            if n <= 2*X:
                assert amplitude(n+h) == amplitude((n+h)//e)
                crt += amplitude(n+h)**2
    assert sum(layers.values()) == crt and layers[2] > 0
    print(h, layers[2], crt)

assert F(571,250)*F(1,10)<F(3,10)
assert 1+sum(F(-1,j*2**j) for j in range(2,9))-F(1,120*2**4)>0
print("positive derivative lower control for all theta >= 2")
