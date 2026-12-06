from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path

p = Path("gap24-cross-midpoint-incidence/replay.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "85582b56ab49497d7dbdf8c3815297a79485e7f4c92b89d12cc0552e47eb3234"
)
g = run_path(str(p))
native, H, h = g["n"], g["H"], g["h"]
base = [(g["left"](73,c),41,1) for c in (False,True)]
base += [(g["right"](41,c),73,-3) for c in (False,True)]
r = base[-1][0]
assert 53 in g["hits"](r)
base.append((r,53,-3))
m = min(r[2] for r,_,_ in base)
J = m-H+F(1,3), m-F(1,7)

rows = []
for r,q,c in base:
    a,b = max(J[0],r[2]-H,r[5]+H), min(J[1],r[2])
    assert a < b
    mid = {p for p in native["DYAD"] if (r[2]+12)%p == 0}
    rows.append(((r[3]-7)//h,q,mid,c*native["optional_weight"](*r[0],q),a,b))
S, Q = range(len(rows)), native["DYAD"]
A = {p:{i for i in S if rows[i][1] == p} for p in Q}
G = {p:{i for i in S if p in rows[i][2]} for p in Q}
C = {(p,q):A[p]&G[q] for p,q in product(Q,repeat=2)}
assert all(not C[p,p] for p in Q)

lag, jumps = defaultdict(F), defaultdict(F)
def contract(left,right,sign):
    for i,j in product(left,right):
        ni,_,_,wi,a,b = rows[i]
        nj,_,_,wj,c,d = rows[j]
        w = sign*wi*wj
        lag[nj-ni] += w*max(0,min(b,d)-max(a,c))
        for x,sx in ((a,1),(b,-1)):
            for y,sy in ((c,1),(d,-1)):
                jumps[nj-ni,y-x] += w*sx*sy

def collect():
    return tuple({k:v for k,v in x.items() if v} for x in (lag,jumps))

for i,j in product(S,repeat=2):
    _,p,Y,*_ = rows[i]
    _,q,W,*_ = rows[j]
    if p != q and q not in Y and p not in W:
        contract([i],[j],1)
want = collect()
assert any(abs(k) >= g["B"] and v < 0 for k,v in want[0].items())
lag.clear()
jumps.clear()
contract(S,S,1)
for p in Q:
    contract(A[p],A[p],-1)
    contract(G[p],A[p],-1)
    contract(A[p],G[p],-1)
    for q in Q:
        contract(C[p,q],C[q,p],1)
assert collect() == want

step = F(2,5)
for cell in {r[0] for r in rows}:
    data = [(w,a,b) for n,_,_,w,a,b in rows if n == cell]
    cuts = sorted({t for _,a,b in data for t in (a,b,a-step,b-step)})
    def value(z):
        return sum(w for w,a,b in data if a <= z < b)
    def corr(s):
        return sum(w*v*max(0,min(b,d-s)-max(a,c-s))
                   for (w,a,b),(v,c,d) in product(data,repeat=2))
    energy = sum((b-a)*(value(a+step)-value(a))**2 for a,b in zip(cuts,cuts[1:]))
    assert energy == 2*(corr(0)-corr(step))
    assert energy <= 2*len(data)*step*sum(w*w for w,_,_ in data)
print("PASS clipped lag spectrum, endpoint numerator, translated energy")
