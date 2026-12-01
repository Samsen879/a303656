#!/usr/bin/env python3
"""Independent standard-library replay of the frozen H91 gates and power-pullback certificate."""
from fractions import Fraction
from math import isqrt

# Literal decimal data from h91_crossphase.py (SHA-256 in the accompanying note).
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
GAMMA = (39480499, 2496966)
assert GAMMA[0] ** 2 - 250 * GAMMA[1] ** 2 == 1
assert E % 128 == S % 128 == 64

def pell(n, modulus):
    # Multiplication in the quotient by s^2-250.
    def mul(a, b):
        x,z = a
        y,w = b
        return (x*y + 250*z*w) % modulus, (x*w + z*y) % modulus
    a,b = (1,0),GAMMA
    while n:
        if n & 1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

def N(z):
    return 500*z**4 + 180*z*z

def positive_coordinates(u,y):
    z = 2*u*y
    a = -60*u*u + (9+16*y)/25
    b = 80*u*u + (-12+12*y)/25
    c,d = 200*u*u+2, -100*u*u+3
    return {
        0:(20*z*z-6*z,10*z*z+12*z),
        1:(20000*u**4+280*u*u,10000*u**4-360*u*u-1),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        13:(a*c-b*d,a*d+b*c),
        16:(1400*u**3*y-40*u*u-4,200*u**3*y+20*u*y+280*u*u),
        17:(20*z*z+4,10*z*z+1),
        18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),
        29:(20*z*z+2,10*z*z+5),
    }

# Each norm difference has total degree <= 8 in (u,y). In the conic
# parameter t, multiplication by (1-250*t*t)^8 gives degree <= 16.
# Thus the 17 exact evaluations prove the identities, not a sample conjecture.
for t in range(17):
    den = 1-250*t*t
    assert den
    u,y = Fraction(2*t,den), Fraction(1+250*t*t,den)
    z = 2*u*y
    positives = positive_coordinates(u,y)
    assert all(a*a+b*b == N(z)+j for j,(a,b) in positives.items())
