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
assert (DA,DB,GA,GB) == (16,144,2,18)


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


def norm_counts(m):
    square = [j*j%m for j in range(m)]
    return Counter((x+y)%m for x in square for y in square)


n64,n27 = norm_counts(64),norm_counts(27)
wm = [n64[t%64]*n27[t%27] for t in range(CORE)]
assert sum(wm) == CORE**2
core_labels = [(i%GA*GB+j%GB,
                (pow(3,i+DA,CORE)+pow(5,j,CORE))%CORE)
               for i in range(DA) for j in range(DB)]


@lru_cache(None)
def weights(n):
    z = [0]*len(phases)
    for j,s in core_labels:
        z[j] += wm[(n-s)%CORE]
    return tuple(F(w,CORE*DA*DB) for w in z)


def labels(ps):
    da,db = lcm(*(a[p] for p in ps)),lcm(*(b[p] for p in ps))
    assert da*db*prod(p+1 for p in ps) < 2**63
    rows = {}
    for p in ps:
        x = np.array([pow(3,DA*(u%a[p]),p) for u in range(da)],dtype=np.int64)
        y = np.array([pow(5,DB*(v%b[p]),p) for v in range(db)],dtype=np.int64)
        aa = np.outer([pow(3,i,p) for i,j in phases],x)
        bb = np.outer([pow(5,j,p) for i,j in phases],y)
        rows[p] = (aa[:,:,None]+bb[:,None,:])%p
    return da*db,rows


def block_exact(n,data):
    count,rows = data
    w = np.ones_like(next(iter(rows.values())))
    for p,row in rows.items():
        w *= p+1-p*(row==n%p)
    den = count*prod(rows)
    return [F(int(v),den) for v in w.sum(axis=(1,2),dtype=np.int64)]


def powers(a):
    x = 1
    while x <= 2*X:
        yield x
        x *= a


def gaussian(ns):
    r = [0]*(2*X+1)
    for a in range(isqrt(2*X)+1):
        for b in range(isqrt(2*X-a*a)+1):
            r[a*a+b*b] += (1+(a!=0))*(1+(b!=0))
    labels = Counter(a+b for a in powers(3) for b in powers(5) if a+b<=2*X)
    return [sum(w*r[n-s] for s,w in labels.items() if n>=s) for n in ns]


def logbounds(a):
    z = F(a-1,a+1)
    v = 2*sum(z**(2*j+1)/(2*j+1) for j in range(50))
    return v,v+2*z**101/(101*(1-z*z))


def at(a):
    v = sum(F((-1)**j,(2*j+1)*a**(2*j+1)) for j in range(40))
    return v,v+F(1,81*a**81)


lo,hi = logbounds(2)
c,d = logbounds(3)
e,f = logbounds(5)
U0,U1 = c*e/(15*hi)**2,d*f/(15*lo)**2
a0,a1 = at(5)
b0,b1 = at(239)
P0,P1 = 16*a0-4*b1,16*a1-4*b0


def out(l,h):
    return (l*SCALE).__floor__(),(h*SCALE).__ceil__()


def error(G,L,U):
    lo=hi=F(0)
    for g,l,h in zip(G,L,U):
        a,b = U0*g-P1*h,U1*g-P0*l
        lo += 0 if a<=0<=b else min(a*a,b*b)
        hi += max(a*a,b*b)
    return out(lo/len(G),hi/len(G))


@lru_cache(None)
def factors(n):
    ans = []
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            ans.append(d)
            while n%d==0:
                n//=d
    if n>1:
        ans.append(n)
    return tuple(ans)


