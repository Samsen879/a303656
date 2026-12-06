from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

P0 = (353, 1093, 3557, 2956614893)
F = (73, 1181, 29, 5501, 53, 956353, 5301533)
I = (7, 11, 19, 23, 31, 101399)
labels = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
rows = (
    (23,35,38,50), (198,491,690,983), (2,14,15,27),
    (156,2286,3215,5345), (18,26,27,35),
    (56834,97603,858750,899519),
    (1469838,1904494,3397039,3831695),
)
b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
h,R = 185**2,(B//153)**2+(A//104)**2
N1 = (185*(T*T+1)+306*T)//(26**2*17)
N2 = (185*(T*T+1)-306*T)//(8**2*17)
P = prod(P0)
C1,C2 = N1//P0[-1],N2//prod(P0[:-1])
C = C1*C2
assert C*P==N1*N2 and gcd(P,C)==gcd(C1,C2)==1
assert R==3**45216*C*P and A%104==B%153==0
us = sorted(prod(p for p,k in zip(P0,bits) if k)
            for bits in product((0,1),repeat=4))

def um(D,m):
    return (h*D+R*pow(D,-1,m))*pow(2,-1,m)%m

def mark(U,j,m):
    p=F[j-1]
    return all((z%p==0)==bool((i&j).bit_count()%2) and (m==p or z!=0)
               for i,e in enumerate(labels,1)
               for z in [(U*U-pow(3,e,m))%m])

def ratios(ds,p):
    return {d*pow(e,-1,p)%p for d in ds for e in ds}

G={}
for j,(p,ds) in enumerate(zip(F,rows),1):
    assert all(p%q for q in range(2,isqrt(p)+1))
    assert gcd(2*h*R*C*P,p)==1
    # Four distinct admitted roots exhaust the mandatory quartic.
    assert len(set(ds))==4 and all(mark(um(d,p),j,p) for d in ds)
    G[p]=ratios(ds,p)
heads=[d for d in range(1,128,4) if (h*d+R*pow(d,-1,128))%128==54]
assert heads==[5,17,37,49,69,81,101,113]

Rset,M=sorted(ratios((37,49),96)),96
for p in (73,29,956353,5301533):
    iv=pow(M,-1,p)
    Rset=[z+M*((r-z)*iv%p) for z in Rset for r in G[p]]
    M*=p
assert (len(Rset),M)==(3888,1030414080578729568)
assert gcd(C,M)==1
alphas={Fraction(v,u) for u in us for v in us}
assert len(alphas)==81
counts=[0]*4
for a in alphas:
    n,d=a.numerator,a.denominator
    move=n*pow(d,-1,M)%M
    mult=[(p,d*pow(n,-1,p)%p) for p in (1181,5501,53)]
    for r in Rset:
        k=r*move%M
        if k<=1 or gcd(k,P)!=1:
            continue
        counts[0]+=1
        for j,(p,t) in enumerate(mult,1):
            if k*t%p not in G[p]:
                break
            counts[j]+=1
assert counts==[313638,1627,4,0]
print("transfer",M,counts)

V=isqrt(2*b**4+25)
J=isqrt(V*V-h*R)
lo,hi=(V-J+h-1)//h,(V+J)//h
possible=[a for a in alphas if hi*a.numerator>M*lo*a.denominator]
assert possible==[Fraction(P)]
cap=hi*P//lo
limit_counts=[0]*4
for r in Rset:
    k0=r*P%M
    for k in range(k0+M,cap+1,M):
        if gcd(k,P)!=1:
            continue
        limit_counts[0]+=1
        for j,p in enumerate((1181,5501,53),1):
            if k*pow(P,-1,p)%p not in G[p]:
                break
            limit_counts[j]+=1
assert cap//M==18 and limit_counts==[67839,321,0,0]
print("height ratio",cap//M,limit_counts)

look={}
for p,ds in zip(F[-2:],rows[-2:]):
    tab={u*C*pow(d,-1,p)%p:u for u in us for d in ds}
    assert len(tab)==64
    look[p]=tab

def decode(E):
    x,y=(look[p].get(E%p) for p in F[-2:])
    return x if x is not None and x==y else None

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def add(z,w):
    return z[0]+w[0],z[1]+w[1]

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def cj(z):
    return z[0],-z[1]

def norm(z):
    return z[0]**2+z[1]**2

def div(z,w):
    a,b=mul(z,cj(w))
    d=norm(w)
    assert a%d==b%d==0
    return a//d,b//d

def phase(Q,m):
    if m==1:
        return (1,0)
    x,y=Q
    r,s=m,-x*pow(y,-1,m)%m
    a,b=0,1
    assert (s*s+1)%m==0
    while s*s>m:
        q,t=divmod(r,s)
        r,s=s,t
        a,b=b,a-q*b
    assert b*b+s*s==m
    z=(b,s)
    div(Q,z)
    return z

L1=div((13*(T+1),4*(T-1)),(104,-26))
L2=div((13*(T-1),4*(T+1)),(32,8))
K=((8,-17),(2,33),(34,-49),(10522,-53347))
K2=mul(K[0],mul(K[1],K[2]))
Q1,Q2=div(L1,K[-1]),div(L2,K2)
assert tuple(map(norm,K))==P0 and (norm(Q1),norm(Q2))==(C1,C2)
xi=mul(L1,L2)
Xi=(B//153,-(A//104))
assert mul((0,-3**22608),xi)==Xi

def coordinates(E,u,U):
    e=gcd(E,C1)
    part=mul(phase(Q1,e),phase(Q2,E//e))
    for p,z in zip(P0,K):
        if u%p:
            part=mul(part,z)
    d=div(xi,part)
    g,f=cj(d),mul((0,-3**22608),part)
    assert norm(d)==u*(C//E) and mul(d,f)==Xi
    z=mul((153,0),g)
    w=sub(z,f)
    Y=div(sub(mul((0,104),g),w),(2,0))
    X0=mul((2,0),mul(Y,sub(add(Y,w),z)))
    X1=mul((2,0),mul(add(Y,w),add(Y,z)))
    assert norm(X0)==U*U-b**4 and norm(X1)==U*U-c**4
    return X0,X1

def certificate(E):
    if E<=0:
        return "nonpositive",None
    u=decode(E)
    if u is None:
        return "late rows",None
    q,r=divmod(C,E)
    if r:
        return "not a divisor",None
    D=u*q
    U=(h*D+R//D)//2
    assert 2*U==h*D+R//D and R%D==0
    if not (b**4<U*U<=2*b**4+25 and U%3==2 and U%64==27):
        return "height or heads",None
    if not all(mark(U,j,p*p) for j,p in enumerate(F,1)):
        return "Fano",None
    if any((U*U-pow(3,e,p))%p==0 for p in I for e in labels):
        return "inert",None
    return "OK",(u,D,25+U*U,coordinates(E,u,U))

# True coordinates, outside ordinary height.
D=1093
U=(h*D+R//D)//2
coordinates(C,D,U)
assert U%3==2 and U%64==27 and U*U>2*b**4+25

# Original-height formal cube and a locally identical rescaling.
L=(C+hi-1)//hi
x=1<<((L.bit_length()+2)//3)
while True:
    y=(2*x+(L-1)//(x*x))//3
    if y>=x:
        break
    x=y
assert x**3<=L-1<(x+1)**3
a=114994634546402468287928558101007790393733057869377288906044949
m=138693046735692616127695819793516411284452489600600847729597536
x+=1
E=(x+(a-x)%m)**3
assert L<=E<=C//lo and C*pow(E,-1,96)%96==37
assert all(mark(um(C*pow(E,-1,p*p)%(p*p),p*p),j,p*p)
           for j,p in enumerate(F,1))
assert all((um(C*pow(E,-1,p)%p,p)**2-pow(3,e,p))%p
           for p in I for e in labels)
assert decode(E)==1 and decode(353*E)==353
assert certificate(E)[0]==certificate(353*E)[0]=="not a divisor"
print("literal coordinates: PASS; paired formal cubes: rejected by C % E")
