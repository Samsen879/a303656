from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod

import numpy as np

X, CORE, SLICE = 2**15, 64*27, 216
SCALE, R = 10**15, 10**9


def inert(Y):
    return tuple(p for p in range(7,Y+1,4)
                 if all(p%d for d in range(2,isqrt(p)+1)))


def order(a,m):
    seen,x,i = {},1%m,0
    while x not in seen:
        seen[x] = i
        x,i = a*x%m,i+1
    return i-seen[x]


P = inert(71)
DA,DB = order(3,CORE),order(5,CORE)
A = {p:order(3,p) for p in P}
B = {p:order(5,p) for p in P}
a = {p:A[p]//gcd(A[p],DA) for p in P}
b = {p:B[p]//gcd(B[p],DB) for p in P}
GA,GB = gcd(DA,lcm(*A.values())),gcd(DB,lcm(*B.values()))
phases = tuple(product(range(GA),range(GB)))
assert (DA,DB,GA,GB)==(16,144,2,18)


def components(ps):
    remaining = set(ps)
    parts = []
    while remaining:
        block = [min(remaining)]
        remaining.remove(block[0])
        for p in block:
            adj = [q for q in sorted(remaining)
                   if gcd(a[p],a[q])>1 or gcd(b[p],b[q])>1]
            block.extend(adj)
            remaining.difference_update(adj)
        parts.append(tuple(sorted(block)))
    return tuple(parts)


COMP = components(P)
periods = [(lcm(*(a[p] for p in c)),lcm(*(b[p] for p in c))) for c in COMP]


def norm_counts(m):
    square = [j*j%m for j in range(m)]
    return Counter((x+y)%m for x in square for y in square)


n64,n27 = norm_counts(64),norm_counts(27)
wm = [n64[t%64]*n27[t%27] for t in range(CORE)]
assert sum(wm)==CORE**2
core_labels = [(i%GA*GB+j%GB,(pow(3,i+DA,CORE)+pow(5,j,CORE))%CORE)
               for i in range(DA) for j in range(DB)]


@lru_cache(None)
def weights(n):
    z = [0]*len(phases)
    for j,s in core_labels:
        z[j] += wm[(n-s)%CORE]
    return tuple(F(w,CORE*DA*DB) for w in z)


def labels(ps):
    da,db = lcm(*(a[p] for p in ps)),lcm(*(b[p] for p in ps))
    assert da*db*prod(p+1 for p in ps)<2**63
    rows = {}
    for p in ps:
        x = np.array([pow(3,DA*(u%a[p]),p) for u in range(da)],dtype=np.int64)
        y = np.array([pow(5,DB*(v%b[p]),p) for v in range(db)],dtype=np.int64)
        aa = np.outer([pow(3,i,p) for i,j in phases],x)
        bb = np.outer([pow(5,j,p) for i,j in phases],y)
        rows[p] = (aa[:,:,None]+bb[:,None,:])%p
    return da*db,rows


def powers(a):
    x=1
    while x<=2*X:
        yield x
        x*=a


def gaussian(ns):
    r=[0]*(2*X+1)
    for a in range(isqrt(2*X)+1):
        for b in range(isqrt(2*X-a*a)+1):
            r[a*a+b*b]+=(1+(a!=0))*(1+(b!=0))
    counts=Counter(a+b for a in powers(3) for b in powers(5) if a+b<=2*X)
    return [sum(w*r[n-s] for s,w in counts.items() if n>=s) for n in ns]


def logbounds(a):
    z=F(a-1,a+1)
    v=2*sum(z**(2*j+1)/(2*j+1) for j in range(50))
    return v,v+2*z**101/(101*(1-z*z))


def at(a):
    v=sum(F((-1)**j,(2*j+1)*a**(2*j+1)) for j in range(40))
    return v,v+F(1,81*a**81)


lo,hi=logbounds(2)
c,d=logbounds(3)
e,f=logbounds(5)
U0,U1=c*e/(15*hi)**2,d*f/(15*lo)**2
a0,a1=at(5)
b0,b1=at(239)
P0,P1=16*a0-4*b1,16*a1-4*b0


def out(l,h):
    return (l*SCALE).__floor__(),(h*SCALE).__ceil__()


def error(G,L,U):
    lo=hi=F(0)
    for g,l,h in zip(G,L,U):
        a,b=U0*g-P1*h,U1*g-P0*l
        lo+=0 if a<=0<=b else min(a*a,b*b)
        hi+=max(a*a,b*b)
    return out(lo/len(G),hi/len(G))


@lru_cache(None)
def factors(n):
    ans=[]
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            ans.append(d)
            while n%d==0:
                n//=d
    if n>1:
        ans.append(n)
    return tuple(ans)


def primitive_logs(p):
    d=p-1
    g=next(g for g in range(2,p) if all(pow(g,d//l,p)!=1 for l in factors(d)))
    logs=np.zeros(p,dtype=np.int64)
    t=1
    for j in range(d):
        logs[t]=j
        t=t*g%p
    assert t==1
    return logs


NS=list(range(X+1+(11-X-1)%SLICE,2*X+1,SLICE))
G=gaussian(NS)
FULL=inert(35801)
TAIL=tuple(p for p in FULL if p not in P)
assert (len(FULL),len(TAIL))==(1913,1903)
cells=[(k,i,w) for k,n in enumerate(NS) for i,w in enumerate(weights(n%CORE)) if w]
N=len(cells)
targets=np.array([NS[k] for k,i,w in cells],dtype=np.int64)
phase_i=np.array([phases[i][0] for k,i,w in cells],dtype=np.int64)
phase_j=np.array([phases[i][1] for k,i,w in cells],dtype=np.int64)


def pow_order(a,p):
    d=p-1
    for l in factors(d):
        while d%l==0 and pow(a,d//l,p)==1:
            d//=l
    return d


central_A,central_B=periods[0]
orders={p:(pow_order(pow(3,DA,p),p),pow_order(pow(5,DB,p),p)) for p in TAIL}
pattern={p:(gcd(central_A,a),gcd(central_B,b)) for p,(a,b) in orders.items()}


def prefix_data():
    f=[[None]*N for c in COMP]
    W=np.empty((N,central_A,central_B),dtype=np.int32)
    offset=0
    blocks=[labels(C) for C in COMP]
    den=[states*prod(p+1 for p in rows) for states,rows in blocks]
    assert prod(p+1 for p in COMP[0])<2**31
    for n in NS:
        active=[i for i,w in enumerate(weights(n%CORE)) if w]
        for j,(_,rows) in enumerate(blocks):
            ww=np.ones_like(next(iter(rows.values()))[active])
            for p,row in rows.items():
                ww*=p+1-p*(row[active]==n%p)
            if j==0:
                W[offset:offset+len(active)]=ww
            f[j][offset:offset+len(active)]=[F(int(v),den[j])
                                            for v in ww.sum(axis=(1,2))]
        offset+=len(active)
    return f,W,den[0]


f,W,WC=prefix_data()
mask_f={}
for mask in range(1<<len(COMP)):
    z=[prod(f[j][k] for j in range(len(COMP)) if mask>>j&1) for k in range(N)]
    mask_f[mask]=np.array([(v*R).__ceil__() for v in z],dtype=np.int64)


class Cyclo:
    def __init__(self,p,logs,ia,ib):
        self.p,self.ia,self.ib=p,ia,ib
        keys=logs[2:]%ia*ib+logs[p-1:1:-1]%ib
        if ia*ib<=4*p:
            self.count=np.bincount(keys,minlength=ia*ib)
        else:
            self.count=None
            self.addr,self.val=np.unique(keys,return_counts=True)

    def hits(self,A,B,t,n):
        p,ia,ib=self.p,self.ia,self.ib
        key=(A-t)%ia*ib+(B-t)%ib
        if self.count is None:
            idx=np.minimum(np.searchsorted(self.addr,key),len(self.addr)-1)
            c=np.where(self.addr[idx]==key,self.val[idx],0)
        else:
            c=self.count[key]
        z=n==0
        if np.any(z):
            ix=(A[z]-B[z]+(p-1)//2)%gcd(ia,ib)==0
            c[z]=np.where(ix,(p-1)//lcm(ia,ib),0)
        return c


def dot_overlap(p,g,logs,la,lb,t,n,project,a,b):
    u,v=g
    row=Cyclo(p,logs,(p-1)//a*u,(p-1)//b*v)
    A0=np.repeat(np.arange(u,dtype=np.int64),v)*DA*logs[3]
    B0=np.tile(np.arange(v,dtype=np.int64),u)*DB*logs[5]
    chunk=max(1,400000//(u*v))
    nums=[]
    for i in range(0,N,chunk):
        s=slice(i,i+chunk)
        hits=row.hits(la[s,None]+A0,lb[s,None]+B0,t[s,None],n[s])
        nums.extend((hits*project[s]).sum(axis=1,dtype=np.int64))
    private=(a//u)*(b//v)
    den=(p+1)*WC*private
    up=np.array([(int(x)*R*p+den-1)//den for x in nums],dtype=np.int64)
    return up,nums,private


def accumulate():
    sums=np.zeros(N,dtype=np.int64)
    biggest=np.zeros(N,dtype=np.int64)
    tilt={}
    wtotal=W.sum(axis=(1,2),dtype=np.int64)
    allmask=(1<<len(COMP))-1
    by_pattern={}
    for p,g in pattern.items():
        by_pattern.setdefault(g,[]).append(p)
    for g,ps in by_pattern.items():
        u,v=g
        use=1<u*v<=441
        project=(W.reshape(N,central_A//u,u,central_B//v,v)
                 .sum(axis=(1,3)).reshape(N,u*v)) if use else None
        for p in ps:
            a,b=orders[p]
            logs=primitive_logs(p)
            assert GA%gcd(DA,pow_order(3,p))==0
            assert GB%gcd(DB,pow_order(5,p))==0
            la,lb=phase_i*logs[3],phase_j*logs[5]
            n=targets%p
            t=logs[n]
            h=Cyclo(p,logs,(p-1)//a,(p-1)//b).hits(la,lb,t,n)
            den=(p+1)*a*b
            assert p*min(a,b)*R+den<2**63
            up=(h*p*R+den-1)//den
            biggest=np.maximum(biggest,h*p*R//den)
            mask=sum(1<<j for j,(c,d) in enumerate(periods)
                     if gcd(a,c)==gcd(b,d)==1)
            free=(up*mask_f[mask]+R-1)//R
            weighted=free
            if mask==allmask:
                tilt[p]=h*p*R//den
            if use:
                assert WC*min(a//u,b//v)<2**63
                z,nums,private=dot_overlap(p,g,logs,la,lb,t,n,project,a,b)
                weighted=np.minimum(free,(z*mask_f[mask]+R-1)//R)
                if mask==allmask-1:
                    tilt[p]=np.array([(int(x)*p*R)//((p+1)*private*int(y))
                                      for x,y in zip(nums,wtotal)],dtype=np.int64)
            sums+=weighted
    return sums,biggest,tilt


loss,biggest,tilt=accumulate()

owned=[{} for _ in range(2)]
for j,period in enumerate(periods):
    for axis,n in enumerate(period):
        for l in factors(n):
            power=l
            while n%(power*l)==0:
                power*=l
            assert l not in owned[axis]
            owned[axis][l]=(j,power)


def support(p):
    keys=set()
    for axis,n in enumerate(orders[p]):
        for l in factors(n):
            j,power=owned[axis].get(l,(-1,1))
            if j>=0:
                keys.add((2,j))
            if n%(power*l)==0:
                keys.add((axis,l))
    return keys


blocks=[]
reads=[]
for p in sorted(tilt):
    used=support(p)
    for j,s in enumerate(reads):
        if not used&s:
            reads[j].update(used)
            blocks[j].append(p)
            break
    else:
        reads.append(used)
        blocks.append([p])

print("tilted eligible, blocks, largest",len(tilt),len(blocks),max(map(len,blocks)))
correction=np.zeros(N,dtype=np.int64)
best=np.full(N,R,dtype=np.int64)
for block in blocks:
    Qlo=np.full(N,R,dtype=np.int64)
    Qhi=Qlo.copy()
    mass=np.zeros(N,dtype=np.int64)
    for p in block:
        e=tilt[p]
        mass+=e
        Qlo=Qlo*(R-e)//R
        Qhi=(Qhi*(R-e)+R-1)//R
    correction+=np.maximum(0,mass+Qlo-R)
    best=np.minimum(best,Qhi)


def pair_upper(block):
    p,q=block
    e,f=tilt[p],tilt[q]
    return R-e-f+np.minimum((e*q+q)//(q+1),(f*p+p)//(p+1))


pair=np.full(N,R,dtype=np.int64)
best_count=0
witness_pair=None
for initial in blocks[:6]:
    chosen=[[p] for p in initial]
    coords=[support(p) for p in initial]
    for p in sorted(set(tilt)-set(initial)):
        used=support(p)
        touched=[j for j,s in enumerate(coords) if used&s]
        if len(touched)==1 and len(chosen[touched[0]])==1:
            j=touched[0]
            chosen[j].append(p)
            coords[j].update(used)
    Q=np.full(N,R,dtype=np.int64)
    for B in chosen:
        factor=R-tilt[B[0]] if len(B)==1 else pair_upper(B)
        Q=(Q*factor+R-1)//R
    improved=np.flatnonzero(Q<best)
    if len(improved) and witness_pair is None:
        k=int(improved[0])
        pairs=[B for B in chosen if len(B)==2 and pair_upper(B)[k]<R-tilt[B[0]][k]]
        assert pairs
        B=pairs[0]
        n,i,w=cells[k]
        witness_pair=(NS[n],phases[i],tuple(B),sorted(support(B[0])&support(B[1])),
                      tuple(int(tilt[p][k]) for p in B),int(pair_upper(B)[k]),
                      int(best[k]),int(Q[k]))
    best_count=max(best_count,sum(len(B)==2 for B in chosen))
    pair=np.minimum(pair,Q)
print("maximum attached pairs, strict paired cells:",best_count,int((pair<best).sum()))
print("native paired control:",witness_pair)

# Independent joint enumeration for the native 79/127 control.
k=next(k for k,(n,i,w) in enumerate(cells) if NS[n]==32843 and phases[i]==(0,0))
p,q=79,127
assert {j for axis,j in support(p)|support(q) if axis==2}=={0}
da=lcm(central_A,orders[p][0],orders[q][0])
db=lcm(central_B,orders[p][1],orders[q][1])
ww=W[k][(np.arange(da)%central_A)[:,None],(np.arange(db)%central_B)[None,:]]
test=[]
for r in (p,q):
    x=np.array([pow(3,DA*u,r) for u in range(da)],dtype=np.int64)
    y=np.array([pow(5,DB*v,r) for v in range(db)],dtype=np.int64)
    test.append((x[:,None]+y[None,:])%r==32843%r)
den=int(ww.sum(dtype=np.int64))
h=[F(int(ww[t].sum(dtype=np.int64)),den) for t in test]
joint=F(int(ww[test[0]&test[1]].sum(dtype=np.int64)),den)
assert all((F(r,r+1)*z*R).__floor__()==tilt[r][k] for r,z in zip((p,q),h))
print("native tilted 79/127 probabilities, joint, covariance",h,joint,joint-prod(h))

C=prod(1+F(1,p) for p in FULL)
FINE=10**30
C0,C1=F((C*FINE).__floor__(),FINE),F((C*FINE).__ceil__(),FINE)
U0,U1=F((U0*FINE).__floor__(),FINE),F((U1*FINE).__ceil__(),FINE)
P0,P1=F((P0*FINE).__floor__(),FINE),F((P1*FINE).__ceil__(),FINE)
L0,L1=[F(0)]*len(NS),[F(0)]*len(NS)
U0v,U1v,U2v=[[F(0)]*len(NS) for _ in range(3)]
for k,(n,i,w) in enumerate(cells):
    f0=prod(f[s][k] for s in range(len(COMP)))
    free=f0-F(int(loss[k]),R)
    L0[n]+=w*max(0,free)
    L1[n]+=w*max(0,free+f0*F(int(correction[k]),R))
    h=min(f0,1-F(int(biggest[k]),R))
    a=min(h,f0*F(int(best[k]),R))
    b=min(a,f0*F(int(pair[k]),R))
    U0v[n]+=w*h
    U1v[n]+=w*a
    U2v[n]+=w*b
L0,L1=([C0*x for x in L] for L in (L0,L1))
U0v,U1v,U2v=([C1*x for x in U] for U in (U0v,U1v,U2v))


def direct(L,d):
    k=0
    z=(F(1),F(1))
    for x,repeat in sorted(Counter(L).items()):
        if x>0:
            z=tuple(min(y,F(k,len(L))+F(d,SCALE)/(p*p*x*x))
                    for y,p in zip(z,(P1,P0)))
        k+=repeat
    return out(*z)


print("real window N, G2:",len(G),sum(g*g for g in G))
print("strict lower, single upper, paired extra:",
      sum(a<b for a,b in zip(L0,L1)),sum(a>b for a,b in zip(U0v,U1v)),
      sum(a>b for a,b in zip(U1v,U2v)))
for j,(L,U) in enumerate(((L0,U0v),(L0,U1v),(L0,U2v),(L1,U0v),(L1,U1v),(L1,U2v))):
    D=error(G,L,U)
    print("lane",j,"D",D,"direct",direct(L,D[1]))
