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
            adjacent = [q for q in sorted(remaining)
                        if gcd(a[p],a[q])>1 or gcd(b[p],b[q])>1]
            block.extend(adjacent)
            remaining.difference_update(adjacent)
        parts.append(tuple(sorted(block)))
    return tuple(parts)


COMP = components(P)
periods = [(lcm(*(a[p] for p in C)),lcm(*(b[p] for p in C))) for C in COMP]
print("prefix components:",list(zip(COMP,periods)))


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
e,five = logbounds(5)
U0,U1 = c*e/(15*hi)**2,d*five/(15*lo)**2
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


NS = list(range(X+1+(11-X-1)%SLICE,2*X+1,SLICE))
G = gaussian(NS)
FULL = inert(35801)
TAIL = tuple(p for p in FULL if p not in P)
assert len(FULL)==1913 and len(TAIL)==1903
cells = [(k,i,w) for k,n in enumerate(NS) for i,w in enumerate(weights(n%CORE)) if w]
N = len(cells)
targets = np.array([NS[k] for k,i,w in cells],dtype=np.int64)
phase_i = np.array([phases[i][0] for k,i,w in cells],dtype=np.int64)
phase_j = np.array([phases[i][1] for k,i,w in cells],dtype=np.int64)


def pow_order(a,p):
    d = p-1
    for l in factors(d):
        while d%l==0 and pow(a,d//l,p)==1:
            d//=l
    return d


central_A,central_B = periods[0]
orders = {p:(pow_order(pow(3,DA,p),p),pow_order(pow(5,DB,p),p)) for p in TAIL}
pattern = {p:(gcd(central_A,a),gcd(central_B,b)) for p,(a,b) in orders.items()}
eligible = [p for p in TAIL if 1<prod(pattern[p])<=441]
AUDIT = set(eligible[:12])
assert 127 in AUDIT
print("audit primes",tuple(sorted(AUDIT)))
print("eligible/omitted coupled",
      len(eligible),sum(prod(g)>1 for g in pattern.values())-len(eligible))


def prefix_data():
    f = [[None]*N for c in COMP]
    W = np.empty((N,central_A,central_B),dtype=np.int32)
    offset = 0
    blocks = [labels(C) for C in COMP]
    den = [states*prod(p+1 for p in rows) for states,rows in blocks]
    assert prod(p+1 for p in COMP[0]) < 2**31
    for n in NS:
        active = [i for i,w in enumerate(weights(n%CORE)) if w]
        for j,(states,rows) in enumerate(blocks):
            ww = np.ones_like(next(iter(rows.values()))[active])
            for p,row in rows.items():
                ww *= p+1-p*(row[active]==n%p)
            if j==0:
                W[offset:offset+len(active)] = ww
            f[j][offset:offset+len(active)] = [F(int(v),den[j])
                                              for v in ww.sum(axis=(1,2))]
        offset += len(active)
    return f,W,den[0]


f,W,WC = prefix_data()
mask_f = {}
for mask in range(1<<len(COMP)):
    z = [prod(f[j][k] for j in range(len(COMP)) if mask>>j&1) for k in range(N)]
    mask_f[mask] = np.array([(v*R).__ceil__() for v in z],dtype=np.int64)


class Cyclo:
    def __init__(self,p,logs,ia,ib):
        self.p,self.ia,self.ib = p,ia,ib
        keys = logs[2:]%ia*ib+logs[p-1:1:-1]%ib
        if ia*ib<=4*p:
            self.count = np.bincount(keys,minlength=ia*ib)
        else:
            self.count = None
            self.addr,self.val = np.unique(keys,return_counts=True)

    def hits(self,A,B,t,n):
        p,ia,ib = self.p,self.ia,self.ib
        k = (A-t)%ia*ib+(B-t)%ib
        if self.count is None:
            idx = np.minimum(np.searchsorted(self.addr,k),len(self.addr)-1)
            c = np.where(self.addr[idx]==k,self.val[idx],0)
        else:
            c = self.count[k]
        z = n==0
        if np.any(z):
            ix = (A[z]-B[z]+(p-1)//2)%gcd(ia,ib)==0
            c[z] = np.where(ix,(p-1)//lcm(ia,ib),0)
        return c


def dot_overlap(p,g,logs,la,lb,t,n,project,a,b):
    u,v = g
    ia,ib = (p-1)//a*u,(p-1)//b*v
    row = Cyclo(p,logs,ia,ib)
    A0 = np.repeat(np.arange(u,dtype=np.int64),v)*DA*logs[3]
    B0 = np.tile(np.arange(v,dtype=np.int64),u)*DB*logs[5]
    chunk = max(1,400000//(u*v))
    nums = []
    for i in range(0,N,chunk):
        s = slice(i,i+chunk)
        hits = row.hits(la[s,None]+A0,lb[s,None]+B0,t[s,None],n[s])
        nums.extend((hits*project[s]).sum(axis=1,dtype=np.int64))
    den = WC*(a//u)*(b//v)
    if p==127:
        assert (a,b)==g
        for k in range(3):
            c,d = int(phase_i[k]),int(phase_j[k])
            A = np.array([pow(3,c+DA*j,p) for j in range(central_A)])
            B = np.array([pow(5,d+DB*j,p) for j in range(central_B)])
            literal = int(W[k][(A[:,None]+B[None,:])%p==int(n[k])].sum())
            assert literal==nums[k]
        print("weighted overlap at p=127",F(int(nums[0]),den))
    return np.array([(int(x)*R*p+(p+1)*den-1)//((p+1)*den)
                     for x in nums],dtype=np.int64)


def accumulate():
    sums = np.zeros((4,N),dtype=np.int64)
    biggest = np.zeros(N,dtype=np.int64)
    rawsum = np.zeros(N,dtype=np.int64)
    corrections,by_pattern = {},{}
    for p,g in pattern.items():
        by_pattern.setdefault(g,[]).append(p)
    for g,ps in by_pattern.items():
        u,v = g
        use = 1<u*v<=441
        projection = (W.reshape(N,central_A//u,u,central_B//v,v)
                      .sum(axis=(1,3)).reshape(N,u*v)) if use else None
        for p in ps:
            a,b = orders[p]
            logs = primitive_logs(p)
            assert (p-1)//gcd(DA*int(logs[3]),p-1)==a
            assert (p-1)//gcd(DB*int(logs[5]),p-1)==b
            la,lb = phase_i*logs[3],phase_j*logs[5]
            n = targets%p
            t = logs[n]
            h = Cyclo(p,logs,(p-1)//a,(p-1)//b).hits(la,lb,t,n)
            den = (p+1)*a*b
            assert p*min(a,b)*R+den<2**63
            up = (h*p*R+den-1)//den
            biggest = np.maximum(biggest,h*p*R//den)
            sums[0] += up
            rawsum += (h*R+a*b-1)//(a*b)
            mask = sum(1<<j for j,(c,d) in enumerate(periods)
                       if gcd(a,c)==gcd(b,d)==1)
            free = (up*mask_f[mask]+R-1)//R
            sums[1] += free
            weighted = free
            if use:
                assert WC*min(a//u,b//v)<2**63
                z = dot_overlap(p,g,logs,la,lb,t,n,projection,a,b)
                weighted = np.minimum(free,(z*mask_f[mask]+R-1)//R)
                corrections[p] = (free-weighted).astype(np.int32)
            sums[2] += weighted if p in AUDIT else free
            sums[3] += weighted
    return sums,biggest,rawsum,corrections


loss,biggest,rawsum,corrections = accumulate()
C = prod(1+F(1,p) for p in FULL)
FINE = 10**30
C0,C1 = F((C*FINE).__floor__(),FINE),F((C*FINE).__ceil__(),FINE)
U0,U1 = F((U0*FINE).__floor__(),FINE),F((U1*FINE).__ceil__(),FINE)
P0,P1 = F((P0*FINE).__floor__(),FINE),F((P1*FINE).__ceil__(),FINE)
L = [[F(0)]*len(NS) for _ in range(4)]
U = [F(0)]*len(NS)
relax = U.copy()
for j,(k,i,w) in enumerate(cells):
    f0 = prod(f[s][j] for s in range(len(COMP)))
    U[k] += w*min(f0,1-F(int(biggest[j]),R))
    raw = F(int(rawsum[j]),R)
    assert raw<1
    cap = F(int(loss[0,j]),R)
    relax[k] += w*min(f0,max(0,f0-cap+F(len(TAIL),R)+max(0,raw-f0)))
    for t in range(4):
        L[t][k] += w*max(0,f0-F(int(loss[t,j]),R))
U = [C1*x for x in U]
relax = [C1*x for x in relax]
L = [[C0*x for x in row] for row in L]


def threshold(L,d):
    k = 0
    z = (F(1),F(1))
    for x,repeat in sorted(Counter(L).items()):
        if x>0:
            z = tuple(min(y,F(k,len(L))+F(d,SCALE)/(p*p*x*x))
                      for y,p in zip(z,(P1,P0)))
        k += repeat
    return out(*z)


print("window N, raw G2",len(G),sum(g*g for g in G))
for j,A in enumerate(L):
    D = error(G,A,U)
    crit = max(x*x*sum(y>=x for y in A) for x in A)/len(A)
    print("lane",j,"D",D,"direct",threshold(A,D[1]),
          "critical D",out(crit*P0**2,crit*P1**2),
          "rejects old disjoint",sum(x>y for x,y in zip(A,relax)))


def by_count(count):
    delta = np.zeros(N,dtype=np.int64)
    for p in sorted(corrections)[:count]:
        delta += corrections[p]
    l = [F(0)]*len(NS)
    for j,(k,i,w) in enumerate(cells):
        f0 = prod(f[s][j] for s in range(len(COMP)))
        l[k] += w*max(0,f0-F(int(loss[1,j]-delta[j]),R))
    l = [C0*x for x in l]
    return threshold(l,error(G,l,U)[1])


low,high = 0,len(corrections)
assert by_count(low)[0]==SCALE and by_count(high)[1]<SCALE
while low+1<high:
    mid = (low+high)//2
    v = by_count(mid)
    if v[1]<SCALE:
        high = mid
    elif v[0]==SCALE:
        low = mid
    else:
        raise ArithmeticError("increase rounding precision")
print("first passing ordered prefix",high,sorted(corrections)[high-1],
      by_count(high-1),by_count(high))
