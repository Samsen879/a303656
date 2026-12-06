from fractions import Fraction
from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 19059321475261936011424447850491342103772576551277721903480072872874955270941495614096873862985384048324350762802
T = 6192353070793181189928967510086883671371208793715523321497666744059419239241382467842698496838640840677702335167894143287983

def power(n, q):
    def mul(a, b):
        x,y = a
        z,w = b
        return (x*z+250*y*w)%q, (x*w+y*z)%q
    a,b = (1,0), (39480499,2496966)
    while n:
        if n & 1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

def z_at(u, q):
    return power(2*(R+M*(K+T*u)), q)[1]

def raw(u, q):
    z = z_at(u,q)
    return (500*z**4+180*z*z+25)%q

primes = [
    83,17923,11,19,2243,439,11,71,79,839,131,31,
    3011,11,1447,271,1543,11,379,419,2083,2203,19,151,
    11,739,4007,2179,11,1879,991,547,19,2011,463,4243,
    1187,1459,1423,11,1747,2539,31,107,1451,479,11,107,
]
assert len(primes) == 48
for j,p in enumerate(primes,1):
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    q = p*p
    z = z_at(0,q)
    v = ((10*j-4)*z*z+j*j+j-1)%q
    assert v and v%p == 0 and power(4*M*T,q) == (1,0)

p,L = 3547,197
q = p*p
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert all(L%d for d in range(2,isqrt(L)+1))
assert power(4*M*T,p) != (1,0)
assert power(4*M*T*L,q) == (1,5604260)
assert power(4*M*T*L*p,q) == (1,0)
assert [r for r in range(L) if raw(r,p) == 0] == [88,166]
for r,c,b,lift in [(88,1384,3118,243), (166,1425,429,716)]:
    assert raw(r,q) == p*c and raw(r+L,q) == p*((c+b)%p)
    assert raw(r+L*lift,q) == 0
    assert (50*z_at(r,p)**2+9+2*536)%p == 0
assert (536**2+11)%p == 0

def sq(a,b):
    return a*a-3*b*b, 2*a*b+b*b
assert tuple(map(sum,zip(sq(42,5),sq(21,-21)))) == (807,4)
assert 219**2+288**2 == 500*4**4+180*4**2+25

q = 4259**2
z = power(2*R,q)[1]
assert power(M,q) == (1,0)
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

print("48 retained; raw +25 veto density", Fraction(2*(p-1),L*p))
