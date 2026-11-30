from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import accumulate, product
from math import prod
from pathlib import Path
import sys
import numpy as np

raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest() == (
    "ed24fce486e16634b514d7aae09830b81285b24501cab1c828f1a62e987948e1")
ns = {}
exec(raw.decode().split("# Global common-address classes", 1)[0], ns)
LL, RR, PH, prepared, score, eligible = (
    ns[a] for a in ("LL", "RR", "phases", "prepared", "score", "eligible"))

rs = np.array([[score(pk(*t)) for _, pk in prepared] for t in RR],
              dtype=np.int16)
cs, inv = np.unique(rs.reshape(len(RR), 108), axis=0, return_inverse=True)
ng = len(cs)
assert ng == 7552
mult = np.bincount(inv)
cs = cs.reshape(ng, 36, 3)
lhs = np.array([l for l, _ in prepared], dtype=np.int16)
assert 3*int(lhs.max())*int(cs.max()) < 2**15
values = [lhs[i] @ cs[:, i, :].T for i in range(36)]
weight = np.tile(mult, len(LL))

B = (7,19,31,11,71)
P = (43,127,883,211,631,271,379)
M = prod(B)
d0 = F(prod(p-1 for p in B), M)
K7 = F(5599846886281208898725427468173385767431556053,
       5417061162504744415522843213079608981933593750)
U = prod(F(p,p-1) for p in P)
A0 = prod(F(p*(p-2),(p-1)**2) for p in P)
c0 = [F(1,p-2) for p in P]
C,D,E = (F(x,10**24) for x in (
    271772074279126736580,759407019371064967,291803558458345998))
A = 1/(1-E)
alpha,beta = E/(1-E),(C-D)/(1-E)

def up(x):
    return -(-x.numerator // x.denominator)

def order(a,p):
    return next(k for k in range(1,p) if pow(a,k,p)==1)

def caps(phi):
    c,d = phi
    out = []
    for p in P:
        a,b = order(9,p),order(pow(5,18,p),p)
        x = [pow(3,c+2*u,p) for u in range(a)]
        y = [pow(5,d+18*v,p) for v in range(b)]
        h = sorted(Counter((s+t)%p for s,t in product(x,y)).values(),
                   reverse=True)
        out.append((a*b,h,list(accumulate(h,initial=0)),
                    list(accumulate((w*w for w in h),initial=0))))
    return out

def excess(profile,k):
    rho = F(k,1575)
    peaks,energy = [],[]
    for den,h,S,T in profile:
        target = rho*den
        z = bisect_left(S,target)-1
        peaks.append(h[0]/target)
        energy.append((T[z]+(target-S[z])**2)/target**2)
    ell = U*(1-sum(peaks))
    I = sorted(range(7),key=energy.__getitem__)
    V = A0*(1+sum(c0[i]*energy[i]*prod(1+c0[j] for j in I[z+1:])
                  for z,i in enumerate(I)))-1
    assert V>=0 and 0<ell<1
    return V/(ell*(1+V/(1-ell)))

def envelope(k,a):
    m = F(k,1575)/d0
    u = F(7,4)
    t = (u-1)/(u*a-1)
    r = beta/(A*m)
    return alpha/A + beta/(A*A*m*(r+u))*(1+(u-1)/(r+t))

capacity = [caps(phi) for phi in PH]
G = F(926977884,10**12)
assert max(up(excess(c,1095)*10**12) for c in capacity)==926977884
uniform = K7*(1+G)
scores = {}
for i,c in enumerate(capacity):
    phase_only = K7*(1+excess(c,1095))
    for k in range(1095,1576):
        actual = K7*(1+excess(c,k))
        assert actual<=phase_only<=uniform
        scores[i*1576+k] = tuple(up(10**20*envelope(k,a))
                                 for a in (uniform,phase_only,actual))

target = (1,0,13,6,26)
col = int(inv[RR.index(target[2:])])
row = LL.index(target[:2])
i = min(eligible(1),key=lambda i:(-int(values[i][row,col]),i))
assert PH[i]==(1,3)
assert sum(all(ns["label"](PH[i],u,v,p)!=t for p,t in zip(B,target))
           for u,v in product(range(315),range(5)))==1095

groups = [tuple(eligible(r)) for r in range(216)]
out = {}
phase_k = set()
least = 1575
for J in dict.fromkeys(groups):
    winner = np.full(values[0].shape,J[0],dtype=np.int32)
    best = values[J[0]].copy()
    for i in J[1:]:
        swap = values[i]>best
        best[swap] = values[i][swap]
        winner[swap] = i
    assert 1095<=best.min()<=best.max()<=1575
    least = min(least,int(best.min()))
    H = np.zeros(36*1576,dtype=np.int64)
    np.add.at(H,(winner*1576+best).ravel(),weight)
    assert H.sum()==M
    ix = np.flatnonzero(H)
    phase_k.update(map(int,ix))
    totals = [sum(int(H[i])*scores[i][j] for i in ix) for j in range(3)]
    assert totals[0]>=totals[1]>=totals[2]
    out[J] = totals,int(weight[best.ravel()==1095].sum())

receipt = (len(out),least,sum(out[J][1] for J in groups),len(phase_k))
assert receipt==(114,1095,18861,4232)
print("selector",*receipt)
for j in range(3):
    q = [out[J][0][j] for J in groups]
    print(j,sum(q),max(q),up(F(sum(q),216*100*M)),up(F(max(q),100*M)))
    if j==2:
        assert [r for r,v in enumerate(q) if v==max(q)]==[23,131]
        assert (sum(q),max(q))==(
            15596827041007300902755599,73073037622202495818133)
