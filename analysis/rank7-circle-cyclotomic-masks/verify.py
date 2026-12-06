from fractions import Fraction as Q
from math import comb

r, T = 3**20, 5**5
A = 3**540 - 3**113 + 7986363
C, rem = divmod(T**54-T**40+A, 441*39929)
assert rem == 0 and C.bit_length() == 832

# Rouché certificate after Y = gamma*(1+z), on
# |z - gamma**(-7)/27| = r**(-14).
assert abs(A-r**27)*100 < r**13
eps = Q(1,r**7)
assert Q(1,27)+eps < Q(1,20)
assert (sum(comb(27,k)*(eps/20)**k for k in range(2,28))
        +eps*sum(comb(20,k)*(eps/20)**k for k in range(1,21))
        +eps**2/100 < 27*eps**2)

# Isolate 2*cos(2*pi/27), the largest root of this polynomial.
def poly(x):
    y = x**3-3*x
    return y**3-3*y+1

lo, hi = Q(19,10), Q(2)
assert poly(lo) < 0 < poly(hi)
for _ in range(100):
    x = (lo+hi)/2
    if poly(x) < 0:
        lo = x
    else:
        hi = x
x = (lo+hi)/2
c = [Q(2),x]
for _ in range(2,14):
    c.append(x*c[-1]-c[-2])
# The k-th cosine polynomial has derivative <= k**2 on [-2,2].
err = 27*r*13**2*(hi-lo)
sums = [Q(0)]
for v in c[1:]:
    sums += [t-r*v for t in sums]

masks = [0]
for a in range(1,5):
    m = sum(1 << (j-1) for j in range(1,14) if j%9 in (a,9-a))
    masks += [s|m for s in masks]
masks += [s|256 for s in masks]  # conjugate pair {9,18}
rational = set(masks)
assert len(rational) == 32
for m,value in enumerate(sums):
    if m in rational:
        assert abs(value-(r if m&256 else 0)) < err
    else:
        for b in range(1,32,2):
            t = b*b*value
            assert abs(t-round(t)) > Q(1,2**17)+b*b*err

U, Lam = 2**111, T*T*r
assert 2**112-T*T > U > 2*Lam**2
assert (54*r)**2 < U and T*T < r
assert 27*(Q(4*Lam,U)+Q(31**2,r**6)) < Q(1,2**17)
B, L = Q(10001,10000)*r, Q(101,100)
assert r+Q(1,r**6) < B
assert (B/r)*U/(U-B)/(1-4*T*T*B/(U-B)**2) < L
assert 1+B/U+L*Lam/U**2 < L and L**27 < 2
assert B+L*Lam/U < 2*r and 4*r < U

# Small-root coefficients are bounded by 2**j*T**2/u**j.
# First term below is the raw root remainder, second is the
# unperturbed trace tail, third is the small-root perturbation.
p, q = Q(2*r,U), Q(4*r,U)
first = Q(1,27**3*r**6)
errors = (Q(27,r**13) + 27*T*T*p**3/(1-p)
          + Q(27*T*T,r**7)*q/(1-q)**2)
assert errors < first/4
print("32 masks; odd denominators through 31; cutoff 2^56*b^3")
