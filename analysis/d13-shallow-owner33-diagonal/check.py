from hashlib import sha256
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
source = root / "D13_j9_next166753_sparse_work"

def pinned(path, digest):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == digest
    return raw

def module(path, digest):
    pinned(path, digest)
    return run_path(str(path))

S = module(source/"scope-replay.py",
           "811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
R = module(root/"D13_j9_951473_two_gates/replay.py",
           "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
_, F, B, *_ = S["authenticate"](source)
g, H, N, A, sigma, tags = R["receiver"](source, S)
assert tags == [1694572635,337744603]
E = F*222241
Q, rem = divmod(N,E)
assert rem == 0
stocks = dict(loads(pinned(source/"stocks.json",
    "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa")))
M = int(stocks[33],16)
assert Q % M == 0 and gcd(M,Q//M) == 1
assert (3**4104+1) % M == 0

receipt = loads(pinned(root/"D13_qp3_222241_j8_singleton/receipt.json",
    "ae3ea0c907d697d39cb731cfcfa0e4a9db849687ea1193c86b031d6777b7b805"))
plan = receipt["phase_inventory"][0]
assert plan["j"] == plan["phase_mod27"] == plan["pair_lanes"] == 1
bands = {s%17:(s,lo,hi) for s,b,lo,hi in plan["singletons"] if b == 33}
assert sorted(bands) == [2,3,4,5,12,13,14,15]

d, D = 16416, 279072
base = []
for t in range(1,17):
    if t*t%17 in bands:
        state, lo, hi = bands[t*t%17]
        r = 1+d*((t-1)*pow(d,-1,17)%17)
        assert r*r%D == lo%D == hi%D
        base.append((max(B,isqrt(lo-1)+1),isqrt(hi),r,state))

extra = (29,41,53,73,89)
masks = {}
for m in (11,61,97)+extra:
    squares = {x*x%m for x in range(m)}
    aa, bb = g*Q%m, 13*H*E%m
    masks[m] = set()
    for p in range(1,m):
        t = (aa*pow(p*p,-1,m)-bb*p*p)%m
        if (sigma-t*t)%m in squares and (sigma+52*A-t*t)%m in squares:
            masks[m].add(p)

def candidates(order):
    rows, step = base, D
    for m in order:
        inv = pow(step,-1,m)
        rows = [(lo,hi,r+step*((t-r)*inv%m),s)
                for lo,hi,r,s in rows for t in masks[m]]
        step *= m
    return sorted((p,s) for lo,hi,r,s in rows
                  for p in range(lo+(r-lo)%step,hi+1,step))

rows = candidates((11,61,97))
assert rows == candidates((97,61,11)) and len(set(rows)) == len(rows) == 4719
for m, count in zip(extra,(1955,1137,513,233,76)):
    rows = [(p,s) for p,s in rows if p%m in masks[m]]
    assert len(rows) == count
assert sha256("".join(f"{p},{s}\n" for p,s in rows).encode()).hexdigest() == (
    "61af89ef562e31bb8cf84cf36d91d4a17a152fca4326a207e8a9e87496050be4")
assert gcd(prod(p for p,_ in rows),M) == 1
assert all(pow(3,4104,p*p) != p*p-1 for p,_ in rows)
print("PASS original shallow state: no diagonal owner-33 pair")
