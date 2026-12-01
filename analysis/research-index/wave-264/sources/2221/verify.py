from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt

W, a = 695533608, 644012603
s, t = 3**10+5**8, 3**12+5**8
delta = t-s
X, N, u, v = 77195976023056, 101595151532339, 44521297, 46714903
d, q, b = 43, 1035379, 345126
j = d*b
assert u == d*q and (N-s) % u == (N-t) % v == 0
assert N % W == a and X < N <= 2*X
assert gcd(u*v, W) == gcd(u, v) == 1
assert all(p % 4 == 3 and all(p % r for r in range(2, isqrt(p)+1))
           for p in (d, q, v))
assert X**550 < u**1000 <= X**551 and X**552 < v**1000 <= X**553
assert gcd(j, u) == d and q**1000 <= X**481
assert min(j, u-j)**1000 > X**340
r = W*j % u  # The projection modulus at this X is W.
assert X < 2**10000 and min(r, u-r)**1000 > X**300

def terms(p, n, A, B):
    modulus = p**n
    return Counter((A*pow(x,-1,modulus)+B*x) % modulus
                   for x in range(modulus) if x % p)

def zero_at_primitive_root(p, n, coeff):
    step = p**(n-1)
    # Divisibility by Phi_(p^n) is equivalent to constant coefficients
    # across the p lifts of each exponent modulo p^(n-1).
    return all(len({coeff[i+k*step] for k in range(p)}) == 1
               for i in range(step))

for n in (2, 3):
    p = 23
    multiplier = delta*pow(W,-1,p**n)
    assert zero_at_primitive_root(p,n,terms(p,n,multiplier,-p))
    difference = terms(p,n,p*multiplier,-p)
    for exponent, count in terms(p,n-1,multiplier,-1).items():
        difference[p*exponent] -= p*count
    assert not any(difference.values())

for beta in (F(551,1000), F(553,1000)):
    sigma, smooth = F(481,1000), F(1,2000)
    assert max(beta+sigma/2, (beta+3*sigma)/2)+smooth <= F(9985,10000)
print("native high j=14840418, reduced q=1035379, prime-power controls passed")
