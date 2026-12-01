from itertools import product
from math import gcd, isqrt, lcm, prod

PS = (353, 1093, 3557, 2956614893)
F = (73, 1181, 29, 5501, 53, 956353, 5301533)
I = (7, 11, 19, 23, 31, 101399)
labels = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
roots = ((23,35,38,50),(198,491,690,983),(2,14,15,27),
         (156,2286,3215,5345),(18,26,27,35),
         (56834,97603,858750,899519),(1469838,1904494,3397039,3831695))
T,b,c = 3**34884,3**46189,3**11305
A,B = (b*b-c*c)//2,(b*b+c*c)//2
h,R = 185**2,(B//153)**2+(A//104)**2
N1,s = divmod(185*(T*T+1)+306*T,26**2*17)
N2,t = divmod(185*(T*T+1)-306*T,8**2*17)
assert s==t==0 and gcd(N1,N2)==1 and A%104==B%153==0
P,N = prod(PS),N1*N2
C1,C2 = N1//PS[-1],N2//prod(PS[:-1])
C = C1*C2
assert C*P==N and R==3**45216*N and gcd(C,P*96)==1
assert all(N%p==0 and N%(p*p) for p in PS)
us = sorted(prod(p for p,t in zip(PS,bits) if t)
            for bits in product((0,1),repeat=4))

def Umod(D,m):
    return (h*D+R*pow(D,-1,m))*pow(2,-1,m)%m

def row(D,j,m):
    p=F[j-1]
    U=Umod(D,m)
    return all((z%p==0)==bool((i&j).bit_count()%2) and (m==p or z!=0)
               for i,e in enumerate(labels,1)
               for z in [(U*U-pow(3,e,m))%m])

# A mandatory hit gives a quartic in D with leading coefficient h^2.
# Four distinct physical roots therefore exhaust the row modulo p.
for j,(p,ds) in enumerate(zip(F,roots),1):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert gcd(2*h*R*C*P,p)==1 and len(set(ds))==4
    assert all(row(d,j,p) for d in ds)
    assert all(any(row(d+t*p,j,p*p) for t in range(5)) for d in ds)

def sgn(n,p):
    return 1 if pow(n,(p-1)//2,p)==1 else -1

assert [(sgn(q,73),sgn(q,29)) for q in (C1,C2)]==[(-1,1),(1,-1)]
assert all(sgn(u,73)==sgn(u,29) for u in us)
assert all(sgn(d,73)==1 for d in roots[0])
assert all(sgn(d,29)==-1 for d in roots[2])
# Thus psi(u)=psi(C)=1, psi(D)=-1, and psi(E)=psi(C/E)=-1.

fac=((2,6),(3,2),(5,3),(7,1),(11,1),(13,1),(17,1),
     (19,1),(59,1),(79,1),(293,1),(883,1))
M=prod(p**k for p,k in fac)
assert M==lcm(*(p-1 for p in F))==28072204767911304000
divs=sorted(prod(p**j for (p,k),j in zip(fac,t))
            for t in product(*(range(k+1) for p,k in fac)))
assert len(divs)==43008
masks=[]
for p,ds in zip(F,roots):
    masks.append({
        g:sum(1<<i for i,u in enumerate(us)
              if any(pow(u*C*pow(d,-1,p),(p-1)//g,p)==1 for d in ds))
        for g in divs if (p-1)%g==0
    })
good=[]
for k in divs:
    mask=65535
    for p,tab in zip(F,masks):
        mask &= tab[gcd(k,p-1)]
    if mask:
        good.append(k)
assert good==[1,3,7,9,11,13,17,19,57,77,79,119,133,187,209,237,711,1309]
assert 2 not in good and 5 not in good
print("E profiles:",good)

V=isqrt(2*b**4+25)
J=isqrt(V*V-h*R)
lo,hi=(V-J+h-1)//h,(V+J)//h
assert (lo%2**32,hi%2**32)==(3880551174,2156302209) and h*R>b**4
assert [d for d in range(1,128,4) if
        (h*d+R*pow(d,-1,128))%128==54]==[5,17,37,49,69,81,101,113]
windows=[(u,(u*C+hi-1)//hi,u*C//lo,u*C*pow(d,-1,96)%96)
         for u in us for d in (37,49)]
for i,(_,l,h1,r) in enumerate(windows):
    for _,l0,h0,s in windows[:i]:
        if r==s:
            a=max(l,l0)
            assert a+(r-a)%96>min(h1,h0)

def count(l,h,r):
    return (h-r)//96-(l-1-r)//96

small=sum(count(l,h,r) for _,l,h,r in windows)
large=sum(count(lo,hi,r) for r in (37,49))
assert (small.bit_length(),large.bit_length())==(74746,146396)
assert large*3_000_000>small*3**45220
print("windows and count bits:",len(windows),small.bit_length(),large.bit_length())

def nthfloor(n,k):
    x=1<<((n.bit_length()+k-1)//k)
    while True:
        y=((k-1)*x+n//x**(k-1))//k
        if y>=x:
            assert x**k<=n<(x+1)**k
            return x
        x=y

def formal(k,u,a,m):
    L,H=(u*C+hi-1)//hi,u*C//lo
    q=nthfloor(L-1,k)+1
    E=(q+(a-q)%m)**k
    n=u*C
    assert L<=E<=H and C%E and n*pow(E,-1,96)%96 in (37,49)
    assert 4*n*n*E*E*b**4<(h*n*n+R*E*E)**2<=4*n*n*E*E*(2*b**4+25)
    return E

E=formal(3,1,
         114994634546402468287928558101007790393733057869377288906044949,
         138693046735692616127695819793516411284452489600600847729597536)
assert all(row(C*pow(E,-1,p*p)%(p*p),j,p*p) for j,p in enumerate(F,1))
assert all((Umod(C*pow(E,-1,p)%p,p)**2-pow(3,e,p))%p
           for p in I for e in labels)
assert (E.bit_length(),E%2**32,(C%E)%2**32)==(74688,822698157,1391272931)

E=formal(2,3557,436993,511584)
assert row(3557*C*pow(E,-1,73**2)%73**2,1,73**2)
assert not row(3557*C*pow(E,-1,29)%29,3,29)
assert (E.bit_length(),E%2**32,(C%E)%2**32)==(74699,4070006785,3090305182)
print("cube and square controls: PASS")

def mul(a,b):
    x,y=a
    s,t=b
    return x*s-y*t,x*t+y*s

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

def cj(a):
    return a[0],-a[1]

def norm(a):
    return a[0]**2+a[1]**2

def div(a,b):
    x,y=mul(a,cj(b))
    n=norm(b)
    assert x%n==y%n==0
    return x//n,y//n

def primary(z):
    return next(w for u in ((1,0),(0,1),(-1,0),(0,-1))
                if (w:=mul(u,z))[0]%2 and sum(w)%4==1)

def ggcd(a,b):
    while b!=(0,0):
        x,y=mul(a,cj(b))
        n=norm(b)
        a,b=b,sub(a,mul(((x+n//2)//n,(y+n//2)//n),b))
    return a

def descent(Q,m):
    if m==1:
        return (1,0),0
    x,y=Q
    r,s=m,-x*pow(y,-1,m)%m
    a0,a,steps=0,1,0
    assert (s*s+1)%m==0
    while s*s>m:
        q,t=divmod(r,s)
        r,s=s,t
        a0,a=a,a0-q*a
        steps+=1
    z=primary((a,s))
    assert norm(z)==m and z==primary(ggcd(Q,(m,0)))
    div(Q,z)
    return z,steps

L1=div((13*(T+1),4*(T-1)),(104,-26))
L2=div((13*(T-1),4*(T+1)),(32,8))
known=((8,-17),(2,33),(34,-49),(10522,-53347))
K2=mul(known[0],mul(known[1],known[2]))
Q1,Q2=div(L1,known[3]),div(L2,K2)
assert tuple(map(norm,known))==PS and (norm(Q1),norm(Q2))==(C1,C2)
D=1093
u=gcd(D,P)
E=C//(D//u)
assert D==u*(C//E) and C%E==0
e1=gcd(E,C1)
w1,n1=descent(Q1,e1)
w2,n2=descent(Q2,E//e1)
part=mul(w1,w2)
for p,z in zip(PS,known):
    if u%p:
        part=mul(part,z)
d=div(mul(L1,L2),part)
g,f=cj(d),mul((0,-3**22608),part)
assert norm(d)==D and mul(d,f)==(B//153,-(A//104))
z=mul((153,0),g)
w=sub(z,f)
Y=div(sub(mul((0,104),g),w),(2,0))
v=(Y,add(Y,w),add(Y,z),sub(add(Y,w),z))
U=(h*D+R//D)//2
assert [norm(x)-norm(Y) for x in v]==[0,A,B,A+B]
assert U==b*b+2*norm(Y)
assert 4*norm(mul(v[0],v[3]))==U*U-b**4
assert 4*norm(mul(v[1],v[2]))==U*U-c**4
assert (n1,n2,U%3,U%64)==(15,15,2,27) and D<lo
print("Cornacchia native:",D,n1,n2,U%3,U%64)

def chi(a):
    return (next(j for j in range(4) if pow(3,j,5)==a%5)
          + next(j for j in range(4) if pow(6,j,37)==pow(a,9,37)))%4

qclasses=[r for r in range(1,1480,4) if gcd(r,1480)==1]
assert sum(chi(r)==2*((r-1)//4)%4 for r in qclasses)==72
assert sum(chi(r)==0 for r in qclasses)==72
opposite=sum(sgn(a,73)!=sgn(z,29)
             for a in range(1,73) for z in range(1,29))
assert opposite==1008
print("joint prime support classes per block:",72*opposite)
