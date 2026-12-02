import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import comb, floor, isqrt, prod
from pathlib import Path

Z, EPS = 2**26, F(27, 10000)
PANEL = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
C0 = F(99, 100)*F(693147, 10**6)*2**30
A0, B0 = F(91, 100)*C0, F(621, 1000)*C0
GAMMA = {8: F(1, 2), 11: F(3, 5), 13: F(2, 3)}
SPEED = ((2, 2, 4), (4, 8, 16), (8, 16, 32))

def kind(d):
    return 0 if d % 2 else 1 if d % 8 == 4 else 2 if d % 8 == 0 else -1

def mark(d, j):
    return 8 if j == 2 else 11 if d % 11 == 0 else 13 if d % 13 == 0 else 0

def tag(d, b):
    return int(d % b == 0), min(2, sum(d % p == 0 for p in PANEL))

def count2(x, j):
    return ((x+1)//2, (x//4+1)//2, x//8)[j]

def subsets(primes):
    rows = [(1, 0)]
    for p in primes:
        rows += [(q*p, k+1) for q, k in rows]
    return rows

def coeffs(on, off, t):
    def exact(k, w):
        return (-1)**(w-k)*comb(w, k) if 0 <= k <= w else 0
    out = []
    r = t-len(on)
    for q, w in subsets([p for p in PANEL if p not in on | off]):
        v = exact(r, w) if t < 2 else int(w == 0)-sum(
            exact(k, w) for k in range(max(0, r)))
        if v:
            out.extend((prod(on)*q*s, v*(-1)**i) for s, i in subsets(off))
    return out

def orbit(b, m):
    out, x = [1], b % m
    while x != 1:
        out.append(x)
        x = b*x % m
    return out

def refund(ln):
    for m, gamma in GAMMA.items():
        A, B = orbit(3, m), orbit(5, m)
        f = Counter((x+y) % m for x in A for y in B)
        assert F(max(f.values()), min(len(A), len(B))) == gamma
    z = ln(F(Z))[0]
    short = {8: 4*count2(Z, 2), 11: 0, 13: 0}
    for j, w in ((0, 1), (1, 4)):
        short[11] += w*count2(Z//11, j)
        short[13] += w*(count2(Z//13, j)-count2(Z//143, j))
    assert tuple(short.values()) == (33554432, 6100807, 4692928)
    powers = []
    for p in PANEL:
        row, q = [], p
        while q <= Z:
            row.append(q)
            q *= p
        powers.append((row, q))

    refunds, receipts = [], []
    for b, A in ((3, A0), (5, B0)):
        Dmax = floor(32*F(b, 2)*(A-38))
        assert Dmax < 2**38 and Z < min(A0, B0)-38
        bad = defaultdict(list)

        def exclude(n, t):
            d = n if t == 2 else 4*n
            g = tag(n, b)[0]
            while d <= Dmax and d//n <= Z:
                j = kind(d)
                m = mark(d, j)
                if d > Z and m:
                    bad[j, g, t, m].append(d)
                d *= 4 if d == n else 2

        for i, (row, _) in enumerate(powers):
            for p in row:
                exclude(p, 1)
                for nextrow, _ in powers[i+1:]:
                    for q in nextrow:
                        exclude(p*q, 2)
        for row in bad.values():
            row.sort()
        kinds = [kind(k) for k in range(Dmax//Z+1)]
        tags = [tag(k, b) for k in range(Dmax//Z+1)]
        marks = [mark(k, j) for k, j in enumerate(kinds)]
        saved = sum(F(v, 2)*(1-F(17, 16)*GAMMA[m]) for m, v in short.items())
        counts, both = Counter(), Counter()
        for j in range(3):
            for m in ((8,) if j == 2 else (11, 13)):
                for g, t in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2)):
                    on = ({b} if g else set()) | ({m} if m != 8 else set())
                    off = (set() if g else {b}) | ({11} if m == 13 else set())
                    terms = coeffs(on, off, t)
                    if not terms:
                        continue
                    s0 = SPEED[j][t]
                    s = s0*(F(b, 2) if g else 1)
                    D1 = floor(s*(A-38))
                    D2 = floor(s0*(min(A0, B0)-38))
                    assert Z < D2 <= D1 <= Dmax

                    def lower_count(D):
                        raw = sum(v*(count2(D//q, j)-count2(Z//q, j))
                                  for q, v in terms)
                        assert raw >= 0
                        missing = 0
                        for k in range(1, D//Z+1):
                            if (kinds[k], tags[k], marks[k]) != (j, (g, t), m):
                                continue
                            y = D//k
                            if y > Z:
                                missing += floor(((1+EPS)*y-(1-EPS)*Z)/z)
                            missing += isqrt(y)
                        missing += sum(count2(D//q, j) for _, q in powers)
                        if j == 2:
                            missing += sum(tags[k] == (g, t)
                                           for k in range(1, D//(2*Z)+1))
                        missing += bisect_right(bad[j, g, t, m], D)
                        return (1 if j == 0 else 4)*max(0, raw-missing)

                    c1, c2 = lower_count(D1), lower_count(D2)
                    counts[m] += c1
                    both[m] += c2
                    gamma = GAMMA[m]
                    saved += ((1-F(9, 8)*gamma)*c1 + gamma*c2/16)/(2*s)
        receipts.append(tuple((counts[m], both[m]) for m in GAMMA))
        refunds.append(saved)
    assert receipts == [
        ((7017141184, 4027949116), (581234744, 341777984), (444477400, 261335505)),
        ((5646866868, 4027949116), (461946974, 341777984), (356270970, 261335505)),
    ]
    assert refunds == [F(693579014219, 7680), F(430811770107, 6400)]
    return refunds

def pin(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest, path
    return data.decode()

def swap(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new, 1)

tree = Path(sys.argv[1]).resolve()
root = tree/"a303656-codex-audit/updates"
stage = tree/"a303656-stage-L20-ranked"
base = "c6faad4ba07aff12b5ceef830da1b89fee2f88cb0dc936b2f4165b8acb56f482"
b = pin(stage/"replay_L20.py", base)
p = pin(stage/"replay_L20_prefix.py",
        "b1061baa1466e2697d5c03df05b25e8c26568bcaa9508de67e8989033325aef2")
r = pin(stage/"replay_L20_ranked.py",
        "dc6e8853c16b259d6991399e4e6401c7522485ff5f6d58c168019becc5ecd7b5")
g = {}
exec(pin(root/"wave-309/sources/2458/guards.py",
         "93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"), g)
R = refund(g["ln"])
edits = (
    ("r(F(3,2)*(M*(1/a+1/b)+F(3,8)*T/b**2))",
     "r(F(1)*(M*(1/a+1/b)+F(3,8)*T/b**2))"),
    ("r(F(3,4)*Phi)", "r(F(1,2)*Phi)"),
)
marker = "    raw=edit(raw,"
b = swap(b, marker, "".join(f"    raw=edit(raw,{x!r},{y!r})\n" for x,y in edits)+marker)
p = swap(p, base, sha256(b.encode()).hexdigest())
p = swap(p, "165482743661983233,165450625939344202",
         "134675990993925668,134643873271286638")
for t, value in zip(("t3", "t5"), R):
    key = "{rat("+t+"/2)}"
    p = swap(p, key, key+"-"+f"{{cls}}({value.numerator},{value.denominator})")
rank, env = {"__name__": "audit"}, {"__name__": "audit"}
exec(r, rank)
exec(p, env)

def profile(ln):
    rows = rank["profile"](ln)
    assert all(F(3*Z, 4)+t/2 > x for (_, t), x in zip(rows, R))
    return rows

env["order"] = profile
env["replay"](b.encode(), root, "order", sys.argv[2])
