from array import array
from collections import defaultdict
from math import gcd, isqrt

B,Y=10**9,5_000_000
S=array('H',[0])*(Y+1)
for p in range(2,isqrt(Y)+1):
    if not S[p]:
        for j in range(p*p,Y+1,p):
            if not S[j]: S[j]=p

def fac(n):
    f={}
    while n>1:
        p=S[n] or n
        f[p]=f.get(p,0)+1
        n//=p
    return f

def order(z,p,m,F):
    o=p-1
    for q in F:
        while o%q==0 and pow(z,o//q,p)==1: o//=q
    return p*o if p!=m and pow(z,o,m)!=1 else o

R={}
for p in range(5,Y+1,2):
    if S[p]: continue
    m=p if p%4==3 else p*p
    F=fac(p-1)
    a=order(3,p,m,F)
    b=1 if p==5 else order(5,p,m,F)
    a//=gcd(a,2)
    b//=gcd(b,18)
    L=p if a%p==0 or b%p==0 else max(
        (q for q in F if a%q==0 or b%q==0),default=1)
    if p>=L*L:
        R[p]=(m,a,b,(fac(a),fac(b)))

def peel(R,rev=False):
    C=set(R)
    record=[]
    while True:
        H=defaultdict(set)
        top={}
        for p in C:
            for j,F in enumerate(R[p][3]):
                for l,e in F.items():
                    H[j,l,e].add(p)
                    top[j,l]=max(e,top.get((j,l),0))
        G=sorted(((j,l,e) for (j,l),e in top.items() if len(H[j,l,e])<l),
                 reverse=rev)
        if not G: break
        for j,l,e in G:
            U=H[j,l,e]&C
            if U:
                record.append((j,l,e,U))
                C-=U
    old=set(C)
    depth={}
    def put(p):
        for j,F in enumerate(R[p][3]):
            for l,e in F.items(): depth[j,l]=max(e,depth.get((j,l),0))
    for p in old: put(p)
    for j,l,e,U in reversed(record):
        assert 0<len(U)<l and not old&U and depth.get((j,l),0)<e
        for p in U:
            assert R[p][3][j][l]==e
            put(p)
        old|=U
    assert old==set(R)
    return C

def ceil(n,d): return (n+d-1)//d

def cycle(z,m,k):
    A=[pow(z,j,m) for j in range(k)]
    assert len(set(A))==k and pow(z,k,m)==1
    return A

for y,expected in ((12251,(245,51,492108312,460954395)),
                   (10**6,(12204,5075,993321915,909342383)),
                   (Y,(53474,23793,1081137075,997157543))):
    P={p:r for p,r in R.items() if p<=y}
    C=peel(P)
    assert C==peel(P,True)
    coarse=sum(ceil(B,max(P[p][1:3])) for p in C)
    F=[[coarse]*18 for _ in range(2)]
    for p in C:
        if p>6000: continue
        m,a,b,_=P[p]
        U,V=cycle(9,m,a),cycle(5**18,m,b)
        mask=(1<<m)-1
        for c in range(2):
            X=sum(1<<(3**c*u%m) for u in U)
            for d in range(18):
                Z=sum(1<<(-pow(5,d,m)*v%m) for v in V)
                h=max((X & ((Z<<t | Z>>(m-t)) & mask)).bit_count()
                      for t in range(m))
                F[c][d]+=ceil(B*h,a*b)-ceil(B,max(a,b))
    assert (len(P),len(C),coarse,max(map(max,F)))==expected
    assert max((s,c,d) for c in range(2) for d,s in enumerate(F[c]))==(expected[-1],1,0)
    print(y,expected)
    for d in range(18): print(d,F[0][d],F[1][d])
