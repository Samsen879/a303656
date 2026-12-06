from fractions import Fraction as F
from math import isqrt

def add(P,Q,a,b):
    if P is None:
        return Q
    x,y = P
    u,v = Q
    if x==u and y==-v:
        return None
    s = (3*x*x+2*a*x+b)/(2*y) if P==Q else (v-y)/(u-x)
    z = s*s-a-x-u
    return z,s*(x-z)-y

def times(n,P,a,b):
    Q = None
    while n:
        if n&1:
            Q = add(Q,P,a,b)
        P = add(P,P,a,b)
        n //= 2
    return Q

def red(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

p = 179
M = p*p
Q = (F(16),F(-144))
T = times(46,Q,140,-1200)
assert T[0].denominator % p == 0
assert all(times(k,Q,140,-1200)[0].denominator % p for k in (1,2,23))
assert red(-T[0]/T[1],M) == 125*p

x,y = times(190,(F(25),F(100)),-70,1525)
m,n = isqrt(x.numerator),isqrt(x.denominator)
assert x == F(m*m,n*n)
L = 5-(y/(2*x))**2
D = 90*m*m*n*n-m**4-1525*n**4
assert D == L*(2*m*n)**2 and D>0 and D.bit_length()==128445
assert red(L,7)==5 and pow(5,3,7)==6 and red(L,M)==24002
assert (15061**2-24002*24**2)%M == 1

def t(z):
    return 500*z**4+180*z*z

def power(a,b,k):
    x,y = 1,0
    for _ in range(k):
        x,y = (x*a+24002*y*b)%M,(x*b+y*a)%M
    return x,y

assert (t(24)+32)%M == 108*p
for y in (25,154):
    d = next(d for d in (1,2,89,178)
             if tuple(v%p for v in power(y,24,d))==(1,0))
    assert d in (89,178)
    _,Z = power(y,24,p*pow(p,-1,d))
    assert (t(Z)+32)%M == 0
print("whole-conic hit; both prime-to-179 lifts fail")

def mul(a,b,l,m):
    return ((a[0]*b[0]+l*a[1]*b[1])%m,(a[0]*b[1]+a[1]*b[0])%m)
def pw(a,n,l,m):
    b=(1,0)
    while n:
        if n&1:b=mul(a,b,l,m)
        a=mul(a,a,l,m)
        n//=2
    return b
def screen(l):
    assert l%p
    points=[(y,z) for z in (24,155) for y in range(p) if (y*y-1-l*z*z)%p==0]
    h=p-1 if pow(l%p,(p-1)//2,p)==1 else p+1
    ds=[d for d in range(1,h+1) if h%d==0]
    vals=[]
    for point in points:
        assert point[0]
        d=next(d for d in ds if pw(point,d,l,p)==(1,0))
        lift=pw(point,p*pow(p,-1,d),l,M)
        assert (lift[0]**2-l*lift[1]**2)%M==1
        v=(t(lift[1])+32)%M
        assert v%p==0
        vals.append((d,v//p))
    if not vals:return None
    d=min(z for z,_ in vals)
    assert all(e%d==0 for e,_ in vals)
    assert len({v for _,v in vals})==1
    return d,vals[0][1]
table=[]
for r in range(1,24):
    x,y=times(r,Q,140,-1200)
    l=((20-red(x,M))*pow(4,-1,M))%M
    a=screen(l)
    if a is None:continue
    d,v=a
    b=screen((l-red(y,M)*125*p*pow(2,-1,M))%M)
    assert b is not None and b[0]==d
    jstar=-v*pow((b[1]-v)%p,-1,p)%p
    assert screen((l-red(y,M)*125*p*jstar*pow(2,-1,M))%M)==(d,0)
    table.append((r,l%p,d,jstar))
assert table==[(2,83,89,113),(3,142,89,68),(6,16,89,4),(8,91,45,13),
 (9,124,89,54),(10,139,89,163),(11,95,89,170),(13,137,180,60),
 (14,45,89,124),(16,55,15,161),(20,125,89,22),(22,23,60,120)]
for prime,order in ((31,6),(17,7)):
    assert times(order,Q,140,-1200)[0].denominator%prime==0
    assert all(times(j,Q,140,-1200)[0].denominator%prime for j in range(1,order))
mods31=set()
for r0 in range(1,6):
    x,y=times(r0,Q,140,-1200)
    la=red((20-x)/4,31)
    mods31.add(la)
    assert pow(la,15,31)==1
    assert any((t(z)+9)%31==0 and pow((1+la*z*z)%31,15,31)==1
               for z in range(31))
assert mods31=={1,5,16}
assert red((20-times(3,Q,140,-1200)[0])/4,17)==3 and pow(3,8,17)==16
assert 8424%6==0 and 8424%(46*179)==190 and 8424%7==3
assert 172914%(6*46*179//2)==0 and 172914%7==0
print("all depth-two rows independently replayed",table)
