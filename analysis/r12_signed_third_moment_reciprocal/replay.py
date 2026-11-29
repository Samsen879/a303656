from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

S = (7,19,31,11,71)
P = (43,127,211,631,883)
n = 566731091

def order(a,p):
    return next(j for j in range(1,p) if pow(a,j,p)==1)

orders = {p:(order(9,p),order(5**18,p)) for p in S+P}
assert [orders[p] for p in P] == [(21,7),(63,7),(105,35),(315,35),(63,7)]
assert n%216==11 and all(n%p==3 for p in S)

def label(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

J = [(c,d) for c,d in product(range(2),range(18))
     if (1,2,2,0,1,2,0,0)[(n-3**c-5**d)%8]
     and ((n-5**d)%3 or (n-5**d)%27 in (9,18))]
seed = {(c,d):[(u,v) for u,v in product(range(315),range(5))
               if all(label(c,d,u,v,p)!=3 for p in S)] for c,d in J}
c,d = min(J,key=lambda x:(-len(seed[x]),x))
assert (c,d,len(seed[c,d]))==(0,5,1341)
table = [tuple(label(c,d,u,v+5*j,p) for p in P)
         for u,v in seed[c,d] for j in range(7)]

def edges(group,A,B,C):
    if C is None:
        if A is None:
            return len(group)**3
        a = Counter(A[i] for i in group)
        if B is None:
            return len(group)*sum(n*n for n in a.values())
        b = Counter(B[i] for i in group)
        return sum(a[A[i]]*b[B[i]] for i in group)
    ab = Counter()
    ac,bc = defaultdict(Counter),defaultdict(Counter)
    for i in group:
        a,b,c = A[i],B[i],C[i]
        ab[a,b] += 1
        ac[a][c] += 1
        bc[b][c] += 1
    result = 0
    for (a,b),n in ab.items():
        x,y = ac[a],bc[b]
        if len(x)>len(y):
            x,y = y,x
        result += n*sum(v*y.get(k,0) for k,v in x.items())
    return result

def moments(Q,T):
    r,N = len(Q),len(T)
    keys = {m:[tuple(t[i] for i in range(r) if m>>i&1) for t in T]
            for m in range(1<<r)}
    groups = {}
    for m,K in keys.items():
        by = defaultdict(list)
        for i,k in enumerate(K):
            by[k].append(i)
        groups[m] = list(by.values())
    pair = sum(prod(p-2 for i,p in enumerate(Q) if not m>>i&1)
               *sum(len(g)**2 for g in groups[m]) for m in keys)
    terms = Counter()
    for pat in product(range(5),repeat=r):
        m,w = [0]*5,1
        for i,j in enumerate(pat):
            m[j] |= 1<<i
            w *= Q[i]-3 if j==0 else -1 if j==4 else 1
        terms[m[4],*sorted(m[1:4],reverse=True)] += w
    cube = 0
    for (D,a,b,c),w in terms.items():
        A,B,C = (keys[k] if k else None for k in (a,b,c))
        cube += w*sum(edges(g,A,B,C) for g in groups[D])
    d = prod(p-1 for p in Q)
    return F(pair*prod(Q),N**2*d**2),F(cube*prod(Q)**2,N**3*d**3),len(terms)

def up(x):
    return (10**15*x.numerator+x.denominator-1)//x.denominator

def atom(p):
    a,b = orders[p]
    h = Counter(label(c,d,u,v,p) for u,v in product(range(a),range(b)))
    return F(max(h.values()),a*b)

for r in (2,5):
    Q,T = P[:r],[z[:r] for z in table]
    delta = prod(F(p-1,p) for p in Q)
    h = min(F(r,7),sum(min(F(1,7),atom(p)/F(1341,1575)) for p in Q))
    lo,hi = (1-h)/delta,1/delta
    M2,M3,size = moments(Q,T)
    v,g = M2-1,M3-3*M2+2
    old = 1+v/lo
    cubic = 1+((lo+hi-1)*v-g)/(lo*hi)
    A = (lo+hi)*M2-lo*hi-M3
    B = lo+hi-lo*hi-M2
    nodes = (lo,A/B,hi)
    sharp = cubic-(A-B)**2/(A*lo*hi)
    weights = []
    for j,x in enumerate(nodes):
        y,z = [t for k,t in enumerate(nodes) if k!=j]
        weights.append((M2-y-z+y*z)/((x-y)*(x-z)))
    assert min(weights)>=0
    assert [sum(w*x**k for w,x in zip(weights,nodes)) for k in range(4)] == [1,1,M2,M3]
    assert sum(w/x for w,x in zip(weights,nodes)) == sharp < old
    if r==2:
        H,X,Y = Counter(T),Counter(t[0] for t in T),Counter(t[1] for t in T)
        N = len(T)
        law = Counter(N-X[t]-Y[z]+H[t,z]
                      for t,z in product(range(Q[0]),range(Q[1])))
        def moment(k):
            return sum(a*(F(w,N)/delta)**k for w,a in law.items())/prod(Q)
        assert [moment(k) for k in (1,2,3)] == [1,M2,M3]
        assert moment(-1)<=sharp
        print("exact two-row:",up(moment(-1)))
    gain = (old-sharp)/(old-1)
    print(r,size,up(sharp),up(cubic),up(old),
          10**4*gain.numerator//gain.denominator)

A = [F(1,2),F(5,4),F(5,4)]
B = [F(3,2),F(3,4),F(3,4)]
def em(L,k):
    return sum((x-1)**k for x in L)/3
assert em(A,1)==em(B,1)==0 and em(A,2)==em(B,2)==F(1,8)
assert em(A,3)==-F(1,32) and em(B,3)==F(1,32)
bad = 1+(em(A,2)-em(B,3))/F(3,4)
actual = sum(1/x for x in A)/3
assert bad==F(9,8)<actual==F(6,5)
print("mixed-sign control:",bad,actual)
