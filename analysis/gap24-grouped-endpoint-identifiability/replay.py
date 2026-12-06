from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path

p = Path("two_row.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "0ab48ff6513b98334e6e400ecb682a68cdb6f04c35d53930786f923beda0dee6"
)
g = run_path(str(p))
H,h,d1,d2,omega,B0,r = (g[k] for k in ("H","h","d1","d2","omega","B0","r"))
U,V = (1,0,0),(0,1,0)

def column(left,right,weight):
    a,b = left
    c,d = right
    out = defaultdict(F)
    for x,y,s in ((b,c,1),(a,d,1),(b,d,-1),(a,c,-1)):
        z = tuple(u-v for u,v in zip(x,y))
        if any(z):
            out[max(z,tuple(-t for t in z))] += s*weight
    return out

for phase,u,v,sign in (
    (73,(227093,52271),(2129,215),1),
    (181,(1508,431),(-1002126712756,-823980553345),-1),
):
    pen = g["g"]["pencil"]
    early,late = [],[]
    for offset in (H//3,H//3+H//20):
        l = pen(d1+1080,u,phase,0,41,1,offset)(73,False)
        early.append(l)
        late.append(g["shifted"](d2+1080,u,phase,0,41,73,1,offset,l))
    r1 = pen(d1,v,phase,3,73,sign,H//2)(41,False)
    r2 = g["shifted"](d2,v,phase,3,73,41,sign,2*H//3,r1)
    cell = lambda row: ((row[3]-7)/h-omega)//1
    assert all(cell(r1)-cell(l) == B0-r for l in early)
    assert all(cell(r2)-cell(l) == B0+r for l in late)
    assert all((l[2]+12)%73 for l in early+late)
    assert (r1[2]+12)%41 and (r2[2]+12)%41
    assert all(row[2]%216 == phase for row in early+late+[r1,r2])

    U0 = early[0][2]-F(H,2)
    for a,b in product((U0-F(H,8192),U0+F(H,8192)),
                       (r2[2]-H+F(H,4),r2[2]-H+F(19*H,40))):
        for x in early+[r1]:
            assert max(a,x[2]-H,x[5]+H) == a < min(b,x[2]) == x[2]
        for x in late+[r2]:
            assert max(a,x[2]-H,x[5]+H) == x[2]-H < min(b,x[2]) == b
        assert g["f"]["physical_overlap"](*early,(a,b)) > F(H,4)
        assert g["f"]["physical_overlap"](*late,(a,b)) > F(H,4)

    atom = lambda e: (0,0,e)
    w1 = [3*x[4]*r1[4] for x in early]
    w2 = [-3*x[4]*r2[4] for x in late]
    cols = [column((U,atom(x[2])),(U,atom(r1[2])),w)
            for x,w in zip(early,w1)]
    cols += [column((atom(x[2]-H),V),(atom(r2[2]-H),V),w)
             for x,w in zip(late,w2)]
    keys = [(1,0,-x[2]) for x in early]+[(0,1,H-x[2]) for x in late]
    assert len(set(keys)) == 4 and all(w1+w2)
    assert [[col[key] for col in cols] for key in keys] == [
        [w if i == j else 0 for j,w in enumerate(w1+w2)] for i in range(4)
    ]
    print("PASS phase",phase,"fixed lag, overlapping supports, rank four")
