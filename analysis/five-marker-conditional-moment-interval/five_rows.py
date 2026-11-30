from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import numpy as np

P = (7,19,31,11,71)
Q = (43,127,211,631,883)
seed = 566731091
assert seed%216 == 11 and all(seed%p == 3 for p in P)

def tag(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

def live(c,d):
    return [(u,v) for u in range(315) for v in range(5)
            if all(tag(c,d,u,v,p) != 3 for p in P)]

phases = [(c,d) for c in range(2) for d in range(18)
          if (1,2,2,0,1,2,0,0)[(11-3**c-5**d)%8]
          and ((11-5**d)%3 or (11-5**d)%27 in (9,18))]
c,d = max(phases,key=lambda z:len(live(*z)))
S = live(c,d)
assert (c,d,len(S)) == (0,5,1341)
assert all(pow(9,315,p)==pow(5,18*35,p)==1 for p in Q)
G = Counter(tuple(tag(c,d,u,v+5*j,p) for p in Q)
            for u,v in S for j in range(7))
n = sum(G.values())
D = prod(Q)
d0 = prod(F(p-1,p) for p in Q)
assert (n,D) == (9387,642014289883)

ell = F(5407686363684509,5796623360354400)
V = F(6596538701637223364875576721456129,
      77162428309189300957372500000000000000)
b = 1+V/(1-ell)

def psi(z):
    return (z-ell)*(z-b)**2/(ell*b*b*z) if z>b else F(0)

def slope(z):
    return (2*z-ell-2*b)/(ell*b*b)+1/z**2 if z>b else F(0)

def quad(mu,U):
    return (psi(U)-psi(mu)-slope(mu)*(U-mu))/(U-mu)**2 if U>mu else F(0)

T = np.array(list(G),dtype=np.int64)
w = np.array(list(G.values()),dtype=np.int64)
groups = {}
raw = 0
for mask in range(32):
    cols = tuple(i for i in range(5) if mask >> i & 1)
    key = (np.unique(T[:,cols],axis=0,return_inverse=True)[1]
           if cols else np.zeros(len(T),dtype=np.int64))
    groups[cols] = key
    h = np.zeros(int(key.max())+1,dtype=np.int64)
    np.add.at(h,key,w)
    raw += prod(Q[i]-2 for i in range(5) if i not in cols)*int(h@h)
full2 = F(raw,n*n*D)/d0**2
assert full2-1 <= V

def moments(C):
    sizes = tuple(map(len,C))
    den = prod(sizes)
    assert min(sizes)>1 and n*n*den < 2**63
    ins = [np.isin(T[:,i],list(C[i])).astype(np.int64)
           for i in range(5)]
    first = w.copy()
    for s,v in zip(sizes,ins):
        first *= s-v
    total = 0
    for ops in product(range(3),repeat=5):
        L,R = w.copy(),w.copy()
        key = groups[tuple(i for i,z in enumerate(ops) if z==2)]
        for i,z in enumerate(ops):
            if z==0:
                L *= sizes[i]-1-ins[i]
            if z==1:
                R *= 1-ins[i]
            if z==2:
                L *= ins[i]
        a = np.zeros(int(key.max())+1,dtype=np.int64)
        r = a.copy()
        np.add.at(a,key,L)
        np.add.at(r,key,R)
        total += int(a@r)
    return F(int(first.sum()),n*den)/d0,F(total,n*n*den)/d0**2

hist = [Counter() for _ in Q]
for a,k in G.items():
    for i,y in enumerate(a):
        hist[i][y] += k
parts = []
for p,h in zip(Q,hist):
    order = sorted(range(p),key=lambda y:(h[y],y))
    k = (p+1)//2
    parts.append((set(order[:k]),set(order[k:])))

M = E = Eproj = lower = err = F(0)
for C in product(*parts):
    prob = F(prod(map(len,C)),D)
    mu,e = moments(C)
    U = (1-F(max(min(h[y] for y in B)
                 for h,B in zip(hist,C)),n))/d0
    assert e >= mu*mu and U >= mu
    M += prob*mu
    E += prob*e
    Eproj += prob*mu*mu
    lower += prob*psi(mu)
    err += prob*quad(mu,U)*(e-mu*mu)
assert M == 1 and E == full2

def down(x,k):
    return x*10**k//1
def up(x,k):
    return -down(-x,k)

old_err = (1/(ell*b*b)-d0**3)*(full2-Eproj)
out = (down(full2-1,12),down(Eproj-1,12),down(lower,15),
       up(old_err,15),up(err,15),up(lower+err,15))
assert out == (75217915,51574917,1417258926,
               4240589375,1644847515,3062106442)
print(*out)

tiny = [{0,1},{2,3},{4,5},{6,7},{8,9}]
mu,e = moments(tiny)
direct = [F(sum(k for a,k in G.items()
                if all(x!=y for x,y in zip(a,t))),n)/d0
          for t in product(*tiny)]
assert mu == sum(direct)/32 and e == sum(x*x for x in direct)/32
print("tiny",down(mu,12),down(e-mu*mu,12))
