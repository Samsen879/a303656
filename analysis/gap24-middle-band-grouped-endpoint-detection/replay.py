from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from runpy import run_path

p = Path("two_row.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "0ab48ff6513b98334e6e400ecb682a68cdb6f04c35d53930786f923beda0dee6"
)
g = run_path(str(p))
H,Z,d1,d2,X = (g[k] for k in ("H","Z","d1","d2","X"))
native,pen = g["n"],g["g"]["pencil"]
assert H%216

for phase,u,v,sgn in (
    (73,(227093,52271),(2129,215),1),
    (181,(1508,431),(-1002126712756,-823980553345),-1),
):
    l = pen(d1+1080,u,phase,0,41,1,H//3)(73,False)
    rp = pen(d1,u,phase,0,73,1,2*H//3)(41,False)
    r = pen(d1,v,phase,3,73,sgn,H//2)(41,False)
    L = g["shifted"](d2+1080,u,phase,0,41,73,1,H//3,l)
    R = g["shifted"](d2,v,phase,3,73,41,sgn,2*H//3,r)
    labels = []
    for row in (l,rp,r,L,R):
        m = row[2]
        assert m%216 == phase and row[5]+H < X//3
        for q in native["DYAD"]:
            if m*(m+24)%q == 0:
                c = {0:1,1:1,3:-3}[m%5]
                labels.append((m,row[0],q,c*native["optional_weight"](*row[0],q)))
    gam = defaultdict(F)
    for (a,ra,p,wa),(b,rb,q,wb) in combinations(labels,2):
        if (ra != rb and p != q and F(H,8) < abs(a-b) < F(7*H,8)
                and (b+12)%p and (a+12)%q):
            gam[tuple(sorted((a,b)))] += wa*wb
    assert gam and all(gam.values())
    assert any(w>0 for w in gam.values()) and any(w<0 for w in gam.values())
    atoms = {m+s for m,_,_,_ in labels for s in (0,-H)}

    def coeff(U):
        out = defaultdict(F)
        for (m,n),w in gam.items():
            a,b,c,d = max(U,m-H),m,max(U,n-H),n
            if a >= b or c >= d:
                continue
            for x,y,s in ((b,c,1),(a,d,1),(b,d,-1),(a,c,-1)):
                if (x==U) != (y==U):
                    out[y if x==U else x] += s*w
        return out

    def step(m):
        return min(abs(a-m) for a in atoms if a!=m)/F(3)

    for (m,n),w in gam.items():
        d = step(m)
        assert coeff(m-d)[n]-coeff(m+d)[n] == w
    m = max(x for x,_ in gam)
    n = max(y for x,y in gam if x==m)
    assert coeff(m-step(m))[n] == gam[m,n] != 0
    print("PASS phase",phase,"true labels",len(labels),"norm-pair groups",len(gam))
