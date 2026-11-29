from fractions import Fraction
from math import gcd, isqrt, lcm

# (c,h,p,r,L): m=r mod L forces v_p(c*t+h)=1.
rows = [
    (1,1,67,1492,2278),  # separates this family from the old Pell family
    (1,32,11,6,110),(1,34,31,120,992),(1,36,103,16,104),
    (1,37,107,7416,11342),(1,40,167,7203,13861),(1,41,19,86,95),
    (1,42,3,0,6),(2,-31,103,16,104),(2,-27,179,14058,31862),
    (2,-23,227,37404,51302),(2,-19,83,148,6806),(2,-15,3,0,6),
    (2,-11,199,9136,39800),(2,-7,7,8,56),(2,-3,3,0,6),
    (2,1,47,57,1081),(2,5,479,100932,114481),(2,9,59,2416,3422),
    (2,13,2467,1052836,3044278),(2,17,23,149,253),(2,21,3,0,6),
    (2,25,19,86,95),(2,29,127,4536,16256),(2,33,3,0,6),
    (2,37,31,120,992),(2,41,467,140472,217622),(2,45,283,5906,40186),
    (2,49,1051,526472,552826),(2,53,11,6,110),(2,57,3,0,6),
    (2,61,563,286420,316406),(2,65,383,38179,73153),(2,69,3,0,6),
    (2,73,4259,3684158,18134822),(2,77,7,8,56),
    (2,81,347,16782,120062),(2,85,787,105559,155039),(2,89,43,171,473),
]

def mul(a, b, q):
    y, z = a
    x, w = b
    return (y*x+75*z*w) % q, (y*w+z*x) % q

def power(m, q):
    a, b = (1,0), (26,3)
    while m:
        if m & 1:
            a = mul(a, b, q)
        b = mul(b, b, q)
        m //= 2
    return a

def t(z):
    return 500*z**4 + 180*z*z

def norm(x, y):
    return x*x + y*y

def coords(z):
    x, y = 20*z*z, 10*z*z
    return {
        0:(x-6*z,y+12*z), 5:(x-4*z+2,y+8*z+1),
        17:(x+4,y+1), 18:(x+3,y+3),
        26:(x+5,y-1), 29:(x+2,y+5),
    }

def lift(u, b, d):
    a = norm(*u)
    k = Fraction(sum(x*y for x,y in zip(u,b)), a)
    w = tuple(k*x for x in u)
    v = tuple(y-x for x,y in zip(w,b))
    assert sum(x*y for x,y in zip(u,v)) == 0
    return (a, 2*k*a+d*norm(*v), norm(*b)), w, v

for z in range(5):  # polynomial differences have degree <=4
    for o, xy in coords(z).items():
        assert norm(*xy) == t(z)+o

p, w, v = lift((20,10), (2,2), 75)
assert p == (500,180,8)
assert tuple(5*x for x in w) == (12,6)
assert tuple(5*x for x in v) == (-2,4)
assert 26**2-75*3**2 == 1 and 26 % 5 == 1
assert power(4,4) == (1,0)
assert norm(172,112) == t(3)+8

# Old sqrt(250) track: Y=1+500*w^2, Z=2*y*w, y^2-250*w^2=1.
assert lift((20,10), (0,-1), 250)[0] == (500,180,1)
# The D=200 branch instead forces a prohibited positive norm.
p, w, v = lift((10,30), (0,3), 200)
assert p == (1000,360,9)
assert tuple(10*x for x in w) == (9,27)
assert tuple(10*x for x in v) == (-9,3)
assert 99**2-200*7**2 == 1
y, z = 19601, 1386
assert y*y-200*z*z == 1 and y % 10 == 1
assert norm(10*z*z+(9-9*y)//10, 30*z*z+(27+3*y)//10) == 2*t(z)+9

forms = {(1,h) for h in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,h) for h in range(-31,90,4)}
dyadic = set()
for c, h in forms:
    if c == 1:
        v2 = (h & -h).bit_length()-1
        if v2+2 <= 6 and (h >> v2) % 4 == 3:
            dyadic.add((c,h))

R, M = 0, 4
seen = set()
for c, h, p, r, L in rows:
    assert p % 4 == 3 and all(p % j for j in range(2,isqrt(p)+1))
    q = p*p
    assert power(L,q) == (1,0)
    res = (c*t(power(r,q)[1])+h) % q
    assert res % p == 0 and res != 0
    if (c,h) == (2,73):
        assert res == 4259*4017
    assert (c,h) not in seen
    seen.add((c,h))
    g = gcd(M,L)
    assert (r-R) % g == 0
    step = lcm(M,L)
    R = (R+M*((r-R)//g*pow(M//g,-1,L//g) % (L//g))) % step
    M = step

assert len(forms) == 47
assert seen == (forms-dyadic) | {(1,1)}
assert 0 < R < M and R % 4 == M % 4 == 0
for k in (0,1):
    m = R+M*k
    for c, h, p, r, L in rows:
        assert (m-r) % L == 0
        res = (c*t(power(m,p*p)[1])+h) % (p*p)
        assert res % p == 0 and res != 0

print("seven positives: 0,5,8,17,18,26,29")
print("47 negatives:", len(dyadic), "dyadic +", len(seen)-1, "odd witnesses")
print("e=73 residue:", (2*t(power(R,4259**2)[1])+73) % 4259**2)
print("t+1 mod 67^2:", (t(power(R,67**2)[1])+1) % 67**2)
print("R =", R)
print("M =", M)
