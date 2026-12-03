from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path

p = Path("gap24-cross-midpoint-incidence/replay.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "85582b56ab49497d7dbdf8c3815297a79485e7f4c92b89d12cc0552e47eb3234"
)
g = run_path(str(p))
X,H,V,d,h = (g[k] for k in ("X","H","V","d","h"))
K, span = V**50, 2*V**550
t = F(K,H)
assert (2*K+1)**8 < X
pen = g["pencil"]
pairs = {
    73: (pen(d+1080,(227093,52271),73,0,41,1,H//3)(73,False),
         pen(d,(2129,215),73,3,73,1,2*H//3)(41,False)),
    181: (g["left"](73,False),g["right"](41,False)),
}

def cuts(pair, J):
    assert X//3 <= J[0] < J[1] <= X
    out = [(max(J[0],r[2]-H,r[5]+H),min(J[1],r[2])) for r in pair]
    assert all(a < b for a,b in out)
    return out

def real_product_nonzero(freq, intervals):
    (a,b),(c,d) = intervals
    if (freq*(b-a)).denominator == 1 or (freq*(d-c)).denominator == 1:
        return False
    phase = 2*freq*((c+d)-(a+b))
    return phase.denominator != 1 or phase.numerator % 2 == 0

for phase,(left,right) in pairs.items():
    m,n = left[2],right[2]
    assert m%216 == n%216 == phase and (m%5,n%5) == (0,3)
    assert m%41 == n%73 == 0 and (m+12)%73 and (n+12)%41
    assert -3*left[4]*right[4] < 0 and F(H,4) < n-m < F(H,2)
    lag = (right[3]-7)//h - (left[3]-7)//h
    assert g["B"] <= lag < 2*g["B"]
    g["f"]["pair_geometry"](left,right)
    u, v, z = m-H-F(1,3), n-H+F(1,3), m-F(1,7)
    full = cuts((left,right),(u,u+span))
    lower = cuts((left,right),(v,v+span))
    upper = cuts((left,right),(z-span,z))
    assert all(b-a == H for a,b in full)
    assert all(a == v and b-a < H for a,b in lower)
    assert all(b == z and b-a < H for a,b in upper)
    assert not real_product_nonzero(t,full)
    assert real_product_nonzero(t+F(1,2*H),full)
    assert real_product_nonzero(t,lower) and real_product_nonzero(t,upper)
    print("PASS phase",phase)
