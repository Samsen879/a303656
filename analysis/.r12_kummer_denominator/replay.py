from fractions import Fraction as F
from math import gcd, isqrt, prod

Z = 24
A = 500*Z**4+180*Z**2+8
B, D = A+1, 105107165
roots = (0,A*D,B*D)
a,b = -(A+B)*D,A*B*D*D
signs = (1,-1,-1)
r = tuple(map(F,(131667918,10510714,10510719)))
P = (r[0]**2,prod(r))

def cubic(x):
    return x*(x*x+a*x+b)

def add(P,Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    u,v = Q
    if x==u and y==-v:
        return None
    m = (3*x*x+2*a*x+b)/(2*y) if P==Q else (v-y)/(u-x)
    z = m*m-a-x-u
    return z,m*(x-z)-y

def multiple(n):
    S,T = None,P
    while n:
        if n&1:
            S = add(S,T)
        T = add(T,T)
        n //= 2
    return S

def vp(z,p):
    z = F(z)
    assert z
    x,y,v = z.numerator,z.denominator,0
    while x%p==0:
        x //= p
        v += 1
    while y%p==0:
        y //= p
        v -= 1
    return v

def residue(z,p):
    z = F(z)
    return z.numerator*pow(z.denominator,-1,p)%p

def transport(T):
    x,y = T
    m = (3*x*x+2*a*x+b)/(2*y)
    x2,y2 = add(T,T)
    slope = (y2-P[1])/(x2-P[0])
    bs = [(y+m*(e-x))/(x-e) for e in roots]
    out = tuple(eps*(P[1]+slope*(e-P[0]))/(r0*b0)
                for eps,e,r0,b0 in zip(signs,roots,r,bs))
    X,Y = add(P,(x2,y2))
    assert all(z*z==eps*(X-e) for z,eps,e in zip(out,signs,roots))
    assert prod(out)**2==Y*Y
    return out

assert P[1]**2==cubic(P[0])
assert all(z*z==eps*(P[0]-e) for z,eps,e in zip(r,signs,roots))
assert r[2]-r[1]==5 and r[2]+r[1]==29*101*7177
assert all(D%p==0 and D%(p*p)!=0 and A*B%p for p in (5,29))
assert all(vp(z,p)==0 for p in (5,29) for z in r)

controls = (
    (P,(0,0)),
    (multiple(2),(0,0)),  # resulting 5P reduces to O at 5
    (multiple(5),(-2,0)),
    (multiple(14),(0,0)), # resulting 29P reduces to O at 29
    (add(P,(F(A*D),F(0))),(1,1)),
    (add(P,(F(0),F(0))),(2,2)),
)
for T,expected in controls:
    assert tuple(vp(T[0],p) for p in (5,29))==expected
    _,s,h = transport(T)
    for p in (5,29):
        assert residue((h/s)/(r[2]/r[1]),p)==pow(-1,vp(T[0],p)%2,p)
    for u in (1/(h-s),1/(h+s)):
        assert any(vp(u,p)<0 for p in (5,29))

counts = []
for p in (7,13):
    assert 2*A*B*D%p
    counts.append(1+sum((y*y-cubic(x))%p==0
                        for x in range(p) for y in range(p)))
assert counts==[12,16] and gcd(*counts)==4 and counts[0]%13 and counts[1]%7
assert isqrt(1+250*Z*Z)**2!=1+250*Z*Z
Q,J = 20129909,56921826
assert A==7022**2+10802**2 and B==2892**2+12555**2
assert A*Q-((Q-1)//2)**2==J*J

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p,q = 4259,4259**2
assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))

def pell(e):
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+250*y*v)%q,(x*v+y*u)%q
    a,b = (1,0),(39480499,2496966)
    while e:
        if e&1:
            a = mul(a,b)
        b = mul(b,b)
        e //= 2
    return a

assert pell(M)==(1,0)
y,w = pell(R)
z = 2*y*w%q
assert (2*(500*z**4+180*z*z)+73)%q==p*4017
print("PASS: signed denominator transport, true distance control, e=73")
