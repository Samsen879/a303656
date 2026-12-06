from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
import numpy as np

def fac(n):
    f, p = {}, 2
    while p*p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0)+1
            n //= p
        p += 1
    if n > 1:
        f[n] = 1
    return f

def order(a,p):
    if a % p == 0:
        return 1
    o = p-1
    for l in fac(o):
        while o % l == 0 and pow(a,o//l,p) == 1:
            o //= l
    return o*p if p%4 == 1 and pow(a,o,p*p) != 1 else o

def core(Y):
    C = {p:(order(9,p),order(5**18,p))
         for p in range(5,Y+1) if fac(p)=={p:1}}
    while C:
        L = {}
        for p,ab in C.items():
            for j,o in enumerate(ab):
                for l,k in fac(o).items():
                    L.setdefault((j,l,k),set()).add(p)
        R = {p for (j,l,k),s in L.items() if len(s)<l
             and (j,l,k)==max(t for t in L if t[:2]==(j,l)) for p in s}
        if not R:
            break
        for p in R:
            del C[p]
    return C

def bound(C,c,d):
    def grid(p,a,b):
        x=np.array([pow(3,c+2*i,p) for i in range(a)],dtype=np.int64)
        y=np.array([pow(5,d+18*i,p) for i in range(b)],dtype=np.int64)
        return (x[:,None]+y[None,:])%p
    W=[]
    for E,ps in ((525,(43,151,271)),(11,(23,67)),(17,(103,307))):
        w=np.ones((E,E),dtype=np.int64)
        for p in ps:
            assert E%order(9,p)==E%order(5**18,p)==0
            w[grid(p,E,E)==0]=0
        if E==525:
            a=list(map(int,w.sum(1)))
            z=lcm(*a)
            assert E*z<2**62
            w*=np.array([z//v for v in a])[:,None]
        W.append(w)
    s=[F(0)]*3
    t=F(0)
    rho={}
    for p,(a,b) in C.items():
        assert p%4==3
        M=[]
        block=None
        for j,w in enumerate(W):
            E=len(w)
            g,h=gcd(E,a),gcd(E,b)
            M.append(w.reshape(E//g,g,E//h,h).sum(axis=(0,2)))
            if (g,h)==(a,b):
                block=j
        if p<=1600:
            assert a*b*prod(int(m.max()) for m in M)<2**63
            z=np.ones((a,b),dtype=np.int64)
            for m in M:
                g,h=m.shape
                z*=m[np.arange(a)[:,None]%g,np.arange(b)[None,:]%h]
            H=np.zeros(p,dtype=np.int64)
            np.add.at(H,grid(p,a,b).ravel(),z.ravel())
            f=F(int(H.max()),int(z.sum()))
        else:
            f=F(1,max(a,b))*prod(F(int(m.max())*m.size,int(w.sum()))
                                   for m,w in zip(M,W))
        rho[p]=f
        if block is None:
            t+=f
        else:
            s[block]+=f
    for p,r in ((7,11),(31,71),(43,151)):
        assert all(525%o==0 for o in C[p]+C[r])
        H=np.zeros(p*r,dtype=np.int64)
        np.add.at(H,(r*grid(p,525,525)+grid(r,525,525)).ravel(),W[0].ravel())
        H=H.reshape(p,r)
        s[0]+=F(int((H.sum(0)[None,:]+H.sum(1)[:,None]-H).max()),
                int(W[0].sum()))-rho[p]-rho[r]
    return 1-prod(1-min(1,x) for x in s)+t

def lift(C):
    base={p:ab for p,ab in C.items() if all(x%19 for x in ab)}
    M,N=[lcm(*(ab[i] for ab in base.values())) for i in (0,1)]
    dirs,caps=Counter(),[]
    for p,(a,b) in C.items():
        if p in base:
            continue
        assert p%4==3 and (19*M)%a==(19*N)%b==0
        A,B=pow(9,M,p),pow(5**18,N,p)
        assert (A,B)!=(1,1) and pow(A,19,p)==pow(B,19,p)==1
        if 1 in (A,B):
            dirs[str(A==1)]+=1
            continue
        dirs[next(k for k in range(19) if pow(B,k,p)==A)]+=1
        G=[pow(A,k,p) for k in range(19)]
        T={}
        for x in range(1,p):
            if x not in T:
                T.update((x*y%p,x) for y in G)
        caps.append((max(Counter((T[x],T[(1-x)%p])
                                 for x in range(2,p)).values()),p))
    caps.sort(reverse=True)
    n,k=sum(dirs.values()),max(dirs.values())
    bad=[]
    for m in range(n+1):
        d=next(r for r in range(k+1) if sum(min(r,s) for s in dirs.values())>=m)
        P=sum(v for v,_ in caps[:n-m])
        U=19*m+P-(d*(m-d) if m>=2*k else 0)
        R=(P+1)//2
        if U<361 or (m+R<=28 and min(m,len(dirs))+R<20 and k+R<19):
            continue
        if m+P<=28 and len(dirs)<20 and k+P<19:
            continue
        bad.append((m,U,P))
    return base,bad,[p for _,p in caps]

assert not core(11447)
C,D,E,G,H=[core(y) for y in (11467,14250,14251,20482,20483)]
assert list(map(len,(C,D,E,G,H)))==[70,77,97,106,107]
assert prod(lcm(*(ab[i] for ab in C.values())) for i in (0,1))==6465016288355625
B,ok,_=lift(G)
B1,bad,ps=lift(H)
assert not ok and B1==B and len(B)==82 and set(H)-set(G)=={20483}
assert bad==[(20,366,22),(21,363,18),(22,375,14)]
for A,f in ((C,F(6416275672687,6611020416000)),
            (D,F(1307991071363,1322204083200)),
            (B,F(1746742877029,1762938777600))):
    assert max(bound(A,c,d) for c,d in product(range(2),range(18)))==f<1
assert bound(E,1,0)==F(499123558173767,477315674035200)>1
h=[F(1)]+[F(0)]*18
for p in ps:
    for j in range(18,0,-1):
        h[j]+=h[j-1]/p
assert len(ps)==23 and h[18]<F(8,10**61)

X=10**8
assert [(c,d) for c,d in product(range(19),repeat=2)
        if c%2==1 and d%18==4 and 3**(8*c)>=X>=3**(4*c)
        and 5**(3*d)>=X>=5**(2*d)]==[(3,4)]
S=3**3+5**4
p,r=11471,11483
assert all(fac(t)=={t:1} and t%4==3 for t in (p,r))
assert S+p*r==131722145==2301**2+11244**2+3+5
g=7891**2+8334**2
assert fac(g)=={g:1} and g%4==1 and S+g==131724089
assert all(X<n<=2*X and n%216==161 for n in (S+p*r,S+g))
print("20482 certified; 20483 unresolved:",bad)
