from fractions import Fraction as F
from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K0 = 25859105731076839927819374146445040060444990249
A = 33665694685487356344749343792513579451091467669
primes = [
    83,17923,11,19,2243,439,11,71,79,839,131,31,
    3011,11,1447,271,1543,11,379,419,2083,2203,19,151,
    11,739,4007,2179,11,1879,991,547,19,2011,463,4243,
    1187,1459,1423,11,1747,2539,31,107,1451,479,11,107,
]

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

def gate(j, k, q):
    z = power(2*(R+M*k), q)[1]
    return ((10*j-4)*z*z+j*j+j-1) % q

bans = {}
assert 0 < K0 < A and len(primes) == 48
for j,p in enumerate(primes, 1):
    assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
    assert power(4*M*A,p) == (1,0)
    c,w = gate(j,K0,p*p), gate(j,K0+A,p*p)
    assert c and c%p == w%p == 0
    slope = ((w-c)//p) % p
    if slope:
        assert p not in bans and A%p
        bans[p] = (-(c//p)*pow(slope,-1,p)) % p
assert len(bans) == 22 and all(bans.values())

q = 4259**2
assert power(M,q) == (1,0)
z = power(2*R,q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

m0 = R+M*K0
assert R > 10**100 and m0 > 10**147*4*10**13*3*len(str(m0))
assert 5*49-2 == 3*9**2 and 20*49-8 == 972
assert 2*(49**2+49-1) == 4898

# Verify the upper bounds on log(4) and the special unit by
# positive Taylor sums for exp(1.387) and exp(1.4).
from math import factorial
def exp_lower(t):
    return sum(t**i/F(factorial(i)) for i in range(12))
assert exp_lower(F(1387,1000)) > 4
assert exp_lower(F(7,5)) > 2+F(1733,1000)
assert F(1733,1000)**2 > 3
coef = F(7,5)*30**6*3**4*F(1733,1000)*16*(1+F(1387,1000))
assert coef*12*38*F(103,100) < 26*10**14
assert coef*3*38*F(103,100) < 65*10**13
print("48 valuations at the minimum, 22 bans, minimum m digits:", len(str(m0)))
