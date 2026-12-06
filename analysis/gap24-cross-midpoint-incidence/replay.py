from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

path = Path("a303656-gap24-original-window-reciprocal-loss/verify.py")
assert sha256(path.read_bytes()).hexdigest() == (
    "a14edcc3ac69d04fad688420bead8834043c12aac0fffa43321dff8901e21345"
)
f = run_path(str(path))
n = f["native"]
X, H, V, R, dot, det = (f[k] for k in ("X","H","V","R","dot","det"))
Z, h = X//2, F(H,X)
cap = n["previous_index"](lambda i: i**48, V**1615)
B = 1 << (cap.bit_length()-1)
d = 1080*(isqrt(2*X//(3*H*B))+7)+1

def pencil(d, v, phase, residue, q, sign, offset):
    a = 7*d+1080
    r = tuple(n["crt"](u,1080,-j*pow(d,-1,a),a) for u,j in zip(R,v))
    k, rem = divmod(3*a-det(r,v),1080*a)
    assert rem == 0
    x = k*pow(v[1],-1,abs(v[0])) % abs(v[0])
    y, rem = divmod(v[1]*x-k,v[0])
    assert rem == 0
    rho = tuple(u+1080*a*j for u,j in zip(r,(x,y)))
    s = tuple((d*u+j)//a for u,j in zip(rho,v))
    assert tuple(a*u for u in s) == tuple(d*u+j for u,j in zip(rho,v))

    def values(t):
        top = tuple(u+1080*a*t*j for u,j in zip(rho,v))
        origin = tuple(u+1080*d*t*j for u,j in zip(s,v))
        return top, origin, tuple(216*u+2*j for u,j in zip(top,origin))

    def norm(t):
        top, _, bottom = values(t)
        return dot(top,top)+dot(bottom,bottom)-12

    def row(p=None, cross=True):
        root = next(t for t in range(q) if norm(sign*t)%q == 0)
        step = q
        if p is not None:
            r = next(t for t in range(p) if ((norm(sign*t)+12)%p == 0) == cross)
            root, step = n["crt"](root,q,r,p), q*p
        k = n["previous_index"](lambda i: norm(sign*(root+step*i)), Z+offset)
        pen = SimpleNamespace(q=q,phase=phase,residue=residue,values=values,norm=norm)
        return f["roster"](pen,sign*(root+step*k),Z)
    return row

source = pencil(d,(227093,52271),73,0,53,1,H//2)()
left = pencil(d+1080,(1508,431),181,0,41,1,H//3)
right = pencil(d,(-1002126712756,-823980553345),181,3,73,-1,2*H//3)
assert 32**48 > 16**48*V**5 and B**96 > V**3215
J = Z-V**550+F(1,3), Z+V**550+F(1,7)

def hits(row):
    return {p for p in n["DYAD"] if row[2]*(row[2]+24)%p == 0}

for cross in (True,False):
    l, r = left(73,cross), right(41,cross)
    assert ((l[2]+12)%73 == 0) == ((r[2]+12)%41 == 0) == cross
    if cross:
        assert hits(l) == {41} and hits(r) == {53,73}
    for a,b in ((source,l),(source,r),(l,r)):
        f["pair_geometry"](a,b)
    lag = (r[3]-7)//h - (l[3]-7)//h
    assert B <= lag < 2*B
    overlap = f["physical_overlap"]
    time = overlap(l,r,J)
    assert F(H,2) < time < F(3*H,4)
    assert -3*(V**100-lag)*l[4]*r[4]*time < 0
    for t,before,after in ((r[2]-H,0,F(1,3)),(l[2],F(1,3),0)):
        assert overlap(l,r,(t-F(1,3),t)) == before
        assert overlap(l,r,(t,t+F(1,3))) == after
    print(cross, "PASS", lag*1000//B)
