from fractions import Fraction as Q
from math import isqrt

A1,B1 = -70,1525
A2,B2 = 35,-75
P=(Q(25),Q(100))

def f(x,a=A1,b=B1):
    return x*(x*x+a*x+b)

def add(P,Q,p=0):
    if P is None:return Q
    if Q is None:return P
    x,y=P
    u,v=Q
    if x==u and ((y+v)%p if p else y+v)==0:return None
    n,d=(3*x*x+2*A1*x+B1,2*y) if x==u else (v-y,u-x)
    m=(n*pow(d,-1,p))%p if p else n/d
    X=m*m-A1-x-u
    Y=m*(x-X)-y
    return (X%p,Y%p) if p else (X,Y)

def mul(n,P,p=0):
    Q=None
    while n:
        if n&1:Q=add(Q,P,p)
        P=add(P,P,p)
        n//=2
    return Q

def red(a,p):
    a=Q(a)
    return a.numerator*pow(a.denominator,-1,p)%p

def count(p,a,b):
    sq=[0]*p
    for y in range(p):
        sq[y*y%p]+=1
    return 1+sum(sq[f(x,a,b)%p] for x in range(p))

def t(z):
    return 500*z**4+180*z*z

def roots(p,e):
    rz=[z for z in range(p) if (t(z)+e)%p==0]
    assert rz and all((2000*z**3+360*z)%p for z in rz)
    return rz

def candidate_points(p,lam):
    return {(x,y) for x in range(1,p)
            if pow(x,(p-1)//2,p)==1 and
               (x*x-(90-4*lam)*x+1525)%p==0
            for y in range(p) if (y*y-f(x))%p==0}

# Two-isogeny square-class exclusions.
assert not any((u**4-14*u*u*v*v+61*v**4)%5==0
               for u in range(5) for v in range(5) if u or v)
sq8={a*a%8 for a in range(8)}
assert not any((-u**4+35*u*u*v*v+75*v**4)%8 in sq8
               for u in range(8) for v in range(8) if (u|v)&1)
assert f(5,A2,B2)==25**2 and f(25)==100**2
assert (25**2//(5*5),25*(1+75//(5*5)))==(25,100)
for p in (11,31,179):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert all(16*b*b*(a*a-4*b)%p
               for a,b in [(A1,B1),(A2,B2)])
assert [count(p,A2,B2) for p in (11,31)]==[14,24]
assert [count(p,A1,B1) for p in (31,179)]==[24,184]

# Allow zero above a tested root. A nonzero square defeats the shield.
p=31
sq={y*y%p for y in range(p)}
r9=roots(p,9)
assert [l for l in range(1,p) if (5-l)%p in sq
        and all((1+l*z*z)%p not in sq-{0} for z in r9)
        and (l*l-45*l+125)%p in sq]==[20]

p=179
sq={y*y%p for y in range(p)}
r25,r32=roots(p,25),roots(p,32)
assert {z*z%p for z in r32}=={39}
H=[5*(9+r)*pow(2,-1,p)%p for r in range(p) if (r*r-61)%p==0]
assert sorted(H)==[84,140]
assert [l for l in range(1,p) if (5-l)%p in sq
        and (1+l*39)%p in sq
        and all((1+l*z*z)%p not in sq-{0} for z in r25)
        and all((h-l)%p in sq for h in H)]==[142]

P31,P179=(25,100%31),(25,100)
assert mul(6,P31,31) is None and all(mul(n,P31,31) for n in (2,3))
assert mul(92,P179,179) is None and all(mul(n,P179,179) for n in (4,46))
c31=candidate_points(31,20)
c179=candidate_points(179,142)
assert c31=={(14,12),(14,19)}
assert c179=={(14,23),(14,156),(45,10),(45,169)}
assert {mul(6,R,31) for R in c31}=={(18,0)}
assert {mul(46,R,179) for R in c179}=={(0,0)}
assert pow(1525%31,15,31)==30

def chart(n):
    x,y=mul(n,P)
    X=Q(isqrt(x.numerator),isqrt(x.denominator))
    assert X*X==x
    Y=y/X
    sig=Y/(2*X)
    lam=(90-x-1525/x)/4
    assert Y*Y==X**4-70*X*X+1525 and lam+sig*sig==5
    assert (45-X*X)**2+4*X*X*lam==500
    return X,sig,lam

X,sig,lam=chart(4)
q=2*X.numerator*X.denominator
D=lam*q*q
b=sig*q
assert D.denominator==b.denominator==1
assert (q,D,b)==(116881128,30457781652923999,194546161)
assert isqrt(D.numerator)**2!=D and (X*q).denominator==1
assert D+b*b==5*q*q
X,sig,lam=chart(24)
assert 0<lam<5 and pow(red(lam,17),8,17)==16
assert red(31*31*lam,31)==21 and red(lam,179)==23

print("rank-one reduction orders: 6, 92")
print("shield candidates: 31 -> 20 (order 12); 179 -> 142 (odd coefficient)")
print("Pell control (scale, discriminant, b scale):",q,D,b)
print("pole control v31(lambda)=-2; lambda mod 179 = 23")

