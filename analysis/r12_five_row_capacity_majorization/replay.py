import numpy as np
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate, product
from math import prod

P, Q = (7,19,31,11,71), (43,127,211,631,883)
M, N = prod(P), 315*35
d0 = F(prod(p-1 for p in P),M)
d5 = prod(F(p-1,p) for p in Q)
K, C = F(15007470831624601,14371504259765625), F(273,10**6)
C0,D,E = (F(x,10**24) for x in
    (271772074279126736580,759407019371064967,291803558458345998))
alpha,beta = E/(1-E),(C0-D)/(1-E)
R = 10**20

def up(x):
    return (x.numerator+x.denominator-1)//x.denominator

def f(x):
    return x/(1+x)

def factor(p,b):
    return 1+(p*b-1)/(p*p*(1-b))

def order(g,p):
    return next(j for j in range(1,p) if pow(g,j,p)==1)

assert [(order(9,p),order(5**18,p)) for p in P+Q] == [
    (3,1),(9,1),(15,1),(5,5),(35,5),(21,7),(63,7),
    (105,35),(315,35),(63,7)]
fac = [factor(p,F(1,7-j)) for j,p in enumerate(Q)]
K2,K5 = K/prod(fac[:2]),K/prod(fac)

phases = list(product(range(2),range(18)))
kappa = (1,2,2,0,1,2,0,0)
J = [tuple(i for i,(c,d) in enumerate(phases)
           if kappa[(r-3**c-5**d)%8]
           and ((r-5**d)%3 or (r-5**d)%27 in (9,18)))
     for r in range(216)]
assert len(set(J)) == 114
sets = [tuple(i for i in range(5) if mask>>i&1) for mask in range(32)]
weights = [prod(p-2 for i,p in enumerate(Q) if i not in S) for S in sets]
den = prod(Q)
Z,caps,curves = [],[],[]
for c,d in phases:
    tables = []
    for p in Q:
        x = [pow(3,c+2*u,p) for u in range(315)]
        y = [pow(5,d+18*v,p) for v in range(35)]
        tables.append([(a+b)%p for a in x for b in y])
    tab = list(zip(*tables))
    cs,mu = [],[]
    for S in sets[1:]:
        a = sorted(Counter(tuple(row[i] for i in S)
                           for row in tab).values(),reverse=True)
        cs.append(([0]+list(accumulate(a)),
                   [0]+list(accumulate(z*z for z in a))))
        if len(S)==1:
            mu.append(F(a[0],N))
    caps.append(mu)
    curves.append(cs)

    h = np.zeros(P,dtype=np.uint16)
    idx = tuple(((np.array([pow(3,c+2*u,p) for u in range(315)])[:,None]
                  +[pow(5,d+18*v,p) for v in range(5)])%p).ravel()
                for p in P)
    np.add.at(h,idx,1)
    for axis in range(5):
        h = h.sum(axis=axis,keepdims=True,dtype=np.uint16)-h
    assert h.min()>0 and h.sum(dtype=np.uint64)==1575*2268000
    Z.append(h.ravel())

def fill(t,curve):
    S,T = curve
    j = bisect_right(S,t)-1
    return T[j]+(t-S[j])**2

def rough(cap):
    v = sum(F(w,den)*min((cap[i] for i in S),default=F(1))
            for S,w in zip(sets,weights))/d5**2-1
    return 1+v*d5/(1-sum(cap))

U = rough([min(F(1,7),F(5,3*a)) for a in (21,63,105,315,63)])
assert U == F(10591485333211286803026209,10572110451808215137856000)
assert U < prod(fac[2:])

def inverse(i,k):
    m,t = F(k,1575),7*k
    cap = [min(F(1,7),v/m) for v in caps[i]]
    a = cap[0]
    b = min(F(1,6),caps[i][1]/(m*(1-a)))
    j2 = K2*factor(43,a)*factor(127,b)*d0/m
    v = F(weights[0]*t*t+sum(w*fill(t,cur) for w,cur in
          zip(weights[1:],curves[i])),den*t*t)/d5**2-1
    ell = (1-sum(cap))/d5
    assert 0<ell<=1 and v>=0
    U5 = 1+v/ell
    return j2,K5*U5*d0/m,U5

@lru_cache(maxsize=None)
def scores(i,k):
    a,b,_ = inverse(i,k)
    assert b<a
    return [up(R*z) for z in (f(C*a),f(C*b),f(alpha+beta*a),f(alpha+beta*b))]

out,min_k = {},1575
for j in set(J):
    best = Z[j[0]].copy()
    who = np.full(M,j[0],dtype=np.uint8)
    for i in j[1:]:
        hit = Z[i]>best
        best[hit],who[hit] = Z[i][hit],i
    min_k = min(min_k,int(best.min()))
    hist = np.bincount(who.astype(np.int32)*1576+best)
    total = [0]*4
    for key in hist.nonzero()[0]:
        i,k = divmod(int(key),1576)
        for t,z in enumerate(scores(i,k)):
            total[t] += int(hist[key])*z
    out[j] = [F(z,R*M) for z in total]

assert min_k==1095 and F(min_k,1575)>F(3,5)
expected = [(226868472514443,229570793133092),
            (226274329910258,228989801552334),
            (225509069888291,228191727072713),
            (224919250630854,227614963118998)]
for i in range(4):
    v = [out[j][i] for j in J]
    row = up(10**18*sum(v)/216),up(10**18*max(v))
    worst = [r for r,x in enumerate(v) if x==max(v)]
    assert row==expected[i] and worst==[23,131]
    print(*row,worst)

t = np.ravel_multi_index((3,)*5,P)
i = max(J[11],key=lambda i:(Z[i][t],-i))
assert phases[i]==(0,5) and Z[i][t]==1341
print("seed control at 10^15:",*[up(10**15*x) for x in inverse(i,1341)])
