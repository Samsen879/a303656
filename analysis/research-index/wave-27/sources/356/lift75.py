from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from inspect import getsource
from itertools import product
from math import gcd, lcm, prod

from crt_gate import row, stripes, profile
from guarded74 import W, G, B, C, P, S, PH0

KEYS = tuple(product((1, 5, 25), repeat=2))
NATIVE = {
    34: (131, 13, 31, 9405461468003061),
    109: (70, 22, 185, 39105236012402669),
    130: (42, 22, 185, 23045409012775412),
}

def shape(period):
    return tuple(gcd(a, 25) for a in period)

def ledgers(V):
    # Retain the original ledger and record the CRT shape of each charge.
    text = getsource(G.ledger)
    text = C.change(
        text,
        "    env=dict(vars(P),REMOVED=removed,M=SimpleNamespace(branches=lambda c,d:menu))",
        '''    source=C.change(source,'        per_mask=[defaultdict(int) for _ in opts]',
                  '        per_mask=[defaultdict(int) for _ in opts]\\n'
                  '        shapes=[defaultdict(int) for _ in opts]')
    source=C.change(source,'                per_mask[i][z]+=W.unit(v)',
                  '                per_mask[i][z]+=W.unit(v)\\n'
                  '                shapes[i][z,shape(R[p])]+=W.unit(v)')
    source=C.change(source,'B[i],old[c,d,D][1])','B[i],old[c,d,D][1],dict(shapes[i]))')
    env=dict(vars(P),REMOVED=removed,shape=shape,M=SimpleNamespace(branches=lambda c,d:menu))'''
    )
    env = dict(vars(G), shape=shape)
    exec(text, env)
    return env["ledger"](PH0, [(None, V)], B.PACK)

def live_mask(i, j):
    small = (25, 25)
    return ((1 << 625) - 1) & ~(row(small, 11, *PH0)[i] |
                                row(small, 151, *PH0)[j])

@cache
def q5(i, j):
    live = live_mask(i, j)
    counts = {K: profile(live, stripes((25, 25), K)) for K in KEYS}
    rho = {K: F(max(h) * prod(K), 625) for K, h in counts.items()}
    return tuple(25*t for t in counts[5, 1]), rho

@cache
def exact_readers():
    R, *_ = W.base()
    coarse = tuple(map(prod, P.REFINED[:4] + B.PACK))
    live = live_mask(10, 0)
    out = []
    for p in (71, 131, 491):
        a, b = R[p]
        assert a % 3 and b % 3 and p % 4 == 3 and (a*b) % 5 == 0
        K = shape((a, b))
        m = P.mask(lcm(a, b), coarse)
        assert m & 2 and all(not P.locals_in_period(lcm(a, b), c) for c in coarse)
        X = [pow(3, 1+2*x, p) for x in range(a)]
        Y = [pow(5, 18*y, p) for y in range(b)]
        f = profile(live, stripes((25, 25), K))
        raw, hits = Counter(), Counter()
        r, s = K
        for x, u in enumerate(X):
            for y, v in enumerate(Y):
                z = (u+v) % p
                raw[z] += 1
                hits[z] += f[(x % r)*s + y % s]
        cap = F(max(raw.values()), a*b)
        assert W.exact(p, a, b, *PH0, 1, [[1]]) == [max(raw.values())]
        joined = F(max(hits.values()) * prod(K), 625*a*b)

        # Independent direct count on the common rectangle.
        U, V = lcm(a, 25), lcm(b, 25)
        direct = Counter((X[x % a]+Y[y % b]) % p
                         for x, y in product(range(U), range(V))
                         if live >> (25*(x % 25)+y % 25) & 1)
        assert F(max(direct.values()), U*V) == joined
        assert joined <= cap*q5(10, 0)[1][K]
        if p == 71:
            assert cap == joined == F(4, 175) > cap*q5(10, 0)[1][1, 1]
        else:
            assert (cap, joined) == {
                131: (F(33, 4225), F(152, 21125)),
                491: (F(4, 1715), F(587, 300125)),
            }[p]
            out.append((m, K, W.unit(cap), W.unit(joined)))
        print("exact reader", p, K, cap, joined, flush=True)
    return tuple(out)

def score(frozen):
    b, outer, sign, mask, place, gm, inner, old, group = frozen
    assert place is None and mask == 18 and sign == F(87, 5*203**2)
    raw = W.columns()
    forms = {p: shape(raw[p][1:]) for p in S}
    plain = P.masked(b, 3)
    assert all((m & 2) or k == (1, 1) for m, k in group)
    assert all((gm[p][0] & 2) or k == (1, 1) for p, k in forms.items())
    check = defaultdict(int)
    for (m, k), r in group.items():
        check[m] += r
    assert dict(check) == outer

    @cache
    def disconnected(loss, delta, ratios, exact):
        rho = dict(zip(KEYS, ratios))
        v = (b[0]+delta, 1-F(loss, 15625), *b[2:])
        u = {m: P.masked(v, m) for m in set(outer) | {gm[p][0] for p in S} | {mask}}

        def factor(m, k):
            return rho[k] if m & 2 else 1

        good = (W.T*prod(v)).__floor__()
        bad = P.ceil(W.T*sign*u[mask]*rho[5, 1])
        B0 = defaultdict(F)
        for (m, k), r in group.items():
            B0[m] += r*factor(m, k)
        if exact:
            for m, k, oldcap, newcap in exact_readers():
                assert group[m, k] >= oldcap
                B0[m] += newcap - oldcap*rho[k]
        bad += sum(P.ceil(u[m]*r) for m, r in B0.items() if m != 3)
        bad += sum(P.ceil(old[p]*u[gm[p][0]]*factor(gm[p][0], forms[p])
                          / P.masked(inner, gm[p][1])) for p in S)
        return good-bad, B0[3]

    def run(loss, delta, cap, rho, exact=False):
        good, r3 = disconnected(loss, delta, tuple(rho[K] for K in KEYS), exact)
        return good-P.ceil(plain*(r3+W.unit(cap)))

    return run

def at(frozen, D, n, exact=False):
    t, u, v, N = NATIVE[n]
    assert tuple(N % p for p in (11,151,163,31,271,251,2251,133)) == (
        10,0,t,u,v,209,0,n)
    a, b = G.MIX
    domain = sum(1 << (x*b+y) for x,y in product(range(a),range(b)) if x % 9 in D)
    den = domain.bit_count()
    masks = row(G.MIX, 163, *PH0)
    peak = max((m & domain).bit_count() for m in masks)
    h = (row(G.MIX,31,*PH0)[u] | row(G.MIX,271,*PH0)[v]) & domain & ~masks[t]
    f, rho = q5(10, 0)
    cap = F(G.dot(f, profile(h, stripes(G.MIX, G.SEP))), den*3125)
    delta = F(peak-(masks[t] & domain).bit_count(), den)
    return score(frozen)(2675, delta, cap, rho, exact)
