from fractions import Fraction as Fr
from math import gcd, isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
b,c = 3**46189,3**11305
P,Q = b-c,b+c
A,B = (b*b-c*c)//2,(b*b+c*c)//2

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]

def add(z,w):
    return z[0]+w[0],z[1]+w[1]

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def conj(z):
    return z[0],-z[1]

def scale(k,z):
    return k*z[0],k*z[1]

def norm(z):
    return z[0]**2+z[1]**2

def div(z,w):
    x,y=mul(z,conj(w))
    return Fr(x,norm(w)),Fr(y,norm(w))

def marked(U,p):
    i=F.index(p)+1
    V=[(U*U-pow(3,d,p*p))%(p*p) for d in C]
    return all(V) and all((v%p==0)==bool((i&j).bit_count()%2)
                         for j,v in enumerate(V,1))

lam=div((175,-376),(306,-315))
def construct(P,Q):
    z=mul(lam,(-Fr(P,4),Fr(Q,2)))
    f=mul(div((1,0),conj(lam)),(-P,Fr(Q,2)))
    w=sub(z,f)
    Z=scale(Fr(1,2),sub(mul((0,Fr(-4,3)),z),w))
    return Z,w,z

_,w1,_=construct(1,0)
_,w2,_=construct(0,1)
assert w1[0]*w2[1]-w1[1]*w2[0]
Z,w,z=construct(P,Q)
V=(Z,add(Z,w),add(Z,z),sub(add(Z,w),z))
assert all(v.denominator==1 for pair in V for v in pair)
S=list(map(norm,V))
assert [x-S[0] for x in S]==[0,A,B,A+B]
U=int(b*b+2*S[0])
assert b**4<U*U<=2*b**4+25
assert 4*norm(mul(V[0],V[3]))==U*U-b**4
assert 4*norm(mul(V[1],V[2]))==U*U-c**4
assert (U%2**32,U%3,U%64)==(514742161,0,17)
assert not any(marked(U,p) for p in F)
assert [(p,j,(U*U-pow(3,d,p*p))%(p*p))
        for p in I for j,d in enumerate(C,1)
        if (U*U-pow(3,d,p))%p==0]==[(11,1,99),(11,5,99),(23,3,46)]

r,s,h=104,153,185
assert gcd(r,s)==1 and r*r+s*s==h*h and A%r==B%s==0
X,Y=B//s,-(A//r)
R=X*X+Y*Y
assert gcd(X,Y)==3**22608
G0=Fr(b*b,2*r*s)
assert b*b<(h*h*G0+R/G0)/2<Fr(6,5)*b*b

def sqrt(a,p):
    a%=p
    assert a and pow(a,(p-1)//2,p)==1
    q,e=p-1,0
    while q%2==0:
        q//=2
        e+=1
    z=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
    c,x,t=pow(z,q,p),pow(a,(q+1)//2,p),pow(a,q,p)
    while t!=1:
        k=next(k for k in range(1,e) if pow(t,1<<k,p)==1)
        d=pow(c,1<<(e-k-1),p)
        x,c=x*d%p,d*d%p
        t,e=t*c%p,k
    assert x*x%p==a
    return x

def lift(a,p):
    z=sqrt(a,p)
    return z+p*((a-z*z)//p*pow(2*z,-1,p)%p)

def twice(G,q):
    return (h*h*G+R*pow(G,-1,q))%q

rows=[(128,1,2),(3,1,0)]
assert twice(5,128)==54 and twice(1,3)==1
for p in F:
    assert all(p%d for d in range(2,isqrt(p)+1))
    q=p*p
    z=lift((1-h*h*R)%q,p)
    G=(1+z)*pow(h*h,-1,q)%q
    i=lift(-1,p)
    x=(G+1)*pow(2,-1,q)%q
    y=(G-1)*pow(2*i,-1,q)%q
    assert G%p and (x*x+y*y)%q==G and twice(G,q)==2
    assert marked(1,p)
    rows.append((q,x,y))

for p in I:
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    G=next(G for G in range(1,p)
           if all(((twice(G,p)*pow(2,-1,p))**2-pow(3,d,p))%p
                  for d in C))
    squares={x*x%p:x for x in range((p+1)//2)}
    x=next(x for x in range(p) if (G-x*x)%p in squares)
    y=squares[(G-x*x)%p]
    assert (x*x+y*y)%p==G
    rows.append((p,x,y))

Q=prod(q for q,_,_ in rows)
def crt(i):
    return sum(row[i]*(Q//row[0])*pow(Q//row[0],-1,row[0])
               for row in rows)%Q

x,y=crt(1),crt(2)
G=x*x+y*y
for q,x0,y0 in rows:
    assert (x%q,y%q)==(x0,y0) and gcd(G,q)==1
    xx=(X*x-Y*y)*pow(G,-1,q)%q
    yy=(X*y+Y*x)*pow(G,-1,q)%q
    assert (xx*x+yy*y-X)%q==(yy*x-xx*y-Y)%q==0
    if q==128:
        assert (xx-s*x-r*y)%2==(yy+r*x-s*y)%2==0
assert (Q.bit_length(),x%2**32,y%2**32)==(209,4034655873,830680450)
assert R%G!=0
print("PASS rank-two coordinates and shared local CRT, global division open")
