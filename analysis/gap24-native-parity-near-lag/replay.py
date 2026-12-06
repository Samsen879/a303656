from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path

path = Path("a303656-gap24-original-window-reciprocal-loss/verify.py")
assert sha256(path.read_bytes()).hexdigest() == (
    "a14edcc3ac69d04fad688420bead8834043c12aac0fffa43321dff8901e21345"
)
f = run_path(str(path))
P, native = f["Pencil"], f["native"]
X, H, V = (f[name] for name in ("X", "H", "V"))
trace, overlap = f["relative_T"], f["physical_overlap"]
Z, h = X // 2, F(H, X)
J = Z - V**520, Z + V**520
source = f["native_near_center"](P.make(7, (227093, 52271), 405, 73, 0, 41), 1, Z)
period = prod(native["PRIMES"])
assert period % 2 and (source[3] - 7) // h == -1

def tag(row):
    return ((row[0][1] - 656) // 1080) % 2

def partners(direction, anchor, sign, cell):
    p = P.make(7, direction, 432, 181, 3, anchor)
    root = next(i for i in range(anchor) if p.norm(sign * i) % anchor == 0)
    i = native["previous_index"](
        lambda i: p.leading() * (root + period * i)**2, Z + H // 2
    )
    rows = [f["roster"](p, sign * (root + period * (i + t)), Z) for t in (0, 1)]
    assert rows[0][4] == rows[1][4] and tag(rows[0]) != tag(rows[1])
    for row in rows:
        f["pair_geometry"](source, row)
        assert (row[3] - 7) // h == cell
    return {tag(row): row for row in rows}

left = partners((1145447779244, 609221869055), 53, 1, -1)
right = partners((-1002126712756, -823980553345), 61, -1, 0)
odd = total = F(0)
for a, b in product((0, 1), repeat=2):
    j, k = left[a], right[b]
    f["pair_geometry"](j, k)
    tj, tk = trace(source, j), trace(source, k)
    assert tj and tk and tj % 1080 == tk % 1080 == 0
    assert (tj // 1080) % 2 == tag(source) ^ a
    assert ((tk - tj) // 1080) % 2 == a ^ b
    time = overlap(j, k, J)
    assert time > F(99 * H, 100)
    mass = 9 * j[4] * k[4] * time
    total += mass
    if a != b:
        assert abs(tk - tj) > 1080
        odd += mass
assert F(49, 100) < odd / total < F(51, 100)
print("PASS")