def primitive_logs(p):
    d = p-1
    g = next(g for g in range(2,p)
             if all(pow(g,d//l,p)!=1 for l in factors(d)))
    logs = np.zeros(p,dtype=np.int64)
    t = 1
    for j in range(d):
        logs[t] = j
        t = t*g%p
    assert t==1
    return logs


IS = np.array([i for i,j in phases],dtype=np.int64)
JS = np.array([j for i,j in phases],dtype=np.int64)


def single(p,ns):
    logs = primitive_logs(p)
    d = p-1
    ia,ib = gcd(DA*int(logs[3]),d),gcd(DB*int(logs[5]),d)
    ga = gcd(ia,ib)
    assert GA%gcd(DA,d//gcd(int(logs[3]),d))==0
    assert GB%gcd(DB,d//gcd(int(logs[5]),d))==0
    keys = logs[2:]%ia*ib+logs[p-1:1:-1]%ib
    if ia*ib <= 4*p:
        count = np.bincount(keys,minlength=ia*ib)
        ids = np.flatnonzero(count)
        values = count[ids]
    else:
        ids,values = np.unique(keys,return_counts=True)
        count = None

    la,lb = IS*logs[3],JS*logs[5]
    n = np.array(ns,dtype=np.int64)%p
    t = logs[n,None]
    key = (la-t)%ia*ib+(lb-t)%ib
    if count is None:
        where = np.minimum(np.searchsorted(ids,key),len(ids)-1)
        c = np.where(ids[where]==key,values[where],0)
    else:
        c = count[key]
    zero = np.where((la-lb+d//2)%ga==0,d//lcm(ia,ib),0)
    c[n==0,:] = zero

    mx = np.zeros(ga,dtype=np.int64)
    np.maximum.at(mx,(ids//ib-ids%ib)%ga,values)
    cap = np.maximum(zero,mx[(la-lb)%ga])
    den = (d//ia)*(d//ib)
    weighted = (p+1)*den
    assert p*min(d//ia,d//ib)*R+weighted < 2**63
    if p in (79,859,35771):
        i,j = phases[19]
        v = {pow(5,j+DB*k,p) for k in range(d//ib)}
        for k,test in enumerate(ns[:3]):
            ref = sum((test-pow(3,i+DA*u,p))%p in v for u in range(d//ia))
            assert ref==c[k,19]
        ref0 = sum((-pow(3,i+DA*u,p))%p in v for u in range(d//ia))
        assert ref0==zero[19]
        if p<1000:
            cnt = Counter((pow(3,i+DA*u,p)+b)%p
                          for u in range(d//ia) for b in v)
            assert max(cnt.values())==cap[19]
    num = c*p*R
    return ((num+weighted-1)//weighted,num//weighted,
            (cap*p*R+weighted-1)//weighted,(d//ia,d//ib),(c*R+den-1)//den)


def full_components(orders):
    parent = {p:p for p in orders}
    first = {}

    def root(p):
        while parent[p]!=p:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p

    for p,o in orders.items():
        for axis,x in enumerate(o):
            for l in factors(x):
                y = first.setdefault((axis,l),p)
                parent[root(p)] = root(y)
    groups = {}
    for p in orders:
        groups.setdefault(root(p),[]).append(p)
    return max(groups.values(),key=len),len(groups)


def best_threshold(lower,dplus):
    # Examine left limits at breakpoints, and the limit at infinity.
    d = F(dplus,SCALE)
    before = 0
    lo=hi=F(1)
    for x,k in sorted(Counter(lower).items()):
        if x>0:
            lo = min(lo,F(before,len(lower))+d/(P1**2*x*x))
            hi = min(hi,F(before,len(lower))+d/(P0**2*x*x))
        before += k
    return out(lo,hi)


ns = list(range(X+1+(11-X-1)%SLICE,2*X+1,SLICE))
G = gaussian(ns)
FULL = inert(35801)
TAIL = tuple(p for p in FULL if p not in P)
assert (len(FULL),len(P),len(TAIL),sum(TAIL)) == (1913,10,1903,32204769)
shape = (len(ns),len(phases))
sums = np.zeros(shape,dtype=np.int64)
biggest = np.zeros(shape,dtype=np.int64)
unseen = np.zeros(len(phases),dtype=np.int64)
rawsum = np.zeros(shape,dtype=np.int64)
order_data = {p:(a[p],b[p]) for p in P}
for p in TAIL:
    hi,lo,cap,oo,raw = single(p,ns)
    rawsum += raw
    sums += hi
    biggest = np.maximum(biggest,lo)
    unseen += cap
    order_data[p] = oo

large,ncomps = full_components(order_data)
lA,lB = (lcm(*(order_data[p][j] for p in large)) for j in (0,1))
print("rows, tail, components, largest and period digits:",
      len(FULL),len(TAIL),ncomps,len(large),len(str(lA)),len(str(lB)))
print("observed sum and unobserved cap ranges x1e9:",
      int(sums.min()),int(sums.max()),int(unseen.min()),int(unseen.max()))

data = [labels(C) for C in COMP]
PB = prod(1+F(1,p) for p in P)
PT = prod(1+F(1,p) for p in TAIL)


@lru_cache(None)
def prefix(n):
    c = [F(1)]*len(phases)
    for pack in data:
        c = [a*b for a,b in zip(c,block_exact(n,pack))]
    return [x/PB for x in c]


def envelope(unknown):
    L,U,relax = [],[],[]
    sharp,cells = 0,0
    for k,n in enumerate(ns):
        w = weights(n%CORE)
        core = prefix(n)
        caps = unseen if unknown else sums[k]
        lost = [F(int(a),R) for a in caps]
        kept = [f if unknown else min(f,1-F(int(t),R))
                for f,t in zip(core,biggest[k])]
        L.append(PB*PT*sum(v*max(0,f-x) for v,f,x in zip(w,core,lost)))
        U.append(PB*PT*sum(v*u for v,u in zip(w,kept)))
        if not unknown:
            rr = [F(int(s),R) for s in rawsum[k]]
            assert max(rr)<1
            cells += sum(v>0 for v in w)
            sharp += sum(v>0 and s<=f for v,f,s in zip(w,core,rr))
            delta = F(len(TAIL),R)
            # Upper bound on the feasible disjoint-coupling profile.
            relax.append(PB*PT*sum(
                v*min(f,max(0,f-x+delta+max(0,s-f)))
                for v,f,x,s in zip(w,core,lost,rr)))
    return L,U,relax,sharp,cells


print("window N and raw G2:",len(ns),sum(g*g for g in G))
for unknown in (False,True):
    L,U,relax,sharp,cells = envelope(unknown)
    D = error(G,L,U)
    print("unobserved?",unknown,"positive lower bounds",sum(x>0 for x in L))
    print("L range x1e15",out(min(L),max(L)),"U range x1e15",out(min(U),max(U)))
    print("D box and optimized direct inf x1e15:",D,best_threshold(L,D[1]))
    print("low counts:",[sum(x<=t for x in L) for t in (F(1,4),F(1,2),F(3,4))])
    dlow = F(error(G,L,L)[0],SCALE)
    assert dlow > P1**2*max(L)**2
    if not unknown:
        print("sharp cells / positive cells",sharp,cells)
        print("relaxed profile max gap above L",
              out(0,max(b-a for a,b in zip(L,relax)))[1])
        drelax = F(error(G,L,relax)[0],SCALE)
        ratio = drelax/(P1**2*max(relax)**2)
        assert ratio>1
        print("marginals-only obstruction ratio x1e15",out(ratio,ratio))
