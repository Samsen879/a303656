from math import gcd, isqrt, prod
from fractions import Fraction

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def mul(a,b,q):
    x,y = a
    z,w = b
    return (x*z+250*y*w) % q, (x*w+y*z) % q

def pw(n,q):
    a,b = (1,0),beta
    while n:
        if n & 1:
            a = mul(a,b,q)
        b = mul(b,b,q)
        n //= 2
    return a

def N(k,q):
    z = pw(2*(R+M*k),q)[1]
    return (6*z*z+1) % q

data = (
    (83,41,[(16,66,0,None),(18,57,0,None)]),
    (198851,73,[(53,143381,114030,1882869)]),
    (160019,127,[(38,156121,71555,18197487),
                 (52,65208,88464,8694599)]),
    (1783,223,[(110,371,1573,252323),(119,1685,210,291803)]),
)
moduli = []
survive = Fraction(1)
for p,L,rows in data:
    assert p % 4 == 3 and all(p % d for d in range(2,isqrt(p)+1))
    assert all(L % d for d in range(2,isqrt(L)+1))
    assert pw(4*M,p) != (1,0) and pw(4*M*L,p) == (1,0)
    assert [k for k in range(L) if N(k,p) == 0] == [
        r for r,_,_,_ in rows]
    assert N(0,p) != 0
    for r,C,B,lift in rows:
        assert N(r,p*p) == p*C
        assert (N(r+L,p*p)-N(r,p*p))//p % p == B
        if B:
            assert lift == r+L*(-C*pow(B,-1,p) % p)
            assert N(lift,p*p) == 0
        else:
            assert C and lift is None
    if p == 83:
        assert pw(4*M*L,p*p) == (1,0)
        survive *= 1-Fraction(len(rows),L)
        moduli.append(L)
    else:
        assert all(B for _,_,B,_ in rows)
        survive *= 1-Fraction(len(rows)*p,L*(p+1))
        moduli.append(L*p)

assert all(gcd(a,b) == 1 for i,a in enumerate(moduli) for b in moduli[:i])
assert 1-survive == Fraction(2551853766388451,30070462943783904)
assert prod(L for _,L,_ in data) == 84764753

q = 4259**2
assert pw(M,q) == (1,0)
z = pw(2*R,q)[1]
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017
print('four-prime exact odd-valuation density and untouched progression verified')
