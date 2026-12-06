from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

p = Path("a303656-gap24-original-window-reciprocal-loss/verify.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "a14edcc3ac69d04fad688420bead8834043c12aac0fffa43321dff8901e21345"
)
f = run_path(str(p))
n = f["native"]
X, H, V, R, dot, det = (f[k] for k in ("X", "H", "V", "R", "dot", "det"))
Z, h = X//2, F(H, X)
cap = n["previous_index"](lambda i: i**96, V**3205)
B = 1 << (cap.bit_length()-1)
d = 1080*isqrt(2*X//(3*H*B))+1

def row(d, v, phase, residue, q, sign, offset):
    a = 7*d+1080
    r = tuple(n["crt"](u, 1080, -j*pow(d, -1, a), a) for u, j in zip(R, v))
    k, rem = divmod(3*a-det(r, v), 1080*a)
    assert rem == 0
    x = k*pow(v[1], -1, abs(v[0])) % abs(v[0])
    y, rem = divmod(v[1]*x-k, v[0])
    assert rem == 0
    rho = tuple(u+1080*a*j for u, j in zip(r, (x, y)))
    s = tuple((d*u+j)//a for u, j in zip(rho, v))
    assert tuple(a*u for u in s) == tuple(d*u+j for u, j in zip(rho, v))

    def values(t):
        top = tuple(u+1080*a*t*j for u, j in zip(rho, v))
        origin = tuple(u+1080*d*t*j for u, j in zip(s, v))
        return top, origin, tuple(216*u+2*j for u, j in zip(top, origin))

    def norm(t):
        top, _, bottom = values(t)
        return dot(top, top)+dot(bottom, bottom)-12

    root = next(t for t in range(q) if norm(sign*t) % q == 0)
    k = n["previous_index"](lambda i: norm(sign*(root+q*i)), Z+offset)
    pen = SimpleNamespace(q=q, phase=phase, residue=residue, values=values, norm=norm)
    return f["roster"](pen, sign*(root+q*k), Z)

source = row(d, (227093,52271), 73, 0, 41, 1, H//2)
left = row(d+1080, (1508,431), 181, 0, 53, 1, H//3)
right = row(d, (-1002126712756,-823980553345), 181, 3, 61, -1, 2*H//3)
for first, second in ((source,left), (source,right), (left,right)):
    f["pair_geometry"](first, second)
lag = (right[3]-7)//h - (left[3]-7)//h
assert B**18 > X and B <= lag < 2*B and 8**48 < 16**48*V**5
overlap = f["physical_overlap"]
time = overlap(left, right, (Z-V**550+F(1,3), Z+V**550+F(1,7)))
assert F(H,2) < time < F(3*H,4)
assert -3*(V**100-lag)*left[4]*right[4]*time < 0
entry, exit_ = right[2]-H, left[2]
for t, before, after in ((entry, 0, F(1,3)), (exit_, F(1,3), 0)):
    assert overlap(left, right, (t-F(1,3), t)) == before
    assert overlap(left, right, (t, t+F(1,3))) == after
print("PASS", (lag*1000)//B)
