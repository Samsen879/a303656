from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from runpy import run_path
import sys

previous, frozen = sys.argv[1:]
saved = sys.argv[:]
try:
    sys.argv = [previous, frozen]
    with redirect_stdout(StringIO()):
        old = run_path(previous, run_name="index6_predecessor")
finally:
    sys.argv = saved

p, F, graph, add, quo, h, parent, free, out = (
    old[name] for name in
    ("p", "F", "graph", "add", "quo", "h", "parent", "free", "out")
)
assert p == 11 and free == [28, 29, 30] and out == [28, 29, 30, 31]
assert parent == (
    0,1,0,87,0,72,0,102,0,112,0,39,0,105,0,54,
    0,85,0,66,0,29,0,103,0,112,0,117,0,33,0,82
)
assert not any(F(parent, p**2))
assert h == tuple(parent[i] for i in free)

M, mod = p**6, p**3
r0 = graph(h, 6)[0][1]
assert r0 == 458590

def packet(t):
    r, x = graph(add(h, t, p**2), 6)
    assert tuple(v % p**2 for v in x) == parent
    assert F(x, M) == tuple(
        r[out.index(i)] if i in out else 0 for i in range(33)
    )
    return quo((r[0], r[3], (r[1] - r0) % M), p**3), x

def expected(t):
    a, b, c = t
    return tuple(v % mod for v in (
        10*a + 451*a*b + 605*c + 1089*b*c,
        853 + 1243*a*a + 561*b + 748*b*b + 242*a*c,
        10*b + 1133*a*a + 891*b*b + 121*a*c + 242*c*c,
    ))

nodes = [t for t in product(range(4), repeat=3) if sum(t) <= 3]
assert len(nodes) == 20
for t in nodes:
    H, T, B = packet(t)[0]
    assert (H, T, B) == expected(t)
    a, b, c = t
    P = 6 + 33*H*H - 77*B + 22*B*B
    D = quo(((T - P) % mod,), p**2)[0]
    assert D == (7 + 5*b*b + 5*b**3 + 9*a*a*b + 2*a*c) % p
    assert (T - P - p**2*(7 + 5*B*B - 5*B**3
                         - 9*H*H*B - 2*H*c)) % mod == 0

for c, want in [(0, (618, 831, 1136)), (1, (618, 347, 1136))]:
    t = (9, 8, c)
    r, x = packet(t)
    assert r == want
    assert F(x, p**3)[29] == 6*p**2
    assert tuple(x[i] for i in free) == (1089, 1001, 121*c)
    print("control", t, "(H,T,B)", r, "original coordinates", x)

