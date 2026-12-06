from fractions import Fraction as F
from math import factorial

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p = 79

# Strict rational calibration of the Matveev prefactor and height bounds.
assert sum(F(7,10)**j/factorial(j) for j in range(4)) > 2
assert F(174,100)**2 > 3
pref = F(14,10)*30**6*81*F(174,100)*16*F(12,5)
assert pref < 6*10**12
assert 6*10**12*150*13 < 3*10**16
assert (48*10**16)**2 < 3*10**35
assert p**2899*10**36*(3*2781)**6 < 10**5562
assert 10**36*(3*2781)**6 < 10**2781
assert M > 10**116
assert p**2900 > p*p*(15*2900)**6
assert p*(20*10**30)**3 < 10**98

def power(e,n):
    def mul(a,b):
        x,y = a
        u,v = b
        return ((x*u+250*y*v)%n,(x*v+y*u)%n)
    a,b = (1,0),(39480499,2496966)
    while e:
        if e&1:
            a = mul(a,b)
        e //= 2
        b = mul(b,b)
    return a

# Genuine old prefix, checked directly without a lifting search.
K = 22850469622779131166022782986
Q = p**16
assert 0 <= K < p**15
Z = power(2*(R+M*K),Q)[1]
assert (1+30*(Z*pow(3,-1,Q))**2)%Q == 0

# Synthetic control with that same prefix and h=330 mod 1980.
r = [659]
for _ in range(3):
    r.append(4*r[-1]+1983)
partial = K
for a,b in zip(r,r[1:]):
    partial += p**a
    assert p**a <= partial < p**(a+1)
    assert b%3960 == 659 and ((b+1)//2)%1980 == 330
    assert (b+1)//2 == 2*a+992
assert p**990 > (R+M)**2

n,E = 4259**2,1209556
assert R%E == 40 and M%E == 0 and power(E,n) == (1,0)
Z = power(80,n)[1]
assert (2*(500*Z**4+180*Z**2)+73)%n == 4259*4017
print("PASS: rational height constants, depth gaps, old prefix, e=73")
