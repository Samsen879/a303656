"""Standard-library independent whole-orbit residues and exact small controls."""
from ast import literal_eval, parse, Assign, Name
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path

source = Path("sources/1436/verify.py").read_text()
constants = {}
for node in parse(source).body:
    if isinstance(node, Assign) and isinstance(node.targets[0], Name):
        name = node.targets[0].id
        if name in {"R", "M", "K", "T"}:
            constants[name] = literal_eval(node.value)
R, M, K, T = (constants[name] for name in ("R", "M", "K", "T"))

def pell(exponent, modulus):
    # Independent matrix recurrence for multiplication by the Pell unit.
    def multiply(a, b):
        return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) % modulus
                     for i in range(2) for j in range(2))
    step = (39480499, 250*2496966, 2496966, 39480499)
    acc = (1, 0, 0, 1)
    for digit in bin(exponent)[2:]:
        acc = multiply(acc, acc)
        if digit == "1":
            acc = multiply(acc, step)
    return acc[0], acc[2]

def gate(z, d):
    return d*(200*z*z+36+11*d)-16

def local(z, d):
    f = gate(z,d)
    assert d % 40 == 2 and f % 100 == 0
    return tuple((f//100) % modulus for modulus in (8,5,11,29))

assert 39480499**2-250*2496966**2 == 1
assert pell(2*M*T, 60) == (1,0) and pell(2*(R+M*K),60)[1] == 48
prime_sq = 4259**2
assert pell(M,prime_sq) == (1,0)
z = pell(2*R,prime_sq)[1]
assert (1000*z**4+360*z*z+73)%prime_sq == 4259*4017
assert (1000*z**4+360*z*z+73)%prime_sq == 17108403

m2, t = 8621932000, 6757
assert pell(10*M*T,m2) == (1,0)
r = pell(2*(R+M*K),m2)[1]
assert r == 6824823808 and r % 29 == 0 and (m2//29) % (2*t) == 0
x, y = (30*r+7*t)//29, (70*r-3*t)//29
assert 29*x == 30*r+7*t and 29*y == 70*r-3*t
assert x % 2 == y % 2 == 1 and gcd(x,y) == 1 and 7*x-3*y == 2*t
d = x*x+y*y
assert 29*d-200*r*r == 2*t*t == 91314098
assert m2 % 1276000 == 0 and local(r,d) == (1,1,9,1)
# Under r -> r+m2*n, x,y are fixed mod 2t and d is fixed mod m2.
assert (400*r) % 29 == 0 and (200*m2) % 29 == 0
assert R > 2000000 and R*R > 9000000*(1+2*t*t)**3
assert 1160*(Q(19,3)*1012+1) < 9000000  # 2*sqrt(10) < 19/3
assert 220*31**2-6552*31-2180 == 6128 and 440*31-6552 > 0
print("1578 matrix periods, whole-orbit residue and gcd, 91314098 offset, e73 and strict bounds")

def ceiling(f):
    return -(-f.numerator//f.denominator)

def intervals(z):
    for q in range(1,z//20+1):
        for p in range(4*q,5*q+1):
            if gcd(p,q)==1:
                center = Q((200*z*z+36)*q*q,p*p-11*q*q)
                reach = Q(z,q)
                yield center-reach, center+reach

for z in (80,999,1000,1001):
    rows = sorted(intervals(z))
    assert rows and all(a[1] < b[0] for a,b in zip(rows,rows[1:]))
    n = 0
    for left,right in rows:
        lo, hi = ceiling((left-2)/40), ((right-2)/40).__floor__()
        assert lo <= hi
        for k in range(lo,hi+1):
            f = gate(z,40*k+2)
            assert isqrt(f)**2 != f
            n += 1
    if z == 1000:
        # Published 1494 comes from q >= 2, while endpoints q=1 are allowed by theorem.
        assert n == 1594
    print("1582 exact interval census with q=1 endpoints",z,len(rows),n)

m, z0 = 1276000, 775808
x0, y0 = 56191, 551941
assert pell(10*M*T,m) == (1,0) and pell(2*(R+M*K),m)[1] == z0
assert gcd(gcd(x0,y0),m) == 1 and local(z0,x0*x0+y0*y0) == (1,1,9,1)
assert 100*8*5*11*29 == m
assert 2+14*m < 2**25 and m < 2**21
# (Z**(1/4)/2**35)-1 > 2**131073*Z**(1/8) at threshold and thereafter.
assert 2000000//8-36 > 131073

# Finite residue control at a manageable height. The protected orbit is certified by periods.
z = z0 + m*2**110
for p,q in ((4,1),(5,1),(9,2),(13,3),(23,5),(43,10)):
    center = Q((200*z*z+36)*q*q,p*p-11*q*q)
    reach = Q(z,q)
    before = center-reach
    limit = isqrt(before.numerator//before.denominator)
    x = limit-(limit-x0)%m
    ylow2 = center-x*x
    assert 0 < ylow2 <= (1+14*m)*z
    bound = isqrt(ceiling(ylow2)-1)+1
    first = bound+(y0-bound)%m
    y = next(v for v in range(first,first+500*m,m) if gcd(x,v)==1)
    d = x*x+y*y
    assert center <= d <= center+reach
    assert local(z,d) == (1,1,9,1) and isqrt(gate(z,d))**2 != gate(z,d)
print("1582 six residue-class primitive rounding controls and uniform threshold")

u,a,x0 = 9611,81,6798
V = 10  # floor(floor(U**(1/3))/2)
assert 20**3 <= u <22**3 and V==10
controls = set()
for x in range(x0-V,x0+V+1):
    y2=u*u-a-x*x
    y=isqrt(y2)
    if y*y==y2:
        controls.add((x,y))
assert controls == {(6798,6794),(6794,6798)}
assert {x+y for x,y in controls} == {13592}
print("1580 direct two-intersection sharp control")