assert E%2 == S%2 == 0
assert pell(E//2,25)[0] == pell(S//2,25)[0] == 1
# Products preserve y=1 mod 25 since 25 divides 250. Thus the two /25
# terms in positive_coordinates are integral on every frozen parameter.

negative_offsets = {24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44}
gates = {(1,j) for j in negative_offsets} | {(2,j) for j in range(-31,90,4)}
rows = [
    (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
    (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
    (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
    (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
]

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def val(a,p):
    assert a
    k = 0
    while a%p == 0:
        a //= p
        k += 1
    return k

covered = set()
for c,d,p in rows:
    assert prime(p) and p%4 == 3
    assert (c,d) in gates and (c,d) not in covered
    m = p*p
    assert pell(S,m) == (1,0)
    value = (c*N(pell(E,m)[1])+d)%m
    assert value and value%p == 0
    if (c,d) == (2,73):
        assert value == 4259*4017
    covered.add((c,d))
small = (3,7,11,19,23,31)
assert all(prime(p) and p%4 == 3 for p in small)
for p in small:
    assert pell(E//2,p*p) == pell(S//2,p*p) == (1,0)
assert pell(E,4)[1] == pell(S,4)[1] == 0
# On the orbit N is divisible by 64, and by p^4 for each p in small.
for c,d in gates-covered:
    k = val(d,2)
    assert (k+2 <= 6 and (d//2**k)%4 == 3) or any(
        val(d,p) in (1,3) for p in small
    )
assert len(positives) == 9 and len(gates) == 47
assert (2,73) in covered
print("PASS original nine integer identities, 47 negative gates, exact e=73")

def square_q(x):
    x = Fraction(x)
    return x >= 0 and isqrt(x.numerator)**2 == x.numerator and isqrt(x.denominator)**2 == x.denominator

def rational_square_in_G(x):
    # G=Q(sqrt(10),i), with quadratic subfields of square classes 10,-1,-10.
    return any(square_q(x*d) for d in (1,10,-1,-10))

open_offsets = set(range(45))-set(positives)-negative_offsets
assert len(open_offsets) == 20 and 25 in open_offsets
algebraic_special = {2,8,9,20}
for j in open_offsets-algebraic_special:
    d,a,b = 81-5*j, 5*j, 125*j-89
    assert not any(rational_square_in_G(z) for z in (d,a,b,a*b))

# At 2 and 8, only the norm test for v-2 fails directly. The two possible
# squared constant coefficients of a square root are -90 +/- m sqrt(10).
for j,m in ((2,10),(8,20)):
    d,a,b = 81-5*j,5*j,125*j-89
    assert rational_square_in_G(a)
    assert not any(rational_square_in_G(z) for z in (d,b,a*b))
    assert (2*m)**2*10 == 2000*j
    assert 90**2-10*m*m == 100*d and not square_q(100*d)

# At j=9 the real branch v=-58 is enough.
assert 81-5*9 == 36
assert all(not rational_square_in_G(z) for z in (-56,-60,3360))
# At j=20 use tau=sqrt(10)+sqrt(-190) and T^2-tau*T-1.
assert not rational_square_in_G(-190)
assert 200**2+4*(40-400)+16 == 38576
assert not rational_square_in_G(38576)
assert 196**2+16*10 == 38576 and not square_q(38576)

# Independent algebra check of 2000*T^4*(N(Z)+j) for the two selected forms.
# In T the cleared numerator has degree 8, so nine exact values suffice.
for t in range(1,10):
    z2 = (Fraction(t)-Fraction(1,t))**2/1000
    for j in open_offsets:
        assert 2000*t**4*(500*z2*z2+180*z2+j) == (
            t**8+356*t**6+(2000*j-714)*t**4+356*t*t+1
        )
# Degree-four factors are checked independently without a number-field library.
def mul_poly(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out
assert mul_poly([1,0,58,0,1],[1,0,298,0,1]) == [1,0,356,0,17286,0,356,0,1]
P = [1,0,198,0,1]
Q = [0,2,0,-2,0]
assert [a-10*b for a,b in zip(mul_poly(P,P),mul_poly(Q,Q))] == [
    1,0,356,0,39286,0,356,0,1
]
# Auxiliary true norm, and the published literal negative control. This
# distinguishes the function-field obstruction from pointwise claims.
assert 100*4**4+36*4*4+5 == 30**2+159**2
p = 1439
assert prime(p) and p%4 == 3
assert ((N(pell(E+205*S,p*p)[1])+25)*pow(5,-1,p*p))%(p*p) == 276*p
print("PASS 20 power-pullback certificates:", *sorted(open_offsets))

# Exact 2-isogeny descent. A primitive pair can be scaled to (u,1)
# or (1,v) with v a p-multiple; a fourth-power scale preserves squares.
def veto(A,B,d,p,k):
    modulus = p**k
    squares = {z*z%modulus for z in range(modulus)}
    assert B%d == 0
    def quartic(u,v):
        return (d*u**4+A*u*u*v*v+(B//d)*v**4)%modulus
    return all(quartic(u,1) not in squares for u in range(modulus)) and all(
        quartic(1,v) not in squares for v in range(0,modulus,p)
    )

A,B = 360,50000
A2,B2 = -2*A,A*A-4*B
assert (A2,B2) == (-720,-70400)
assert B == 2**4*5**5 and B2 == -2**8*5**2*11
assert 4*B-A*A > 0 and square_q(Fraction(B,5))
assert square_q(Fraction(B2,-11))
assert all(veto(A,B,d,2,4) for d in (2,10))
# Squarefree representatives up to multiplication by the known class -11.
assert all(veto(A2,B2,d,p,k) for d,p,k in [
    (-1,2,11),(2,5,3),(-2,5,3),(5,5,2),(-5,5,2),(10,2,8),(-10,2,8)
])
for p,order in ((3,4),(7,6),(13,14)):
    assert (16*B*B*(A*A-4*B))%p
    assert 1+sum((y*y-x*(x*x+A*x+B))%p == 0
                 for x in range(p) for y in range(p)) == order

def F25(t):
    return t**8+356*t**6+49286*t**4+356*t*t+1
assert F25(1) == F25(-1) == 50000 and not square_q(50000)
assert {F25(t)%32 for t in range(1,32,2)} == {16}
# The rational-shift argument uses the rank zero certificate above.
# These evals also check F25(a)/a^4 = z^4+360*z^2+50000, z=a-1/a.
for a in (Fraction(-2),Fraction(5,7),Fraction(3,2)):
    z = a-1/a
    assert F25(a)/a**4 == z**4+360*z*z+50000
print("PASS rank-zero and torsion certificate for all nonzero rational translations")
