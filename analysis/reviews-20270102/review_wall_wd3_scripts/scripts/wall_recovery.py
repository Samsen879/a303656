"""RECOVERY (RQ1), P-WALL-71: within the local-base class {u,v : ord(u^2)=h, ord(v^2)=g}, a family of
queries (d,e) (d|h, e|g; each gives, on every cell (x mod d, y mod e), the histogram of outputs over
all targets) determines f(a,b) = u^{2a+c1} + v^{2b+c2} uniquely  iff  lcm(d) = h and lcm(e) = g.
Brute force over all admissible (u,v) for one parity and several families."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from nt import mult_order
from math import gcd
from functools import reduce


def lcm_list(xs):
    return reduce(lambda a, b: a * b // gcd(a, b), xs, 1)


def run(p, h, g, c, families):
    us = [u for u in range(1, p) if mult_order(u * u % p, p) == h]
    vs = [v for v in range(1, p) if mult_order(v * v % p, p) == g]
    A = np.arange(h)
    B = np.arange(g)
    fs = {}
    for u in us:
        Uu = np.array([pow(u, 2 * a + c[0], p) for a in range(h)], dtype=np.int64)
        for v in vs:
            Vv = np.array([pow(v, 2 * b + c[1], p) for b in range(g)], dtype=np.int64)
            fs[(u, v)] = (Uu[:, None] + Vv[None, :]) % p
    print(f"p={p} h={h} g={g} c={c}: {len(us)}x{len(vs)} base pairs, "
          f"{len({f.tobytes() for f in fs.values()})} distinct functions")
    ok = True
    for fam in families:
        pred = lcm_list([d for d, e in fam]) == h and lcm_list([e for d, e in fam]) == g
        groups = {}
        for key, f in fs.items():
            sig = []
            for (d, e) in fam:
                cell = (A[:, None] % d) * e + (B[None, :] % e)
                k = (cell.astype(np.int64) * p + f).ravel()
                vals, cnt = np.unique(k, return_counts=True)
                sig.append(vals.tobytes() + b'|' + cnt.tobytes())
            groups.setdefault(b'#'.join(sig), set()).add(f.tobytes())
        unique = all(len(s) == 1 for s in groups.values())
        good = unique == pred
        ok &= good
        print(f"   family {fam}: lcm-condition={pred}  histograms determine f={unique}  "
              f"{'PASS' if good else 'FAIL'}")
    return ok


ok = True
fams105 = [[(105, 105)], [(1, 1)], [(15, 21), (35, 15)], [(15, 105)], [(3, 5), (5, 7), (7, 3)],
           [(3, 5), (5, 7)], [(21, 1), (5, 105)], [(35, 35), (3, 3)], [(105, 1)]]
ok &= run(211, 105, 105, (0, 1), fams105)
ok &= run(211, 105, 105, (1, 0), fams105[:6])
ok &= run(211, 15, 35, (1, 1), [[(15, 35)], [(3, 7), (5, 5)], [(3, 35), (5, 7)], [(3, 35), (15, 5)], [(5, 35)]])
print("ALL", "PASS" if ok else "FAIL")
