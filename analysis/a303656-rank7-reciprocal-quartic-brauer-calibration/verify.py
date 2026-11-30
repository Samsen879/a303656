from fractions import Fraction as Q
from math import gcd, isqrt

def vu(x, p):
    n, d = x.numerator, x.denominator
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    while d % p == 0:
        d //= p
        e -= 1
    q = 8 if p == 2 else p
    return e, n * pow(d, -1, q) % q

def hilbert(d, h, p):
    m, a = vu(Q(d), p)
    n, b = vu(Q(h), p)
    if p == 2:
        e = ((a-1)//2)*((b-1)//2) + m*((b*b-1)//8) + n*((a*a-1)//8)
    else:
        e = m*n*((p-1)//2)
        e += n*(pow(a,(p-1)//2,p) != 1) + m*(pow(b,(p-1)//2,p) != 1)
    return (-1)**(e%2)

# Strict negative control and its small local lifts.
assert 113 == 7**2 + 8**2 and 25-4*113 == -7*61
for p in (7,61,109,113):
    assert all(p%d for d in range(2,isqrt(p)+1))
for q,Y,B in [(8,0,1),(3,1,1),(5,1,1)]:
    assert ((Y*Y+5)**2-452-109*B*B)%q == 0
assert all(hilbert(763,h,2) == -1 for h in (3,7,12,28))
assert [hilbert(763,35,7), hilbert(763,34,109),
        hilbert(763,26,109)] == [1,1,1]

# Rational positive control.
Y,B = Q(19,5),Q(132,25)
assert 29*B*B == (Y*Y+17)**2-180
assert Y*Y+47 == Q(1536,25) and 45 == 3**2+6**2
assert all(hilbert(145,Y*Y+47,p) == 1 for p in (2,3,5,29))

# Literal obstruction to using this single Brauer class.
C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
assert r == 0 and gcd(C,15*M) == 1 and M < C-225
assert gcd(M,2*u*(u*u-1)) == 1
i = pow(2,(M-1)//4,M)
assert (i*i+1)%M == 0
assert [pow(2*(s+15)%M,(M-1)//2,M) for s in (u,-u)] == [1,M-1]
print("negative control: (-1,+1,+1); positive: all +1; literal M: (+1,-1)")
