#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/overlap.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from targets import fk, all_counts, iroot


def dims(p, q):
    h, g = fk.periods(p)
    a = q**fk.factorize(h).get(q, 0)
    b = q**fk.factorize(g).get(q, 0)
    return h//a, g//b, a, b


def both(p, s, q):
    return tuple(lcm(x, y) for x, y in zip(dims(p, q), dims(s, q)))


def groups(ps):
    tab = defaultdict(list)
    for p in ps:
        tab[fk.top_prime(p)].append(p)
    for q, group in sorted(tab.items()):
        for p, s in combinations(group, 2):
            yield q, p, s


def smaller(x, y):
    # Compare ratios by cross multiplication, preserving the first witness.
    if x is None or y[0]*x[1] < x[0]*y[1]:
        return y
    return x


def output(p, c, A, B):
    xs = fk._coset(3**c[0], 9, A, p)
    ys = fk._coset(5**c[1], 25, B, p)
    return xs, ys


def full(p, s, q, c):
    """Loop over every joint point once. Sum over low cells for each pair of targets."""
    r, t, a, b = both(p, s, q)
    R, T = r*t, a*b
    xp, yp = output(p, c, r*a, t*b)
    xs, ys = output(s, c, r*a, t*b)
    n, m, n2, m2 = [0]*p, [0]*s, [0]*p, [0]*s
    cross = [0]*(p*s)
    overlap = [0]*(p*s)
    saving = [0]*(p*s)
    for i in range(r):
        for j in range(t):
            left, right, hits = Counter(), Counter(), Counter()
            for A in range(i, r*a, r):
                u, v = xp[A], xs[A]
                for B in range(j, t*b, t):
                    z, w = (u+yp[B]) % p, (v+ys[B]) % s
                    left[z] += 1
                    right[w] += 1
                    hits[z*s+w] += 1
            for z, h in left.items():
                n[z] += h
                n2[z] += h*h
                if "--direct" in sys.argv:
                    k = z*s
                    for w, g in right.items():
                        cross[k+w] += 2*h*g
            for w, g in right.items():
                m[w] += g
                m2[w] += g*g
            for ix, count in hits.items():
                z, w = divmod(ix, s)
                assert count <= min(left[z], right[w])
                overlap[ix] += count
                saving[ix] += count*(2*(left[z]+right[w])-count)
    if "--direct" not in sys.argv:
        # Only common low residues are needed for the additive cross term.
        i, j, k, ell = dims(p, q)
        a0, b0, k0, ell0 = dims(s, q)
        d, e = gcd(i, a0), gcd(j, b0)
        hist = []
        for pp, aa, bb in ((p, i*k, j*ell), (s, a0*k0, b0*ell0)):
            xx, yy = output(pp, c, aa, bb)
            table = defaultdict(Counter)
            for l, U in enumerate(xx):
                for v, V in enumerate(yy):
                    table[l % d, v % e][(U+V) % pp] += 1
            hist.append(table)
        scale = 2*(T//(k*ell))*(T//(k0*ell0))
        for key, counter in hist[0].items():
            other = hist[1][key]
            for z, h in counter.items():
                index = z*s
                factor = h*scale
                for w, g in other.items():
                    cross[index+w] += factor*g
    for mod, arr in ((p, n), (s, m)):
        assert arr == [k*(R*T//prod(fk.periods(mod))) for k in fk.fibre_counts(mod, c)]
    assert sum(overlap) == R*T
    worst = worst2 = maxcases = None
    pos = meet = fail = maxnum = maxmeet = 0
    top = max(n)+max(m)
    best_union = best_U = 0
    best_z = best_w = 0
    for z, h in enumerate(n):
        for w, g in enumerate(m):
            ix = z*s+w
            e = overlap[ix]
            additive = n2[z]+m2[w]+cross[ix]
            union = additive-saving[ix]
            assert R*additive >= (h+g)**2
            assert R*union >= (h+g-e)**2
            assert 4*union >= additive >= union >= 0
            assert (saving[ix] > 0) == (e > 0)
            if union > best_U:
                best_U, best_z, best_w = union, z, w
            best_union = max(best_union, h+g-e)
            if h and g:
                pos += 1
                meet += e > 0
                fail += R*union < (h+g)**2
                worst = smaller(worst, (union, additive, z, w))
                worst2 = smaller(worst2, (R*union, (h+g)**2, z, w))
            if h+g == top:
                maxnum += 1
                maxmeet += e > 0
                maxcases = smaller(maxcases, (union, additive, z, w))
    i = n.index(max(n))
    j = m.index(max(m))
    receipt = sparse(p, s, q, c, i, j)
    ix = i*s+j
    assert receipt == (R, T, n[i]+m[j], overlap[ix], n2[i]+m2[j]+cross[ix], saving[ix])
    return (R, T, pos, meet, fail, maxnum, maxmeet, top, best_union, best_U,
            best_z, best_w, *worst, *worst2, *maxcases)


@lru_cache(None)
def fibres(p, c, z):
    return fk.fibre(p, c, z)


def sparse(p, s, q, c, z, w):
    """CRT cross-check. Enumerate compatible full hits, not the whole product."""
    r, t, a, b = both(p, s, q)
    R, T = r*t, a*b
    v = dims(p, q)
    u = dims(s, q)
    P, S = fibres(p, c, z), fibres(s, c, w)
    total = sq = 0
    lows, common = [], []
    for pts, (i, j, k, ell) in ((P, v), (S, u)):
        B = T//(k*ell)
        A = R//(i*j)
        low = Counter((x % i, y % j) for x, y in pts)
        broad = Counter((x % gcd(v[0], u[0]), y % gcd(v[1], u[1])) for x, y in pts)
        total += A*B*len(pts)
        sq += A*B*B*sum(cnt*cnt for cnt in low.values())
        lows.append((low, B))
        common.append((broad, B))
    sq += 2*common[0][1]*common[1][1]*sum(k*common[1][0][a]
                                             for a, k in common[0][0].items())
    d, e = [gcd(i, j) for i, j in zip(fk.periods(p), fk.periods(s))]
    left, right = defaultdict(list), defaultdict(list)
    for x, y in P:
        left[x % d, y % e].append(lows[0][0][x % v[0], y % v[1]]*lows[0][1])
    for x, y in S:
        right[x % d, y % e].append(lows[1][0][x % u[0], y % u[1]]*lows[1][1])
    # Count intersections per low pair via frequencies with full gcd constraints.
    def partition(pts, D):
        cells = defaultdict(Counter)
        for x, y in pts:
            cells[x % d, y % e][x % D[0], y % D[1]] += 1
        return cells
    A, B = partition(P, v), partition(S, u)
    # The same low pair can occur at several full gcd residues.
    pairs = Counter()
    C = twice = 0
    for key in A.keys() & B.keys():
        C += len(left[key])*len(right[key])
        twice += 2*(sum(left[key])*len(right[key])+sum(right[key])*len(left[key]))
        for x, k in A[key].items():
            for y, ell in B[key].items():
                pairs[x, y] += k*ell
    assert C == sum(pairs.values())
    saved = twice-sum(n*n for n in pairs.values())
    assert R*(sq-saved) >= (total-C)**2
    assert 4*(sq-saved) >= sq >= saved >= 0
    return R, T, total, C, sq, saved


def census(rows):
    cnt = Counter()
    worst = worst2 = maxjoin = allz = None
    for q, p, s in groups(fk.inert_primes(7, 500)):
        for c in fk.CLASSES:
            data = full(p, s, q, c)
            R, T, pos, meet, fail, nm, cm, top, bun, bu, z, w = data[:12]
            cnt.update(groups=1, all=p*s, cells=R*T, nonempty=pos, overlap=meet,
                       below=fail, maxima=nm, meetmax=cm, maxmeanstrict=(bun<top),
                       max2strict=(R*bu<top**2))
            iden = (p, s, ''.join(map(str, c)))
            worst = smaller(worst, (*data[12:16], *iden))
            worst2 = smaller(worst2, (*data[16:20], *iden))
            maxjoin = smaller(maxjoin, (*data[20:24], *iden))
            allz = smaller(allz, (R*bu, top**2, z, w, *iden))
            rows.append(",".join(map(str, (q, *iden, *data))))
    print("census", sorted(cnt.items()))
    for label, val in zip(("U/add", "U/mean", "max choices U/add", "sup U/(sum max)^2"),
                          (worst, worst2, maxjoin, allz)):
        print(label, F(*val[:2]), val, flush=True)


def smooth(rows):
    for x in (250, 500, 1000, 2000, 4000, 10000):
        y = iroot(x**453, 1000)
        ps = [p for p in fk.inert_primes(x+1, 2*x)
              if all(q**j <= y for q, j in fk.factorize(p-1).items())]
        maxim, diag = {}, {}
        for p in ps:
            for c, zero, mx, z in all_counts(p, False):
                maxim[p, c] = 0 if zero >= mx else z
                r, t, a, b = dims(p, fk.top_prime(p))
                lo = Counter((i % r, j % t) for i, j in fibres(p, c, maxim[p, c]))
                diag[p, c] = F(sum(v*v for v in lo.values()), r*t*(a*b)**2)
        cnt = Counter()
        min_diag = None
        worst = worst2 = None
        for q, p, s in groups(ps):
            for c in fk.CLASSES:
                z, w = maxim[p, c], maxim[s, c]
                R, T, total, C, sq, save = sparse(p, s, q, c, z, w)
                cnt.update(groups=1, overlap=(C>0), below=(R*(sq-save)<total**2))
                ratio = max(diag[p, c], diag[s, c]) / F(total, R*T)**2
                min_diag = ratio if min_diag is None else min(min_diag, ratio)
                assert 1 <= ratio <= F(R*(sq-save), total**2)
                cc = ''.join(map(str, c))
                worst = smaller(worst, (sq-save, sq, p, s, cc, z, w))
                worst2 = smaller(worst2, (R*(sq-save), total**2, p, s, cc, z, w))
                rows.append(",".join(map(str, (x, p, s, q, cc, z, w, R, T, total, C, sq, save))))
        print("smooth", x, y, len(ps), cnt["groups"], cnt["overlap"], cnt["below"],
              F(*worst[:2]), worst[2:], F(*worst2[:2]), worst2[2:], min_diag, flush=True)


if __name__ == "__main__":
    for f, stem, header in [
            (census, "overlap", "q,p,s,c,R,T,nonempty,overlap,below,maxpairs,maxmeet,top,bestunion,bestU,z,w,minU,add,z1,w1,minRU,total2,z2,w2,minmaxU,addmax,z3,w3"),
            (smooth, "smooth_overlap", "X,p,s,q,c,z,w,R,T,total,common,add,saved")]:
        rows = [header]
        f(rows)
        data = ("\n".join(rows)+"\n").encode()
        path = Path(__file__).with_name("receipts") / (stem + ".csv")
        if sys.argv[1:] == ["--write"]:
            path.write_bytes(data)
        assert path.read_bytes() == data
        print(path.name, len(rows)-1, sha256(data).hexdigest(), "PASS", flush=True)
