from math import comb
from fractions import Fraction
from hashlib import sha256

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out

def add(a,b):
    z=[0]*max(len(a),len(b))
    for f in (a,b):
        for i,c in enumerate(f):z[i]+=c
    return z

def shift(f,x):
    return [sum(comb(j,i)*f[j]*x**(j-i) for j in range(i,len(f)))
            for i in range(len(f))]

def elim2(rows,m):
    a=[[x%m for x in r] for r in rows]
    n=len(a)
    k=0
    while k<n:
        ij=next(((i,j) for i in range(k,n) for j in range(k,n)
                 if a[i][j]&1),None)
        if ij is None:break
        i,j=ij
        a[k],a[i]=a[i],a[k]
        for r in a:r[k],r[j]=r[j],r[k]
        inv=pow(a[k][k],-1,m)
        for i in range(k+1,n):
            z=a[i][k]*inv%m
            for j in range(k,n):a[i][j]=(a[i][j]-z*a[k][j])%m
        k+=1
    return k,[[v//2 for v in r[k:]] for r in a[k:]]

def smith(rows):
    a=rows
    m=32
    out=[]
    while a:
        k,a=elim2(a,m)
        out.append(k)
        m//=2
        assert m>0
    return out

def exact_solve(cols,rhs):
    a=[list(map(Fraction,r))+[Fraction(s)] for r,s in zip(zip(*cols),rhs)]
    n=len(a)
    for k in range(n):
        i=next(i for i in range(k,n) if a[i][k])
        a[k],a[i]=a[i],a[k]
        q=a[k][k]
        for j in range(k,n+1):a[k][j]/=q
        for i in range(k+1,n):
            q=a[i][k]
            if q:
                for j in range(k,n+1):a[i][j]-=q*a[k][j]
    z=[0]*n
    for i in range(n-1,-1,-1):
        z[i]=a[i][-1]-sum(a[i][j]*z[j] for j in range(i+1,n))
    return z

def val(f,x):
    y=0
    for c in reversed(f):y=y*x+c
    return y

t=5**10
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
C,r=divmod(val(G,t),441*39929)
assert r==0 and C.bit_length()==832
U=[501228532251972,7584175557,22030,73357241204652567645542560]
V=[1005558538971546,1956284379,2214,-258332181548692548]
W=[6212112102,316809549,79153767]
Z=[6849037377,354927825,161030268]
J=add(add(mul(U,U),mul(V,V)),[0]+add(mul(W,W),mul(Z,Z)))
assert sha256(",".join(map(str,J)).encode()).hexdigest()==(
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a"
)
K=73357241204652568100409148
assert J[-1]==K*K and J[0]>0
F=mul(shift(J,-t),G)
d=[-t,1]
P=[485,168,1007,102,646,960,462,15,817,524,511,621,343,542,218,681,156]
Q=[935,516,479,258,306,636,202,543,89,1002,153,411,995,522,924,300,997]
D=[308,608,781,300,452,484,888,992,792,684,40,976,113,72,80,877,316]

def columns():
    out=[[0]*i+f for f in (P,Q) for i in range(16)]
    out += [[0]*16+Q,[0]*16+mul(d,D)]
    return [v+[0]*(34-len(v)) for v in out]

def residual():
    h=add(add(mul(P,P),mul(Q,Q)),mul(d,mul(D,D)))
    return [a-b for a,b in zip(h,F)]

def matrix(polys, counts):
    return [[0]*i+f+[0]*(sum(counts)-i-len(f))
            for f,n in zip(polys,counts) for i in range(n)]

assert smith(columns())==[32,1,0,1]
assert smith(matrix((P,Q),(16,16)))==[31,0,1]
assert smith(matrix((add(mul(P,P),mul(Q,Q)),D),(16,32)))==[46,2]
assert D[-1]%128==K%128 and K%128!=(-K)%128

precision=256
M=1<<precision
slots=[(P,i) for i in range(16)]+[(Q,i) for i in range(17)]+[(D,16)]
log=[]
while True:
    f=[v%M for v in residual()]
    e=min((v&-v).bit_length()-1 if v else precision for v in f)
    log.append(e)
    if e==precision:break
    assert e>=11
    delta=exact_solve(columns(),[-v//2 for v in f])
    for (a,i),v in zip(slots,delta):
        assert v.denominator%2
        u=v.numerator*pow(v.denominator,-1,M)%M
        assert u%2**(e-4)==0
        a[i]=(a[i]+u)%M
print("Newton residual valuations:",log)

from fractions import Fraction as R

def v2(n):
    return (n&-n).bit_length()-1 if n else 10**9

def vp(x):
    return v2(x.numerator)-v2(x.denominator) if x else 10**9

def clip(x,d):
    if not x: return R(0)
    x=R(x)
    k=v2(x.denominator)
    if d+k<=0: return R(0)
    M=1<<(d+k)
    return R((x.numerator*pow(x.denominator>>k,-1,M))%M,1<<k)

class E:
    def __init__(self,x=0,d=10**9):
        self.d=d
        self.x=R(x) if d==10**9 else clip(x,d)
    def val(self):
        return min(vp(self.x),self.d)
    def __add__(self,y):
        d=min(self.d,y.d)
        return E(self.x+y.x,d)
    def __sub__(self,y):
        return self+(-y)
    def __neg__(self):
        return E(-self.x,self.d)
    def __mul__(self,y):
        if (not self.x and self.d==10**9) or (not y.x and y.d==10**9):return E()
        d=min(10**9,self.d+y.val(),y.d+self.val())
        return E(self.x*y.x,d)
    def inv(self):
        assert self.x
        d=min(10**9,self.d-2*self.val())
        return E(1/self.x,d)
    def __truediv__(self,y):
        return self*y.inv()

def crop(P):
    while P and not P[-1].x:
        assert P[-1].d>=95, P[-1].d
        P.pop()
    return P

def binop(P,Q,sub=False):
    z=[E() for _ in range(max(len(P),len(Q)))]
    for i,x in enumerate(P): z[i]=z[i]+x
    for i,x in enumerate(Q): z[i]=z[i]-x if sub else z[i]+x
    return crop(z)

def prod(P,Q):
    if not P or not Q:return []
    a=[E() for _ in range(len(P)+len(Q)-1)]
    for i,x in enumerate(P):
        for j,y in enumerate(Q):a[i+j]=a[i+j]+x*y
    return crop(a)

def monic(P):
    return [p/P[-1] for p in P[:-1]]+[E(1)]

def divrem(P,Q):
    P=P[:]; D=len(Q)-1
    if len(P)<len(Q):return [],P
    q=[E() for _ in range(len(P)-D)]
    while len(P)>D:
        k=len(P)-1-D
        q[k]=P[-1]/Q[-1]
        P.pop()
        for j in range(D):P[k+j]=P[k+j]-q[k]*Q[j]
        crop(P)
    return crop(q),P

def invmod(a, m):
    b=a[:]; s,t=[],[E(1)]; r=m[:]
    while b:
        q,c=divrem(r,b)
        r,b=b,c
        s,t=t,binop(s,prod(q,t),True)
    assert len(r)==1
    return [v/r[0] for v in s]

prec0=248
px,qx,dx=([E(v,prec0) for v in reversed(shift(V,t))] for V in (P,Q,D))
ff=[E(-v,prec0) for v in reversed(mul(J,shift(G,t)))]
uu=binop(prod(px,px),prod(qx,qx)); n=len(uu)-1
qq=invmod(qx,uu)
vv=divrem([-v for v in prod(prod(dx,px),qq)],uu)[1]
uu=monic(uu)
print("START",n,min(x.d for x in vv))
while n>16:
    aa,rem0=divrem(binop(ff,prod(vv,vv),True),uu)
    assert not rem0
    n-=2
    assert len(aa)==n+1
    uu=monic(aa)
    vv=divrem([-x for x in vv],uu)[1]
    print(n,min(x.d for x in uu),min(x.d for x in vv))
assert not divrem(binop(ff,prod(vv,vv),True),uu)[1]
out=[clip((x/uu[-1]).x,8) for x in reversed(uu)]
assert out==[1,246,250,69,164,168,192,243,56,94,62,59,192,76,208,153,205]
print("TRACE:",out)
def rem_monic(a,b,M):
    a=[x%M for x in a]
    assert b[-1]==1
    for j in range(len(a)-len(b),-1,-1):
        c=a[j+len(b)-1]
        for i,w in enumerate(b):a[i+j]=(a[i+j]-c*w)%M
    return tuple(a[:len(b)-1])
j4=[2,2,2,2,1]
assert rem_monic(shift(J,1),j4,4)==(0,0,0,0)
S={rem_monic(mul(list(a),list(a)),j4,4) for a in __import__('itertools').product(range(4),repeat=4)}
g=shift(G,t)
k=-g[0]*J[0]//4
for txt,expected,passes in (
 ("10221020221010221",(1,1,1,1),False),
 ("10222000020220001",(2,0,0,2),False),
 ("12210003022300011",(2,2,0,0),True),
):
    q=[int(c) for c in txt]
    res=rem_monic(shift([0]+[k*x for x in q],1),j4,4)
    assert res==expected and (res in S)==passes
q=[int(c) for c in "11303011031320110"]
assert k*3%8==1 and val(q,12)%8==5
assert g[0]%49==0 and g[0]//49%7==2 and g[1]%7==5
assert J[0]%7**16==0 and J[0]//7**16%7==4
a=-g[0]//49*pow(g[1],-1,7)%7
assert a==1 and (-g[0]//49*(J[0]//7**16)*a)%7==6
print("three dyadic types excluded and simple 7-adic denominator gate checked")
