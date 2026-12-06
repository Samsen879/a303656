from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

p = Path("gap24-cross-midpoint-incidence/replay.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "85582b56ab49497d7dbdf8c3815297a79485e7f4c92b89d12cc0552e47eb3234"
)
g = run_path(str(p))
X,H,V,h = (g[k] for k in ("X","H","V","h"))
B,D = V**100,V**50
M,xi,t = 3*B,F(D+1,B),F(1,8*H)
assert xi.denominator == B and 1 < D*xi < 2
d = 1080*isqrt(2*X//(3*H*B))+1
span = 2*V**550

for phase,u,v,sgn in (
    (73,(227093,52271),(2129,215),1),
    (181,(1508,431),(-1002126712756,-823980553345),-1),
):
    pen = g["pencil"]
    l = pen(d+1080,u,phase,0,41,1,H//3)(73,False)
    r = pen(d,v,phase,3,73,sgn,2*H//3)(41,False)
    m,n = l[2],r[2]
    assert m%216 == n%216 == phase and (m%5,n%5) == (0,3)
    assert g["hits"](l) == {41} and g["hits"](r) == {73}
    assert (m+12)%73 and (n+12)%41 and -3*l[4]*r[4] < 0
    lag = (r[3]-7)//h - (l[3]-7)//h
    assert B <= lag < 2*B
    g["f"]["pair_geometry"](l,r)
    U,W = n-H+F(1,3),m-F(1,7)
    for J in ((U,U+span),(W-span,W)):
        assert X//3 <= J[0] < J[1] <= X
        (a,b),(c,e) = [(max(J[0],w[2]-H,w[5]+H),min(J[1],w[2]))
                       for w in (l,r)]
        assert 0<t*(b-a)<F(1,4) and 0<t*(e-c)<F(1,4)
        assert min(b,e) > max(a,c)
        angle = 4*(lag*xi+t*((c+e)-(a+b))/2)
        assert angle.denominator != 1 or angle.numerator%2 == 0
    print("PASS phase",phase)

S = lambda r: M-B-r
assert 2*S(0)-(S(1)+S(B-1)) == B
for m in (M,M+1,4*B):
    s = m-3*B
    for x in (F(1),F(3,2),F(2)):
        odd = (m-B)*(x**3-x)-(m-2*B)*(x**4-1)
        assert odd == -B*(x-1)**3*(x+1)-s*(x-1)*(x**3+1)
    assert 2*(m-B)-4*(m-2*B) == -2*s
print("PASS spatial root and cubic tuning")
