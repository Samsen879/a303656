from fractions import Fraction
from math import gcd

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
a, f, M, b, v = 1200991, 11, 65016, 585144, 849117655890
p, q, w, vstar = 17, 37, 191, 48762
A = a*M
assert a % f == 0 and gcd(a,b) == 1
assert gcd(A*J,p*q) == 1 and (w*w+1) % (p*q) == 0
assert v % M == vstar and b % M == 0 and a % M == 30703

u, rem = divmod(J-b*v, a)
n = s+49*((u+a)**2+(v+b)**2)
assert rem == 0 and n-t == 49*((u-a)**2+(v-b)**2) > 0
assert (n%216,n%343,n%43) == (71,341,20)
assert (u+a-w*(v+b)) % p == 0
assert (b+a*w)%p != 0 and (b+a*w)%q == 0
assert (1-Fraction(1,p))/q == Fraction(16,629)  # removed passive term

i, k0, B, G = 6, 252415, -3, 1
Delta = f*M*i-k0*p
assert Delta == 1 and gcd(k0,f) == 1
assert (Delta-B-w*G) % p == 0
assert (Delta-B)**2+G**2 == p

# The fM-period lift sum contributes M; the remaining sum is c_f.
for offset, ramanujan in ((0, f-1), (1, -1)):
    coeff = [0]*f
    for r in range(1,f):
        coeff[(r*offset)%f] += 1
    coeff[0] -= ramanujan
    assert len(set(coeff)) == 1
    assert Fraction(M*ramanujan,A) == Fraction(ramanujan,a)
