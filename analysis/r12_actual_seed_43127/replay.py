import numpy as np
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, prod

P, Q = (7,19,31,11,71), (43,127)
M = prod(P)
delta = F(prod(p-1 for p in P), M)
K, C = F(15007470831624601,14371504259765625), F(273,10**6)
Cstar,D,E = (F(n,10**24) for n in
    (271772074279126736580,759407019371064967,291803558458345998))
alpha,beta = E/(1-E),(Cstar-D)/(1-E)
R = 10**20

def up(x):
    return (x.numerator+x.denominator-1)//x.denominator

def down(x):
    return x.numerator//x.denominator

def order(g,p):
    return next(j for j in range(1,p) if pow(g,j,p)==1)

def factor(p,b):
    return 1+(p*b-1)/(p*p*(1-b))

def f(x):
    return x/(1+x)

orders = {p:(order(9,p),order(5**18,p)) for p in P+Q}
assert tuple(lcm(*(orders[p][i] for p in P)) for i in range(2)) == (315,5)
assert [orders[p] for p in Q] == [(21,7),(63,7)]
K1 = K/factor(43,F(1,7))
K2 = K1/factor(127,F(1,6))

phases = list(product(range(2),range(18)))
kappa = (1,2,2,0,1,2,0,0)
J = [tuple(i for i,(c,d) in enumerate(phases)
           if kappa[(r-3**c-5**d)%8]
           and ((r-5**d)%3 or (r-5**d)%27 in (9,18)))
     for r in range(216)]
assert len(set(J)) == 114

mu, Z = [], []
for c,d in phases:
    caps = []
    for p in Q:
        A,B = orders[p]
        h = Counter((pow(3,c+2*u,p)+pow(5,d+18*v,p))%p
                    for u,v in product(range(A),range(B)))
        caps.append(F(max(h.values()),A*B))
    mu.append(caps)
    h = np.zeros(P,dtype=np.uint16)
    idx = tuple(((np.array([pow(3,c+2*u,p) for u in range(315)])[:,None]
                  +[pow(5,d+18*v,p) for v in range(5)])%p).ravel()
                for p in P)
    np.add.at(h,idx,1)
    for axis in range(5):
        h = h.sum(axis=axis,keepdims=True,dtype=np.uint16)-h
    assert h.min()>0 and h.sum(dtype=np.uint64)==1575*2268000
    Z.append(h.ravel())

out = {}
min_k = 1575
for j in set(J):
    best = Z[j[0]].copy()
    who = np.full(M,j[0],dtype=np.uint8)
    for i in j[1:]:
        hit = Z[i]>best
        best[hit],who[hit] = Z[i][hit],i
    min_k = min(min_k,int(best.min()))
    hist = np.bincount(who.astype(np.int32)*1576+best)
    sums = [0]*4
    for key in hist.nonzero()[0]:
        i,k = divmod(int(key),1576)
        m = F(k,1575)
        a = min(F(1,7),mu[i][0]/m)
        b = min(F(1,6),mu[i][1]/(m*(1-a)))
        j0 = K*delta/m
        j2 = K2*factor(43,a)*factor(127,b)*delta/m
        scores = (f(C*j0),f(C*j2),f(alpha+beta*j0),f(alpha+beta*j2))
        for t,value in enumerate(scores):
            sums[t] += int(hist[key])*up(R*value)
    assert sums[1]<sums[0] and sums[3]<sums[2]
    out[j] = [F(x,R*M) for x in sums]

assert min_k == 1095
for i in range(4):
    v = [out[j][i] for j in J]
    print(up(10**18*sum(v)/216),up(10**18*max(v)),
          [r for r,x in enumerate(v) if x==max(v)])

n = 566731091
assert n%216 == 11 and all(n%p==3 for p in P)
def survivors(i,B):
    c,d = phases[i]
    return [(u,v) for u,v in product(range(315),range(B))
            if all((pow(3,c+2*u,p)+pow(5,d+18*v,p))%p!=3 for p in P)]

i = max(J[11],key=lambda i:(len(survivors(i,5)),-i))
c,d = phases[i]
xy = survivors(i,35)
assert (c,d,len(xy)) == (0,5,1341*7)
joint = Counter(tuple((pow(3,c+2*u,p)+pow(5,d+18*v,p))%p for p in Q)
                for u,v in xy)
h,j = Counter(),Counter()
for (t,z),w in joint.items():
    h[t] += w
    j[z] += w

def count(t,z):
    return len(xy)-h[t]-j[z]+joint[t,z]

d1,d2 = delta*F(42,43),delta*F(42,43)*F(126,127)
q0 = f(C*K*delta*11025/len(xy))
q1 = sum(f(C*K1*d1*11025/(len(xy)-h[t])) for t in range(43))/43
q2 = sum(f(C*K2*d2*11025/count(t,z))
         for t,z in product(range(43),range(127)))/(43*127)
assert q2<q1<q0
print("seed certificate bounds:",*[up(10**15*x) for x in (q0,q1,q2)])
for t in (0,1,2):
    lo = C*d2*11025*sum(F(1,count(t,z)) for z in range(127))/127
    print("branch",t,down(10**15*lo),up(10**15*K2*lo))
