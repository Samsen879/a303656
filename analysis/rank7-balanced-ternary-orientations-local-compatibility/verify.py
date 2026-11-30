from collections import Counter
from itertools import product
from math import comb

def mul(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return v

def val(f,x):
    y=0
    for a in reversed(f):
        y=y*x+a
    return y

def shift(f,x):
    return [sum(comb(j,i)*f[j]*x**(j-i) for j in range(i,len(f)))
            for i in range(len(f))]

def trim(a):
    a=[v%3 for v in a]
    while a and not a[-1]:
        a.pop()
    return a

def rem(a,b):
    a=trim(a)
    inv=pow(b[-1],-1,3)
    while len(a)>=len(b):
        q=a[-1]*inv
        off=len(a)-len(b)
        for i,x in enumerate(b):
            a[i+off]-=q*x
        a=trim(a)
    return a

def gcd_poly(a,b):
    while b:
        a,b=b,rem(a,b)
    return a

def irreducible(f):
    n=len(f)-1
    x=[0,1]
    u=x
    for k in range(1,n+1):
        u=rem(mul(mul(u,u),u),f)
        if k<=n//2:
            v=(u+[0,0])[:max(2,len(u))]
            v[1]-=1
            if len(gcd_poly(f,trim(v)))!=1:
                return False
    return u==x

# Encode x+iy in F9 as x+3y.
def gm(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            x,y=u%3,u//3
            z,w=v%3,v//3
            old=out[i+j]
            out[i+j]=(old%3+x*z-y*w)%3+3*((old//3+x*w+y*z)%3)
    return out

def conj(a):
    return [u%3+3*(-(u//3)%3) for u in a]

def eliminate(rows,m,p):
    a=[[v%m for v in row] for row in rows]
    h,w=len(a),len(a[0])
    k=0
    while k<min(h,w):
        hit=next(((i,j) for i in range(k,h) for j in range(k,w)
                  if a[i][j]%p),None)
        if hit is None:
            break
        i,j=hit
        a[k],a[i]=a[i],a[k]
        for row in a:
            row[k],row[j]=row[j],row[k]
        inv=pow(a[k][k],-1,m)
        for i in range(k+1,h):
            q=a[i][k]*inv%m
            for j in range(k,w):
                a[i][j]=(a[i][j]-q*a[k][j])%m
        k+=1
    return k,[row[k:] for row in a[k:]]

def matrix(z,k):
    return [[0]*i+f+[0]*(k-i) for f in z for i in range(k+1)]

t=5**10
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
C,r=divmod(val(G,t),441*39929)
assert r==0 and C.bit_length()==832

d=[1,0,0,1]+[0]*10+[2,0,1]
j=[0,0,2,0,1,0,1]
pairs=[[8,1],[7,1],[5,7,6,1],[5,8,4,3,4,8,6,6,7,7,1]]
norms=[gm(f,conj(f)) for f in pairs]
assert all(irreducible(f) for f in norms)
assert len(set(map(tuple,norms)))==4
assert [len(f)-1 for f in norms]==[2,2,6,20]
W=[1]
for f in norms:
    W=mul(W,f)
W=mul(W,[1,-2,1])+[0]
ds=mul(d,d)+[0]
assert all((v+t*ds[i]-(ds[i-1] if i else 0)-W[i])%3==0
           for i,v in enumerate(mul(j,G)))
assert val(d,1)%3==2

z={}
counts=Counter()
for sign in product((0,1),repeat=4):
    f=[2,1]
    for F,s in zip(pairs,sign):
        f=gm(f,conj(F) if s else F)
    z[sign]=[d,[v%3 for v in f],[v//3 for v in f]]
    ranks=tuple(eliminate(matrix(z[sign],k),3,3)[0] for k in (7,8))
    counts[ranks]+=1
assert counts=={(24,25):12,(23,25):2,(22,24):2}

alpha=67
g=[v%9 for v in shift(G,alpha)[1:]]
assert val(G,alpha)%81==0 and (t-alpha)%9==0
assert sum(i*v*alpha**(i-1) for i,v in enumerate(G) if i)%3==1
s=(t-alpha)//9%9
assert s==4
fixtures=[
    ((0,0,1,1),1,
     "1027052078538482442571278481427430552202110022102111220101"),
    ((0,1,0,1),2,
     "4015555274881022447405410572672330252202110022102111220101"),
]
for sign,kernel,word in fixtures:
    v=list(map(int,word))
    u,w=v[:2]
    p,q,D,J=v[2:18],v[18:34],v[34:51],v[51:]
    pp,qq,dd,jg=mul(p,p),mul(q,q),mul(D,D),mul(J,g)
    assert (u*u+w*w-s*D[0]**2)%9==0
    for i in range(33):
        c=dd[i]-jg[i]
        if 1<=i<=31:
            c+=pp[i-1]+qq[i-1]
        if i<16:
            c+=6*(u*p[i]+w*q[i])
        assert c%9==0
    coords=[shift(f,-alpha) for f in (D,[3*u]+p,[3*w]+q)]
    assert [[v%3 for v in f] for f in coords]==z[sign]
    assert [v%3 for v in shift(J,-alpha)]==j
    rank,tail=eliminate(matrix(coords,7),9,3)
    assert rank==24-kernel and all(v%3==0 for row in tail for v in row)
    assert eliminate([[v//3 for v in row] for row in tail],3,3)[0]==kernel

dyadic=[[(w>>i)&1 for i in range(17)] for w in (36868,40325,73093)]
assert [eliminate(matrix(dyadic,k),2,2)[0] for k in (7,8)]==[24,25]
print(sorted(counts.items()),"all sixteen orientations admit balanced Q3 lifts")
