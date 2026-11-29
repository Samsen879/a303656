from fractions import Fraction as F
from math import isqrt

def t(z):
    return 500*z**4 + 180*z*z

def add(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and (y+v) % p == 0:
        return None
    n, d = (v-y, u-x) if x != u else (3*x*x-30*x+50, 2*y)
    slope = n*pow(d, -1, p) % p
    h = (slope*slope+15-x-u) % p
    return h, (slope*(x-h)-y) % p

def mul(n, P, p):
    Q = None
    while n:
        if n & 1:
            Q = add(Q, P, p)
        P = add(P, P, p)
        n //= 2
    return Q

def count(p):
    count_from_character = {0:1, 1:2, p-1:0}
    return 1 + sum(count_from_character[pow(x*(x-5)*(x-10),(p-1)//2,p)]
                   for x in range(p))

def residue(a, m):
    a = F(a)
    return a.numerator*pow(a.denominator,-1,m) % m

def roots(a, p):
    return [r for r in range(p) if (r*r-a) % p == 0]

def lift(a, r, p):
    assert (r*r-a) % p == 0 and r % p
    return (r-p*((r*r-a)//p)*pow(2*r,-1,p)) % (p*p)

p = 4259
q = p*p
assert all(p%d for d in range(2,isqrt(p)+1)) and p%4 == 3
assert [count(l) for l in (7,11,p)] == [8,12,4260]
assert {a*a % 5 for a in range(5)} == {0,1,4}
assert 25**2 == 5**3+100*5
P = (1,6)
assert mul(4,P,11) == (3,8)
assert mul(710,P,p) is None
assert [mul(n,P,p) for n in (355,142,10)] == [(5,0),(4057,4091),(2853,3115)]
assert mul(1420,P,p) is None

seen = [(z,t(z)%7) for z in range(7)
        if roots(1+125*z*z,7) and roots(1+250*z*z,7)]
assert seen == [(0,0),(2,5),(5,5)]

x,y = F(2401,144), F(-62279,1728)
s = x/y
Z = 2*s/(5*(1-5*s*s))
A = (1+5*s*s)/(1-5*s*s)
B = ((2*x-15)*s*s-1)/(1-5*s*s)
assert (Z,A,B) == (F(1494696,566395),F(-3344161,113279),F(-4728001,113279))
assert A*A == 1+125*Z*Z and B*B == 1+250*Z*Z
assert residue(Z,49) == residue(t(Z),49) == 0
assert residue(2*t(Z)+73,p) == 1020

vs = [v for v in range(p) if (1000*v*v+360*v+73) % p == 0]
assert vs == [933,3496] and not roots(933,p)
assert roots(3496,p) == [1505,2754]
points = {}
for z in roots(3496,p):
    for a in roots(1+125*z*z,p):
        s = 5*z*pow(a+1,-1,p) % p
        for b in roots(1+250*z*z,p):
            v = b*(1-5*s*s) % p
            x = ((v+1)*pow(2*s*s,-1,p)+15*pow(2,-1,p)) % p
            y = x*pow(s,-1,p) % p
            assert (y*y-x*(x-5)*(x-10)) % p == 0
            points[x,y] = mul(1420,(x,y),p)
assert len(points) == 8 and set(points.values()) == {(21,1562),(21,2697)}
assert mul(3,(21,1562),p) is None
assert [(x,y,points[x,y]) for x,y in sorted(points) if y in (497,1202,673,4221)] == [
    (746,1202,(21,2697)),(1336,497,(21,1562)),
    (2965,4221,(21,1562)),(3864,673,(21,2697))]
z = 9824008
assert (2*t(z)+73) % q == 4017*p
assert (lift(1+125*z*z,1736,p),lift(1+250*z*z,149,p)) == (10772747,10085461)
assert z+43*q == 789804491 and (z+43*q)%49 == 0

def power(unit,d,n,m):
    def product(P,Q):
        a,b = P
        c,e = Q
        return (a*c+d*b*e)%m,(a*e+b*c)%m
    R = (1,0)
    while n:
        if n & 1:
            R = product(R,unit)
        unit = product(unit,unit)
        n //= 2
    return R

RA = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
MA = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
RF = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
MF = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
for m in [49,q]:
    assert power((9,4),5,MA,m) == power((39480499,2496966),250,MF,m) == (1,0)
    za = power((9,4),5,RA,m)[1]*pow(5,-1,m)%m
    yf,wf = power((39480499,2496966),250,RF,m)
    zf = 2*yf*wf % m
    if m == q:
        assert za == zf == z
    else:
        assert (t(za)%49,t(zf)%49) == (8,0)

print("groups mod 7, 11, 4259: 8, 12, 4260")
print("mod 7 allowed (Z,t):",seen)
print("rational frozen mod-49 control:", Z, A, B)
print("eight e=73 points map to:",sorted(set(points.values())))
print("both literal e=73 residues:",4017*p)
