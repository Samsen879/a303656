from fractions import Fraction as F
from math import gcd, isqrt, prod

def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p)+1))

def root(x):
    x = F(x)
    assert x >= 0
    r = F(isqrt(x.numerator), isqrt(x.denominator))
    assert r*r == x
    return r

def cubic(A, D, X):
    return X*(X-A*D)*(X-(A+1)*D)

def point(A, D, u, J):
    u, J = F(u), F(J)
    Q = D*u*u
    r, s, h = J/u, (Q-1)/(2*u), (Q+1)/(2*u)
    assert r*r+s*s == A*D and h*h-s*s == D
    X, Y = r*r, r*s*h
    assert Y and Y*Y == cubic(A,D,X)
    return X,Y

def lifts(A, D, P):
    X,Y = P
    assert Y and Y*Y == cubic(A,D,X)
    r,s,h = map(root, (X,A*D-X,(A+1)*D-X))
    return tuple((1/(h+e*s),r/(h+e*s)) for e in (-1,1))

def add(A, D, P, Q):
    x,y = P
    u,v = Q
    a,b = -(2*A+1)*D, A*(A+1)*D*D
    if x == u and y == -v:
        return None
    m = (3*x*x+2*a*x+b)/(2*y) if P == Q else (v-y)/(u-x)
    z = m*m-a-x-u
    return z,m*(x-z)-y

Z = 24
A = 500*Z**4+180*Z**2+8
B = A+1
assert (A,B) == (8*20748961,9*17*113*9601)
assert all(prime(p) and p%4 == 1 for p in (20748961,17,113,9601))
assert (A-8)%64 == 0 and isqrt(1+250*Z*Z)**2 != 1+250*Z*Z
assert A == 7022**2+10802**2 and B == 2892**2+12555**2

good = 20129909
assert prime(good) and good == 4130**2+1753**2
assert lifts(A,good,point(A,good,1,56921826))[0] == (1,56921826)

D = 105107165
assert D == prod((5,29,101,7177)) and D%24 == 5
assert all(prime(p) and p%4 == 1 for p in (5,29,101,7177))
u,J = F(1,5),F(131667918,5)
P = point(A,D,u,J)
assert P == (F(131667918**2),F(131667918*10510714*10510719))
assert lifts(A,D,P) == ((u,J),(F(1,21021433),F(131667918,21021433)))
assert D < 4*A+2 < 9*D
f = A*D-((D-1)//2)**2
assert f-121181833**2 == 108973907
assert 0 < 108973907 < 2*121181833+1

counts = []
for p in (7,13):
    assert 2*A*B*D%p
    counts.append(1+sum((y*y-cubic(A,D,x))%p == 0
                        for x in range(p) for y in range(p)))
assert counts == [12,16] and gcd(*counts) == 4
assert counts[0]%13 and counts[1]%7

twice, odd = add(A,D,P,P), P
seen = set()
for _ in range(3):  # P, 3P, 5P
    for u,J in lifts(A,D,odd):
        assert u.denominator > 1 and point(A,D,u,J)[0] == odd[0]
        seen.add(u)
    odd = add(A,D,odd,twice)
assert len(seen) == 6

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p,q = 4259,4259**2
assert prime(p) and p%4 == 3

def pell(e):
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+250*y*v)%q,(x*v+y*u)%q
    a,b = (1,0),(39480499,2496966)
    while e:
        if e & 1:
            a = mul(a,b)
        b = mul(b,b)
        e //= 2
    return a

assert pell(M) == (1,0)
y,w = pell(R)
z = 2*y*w%q
assert (2*(500*z**4+180*z*z)+73)%q == p*4017
print("PASS: Z=24 rational chain, no integer distance; orders", counts, "; e=73")
