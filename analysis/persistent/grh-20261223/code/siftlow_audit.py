# After bash code/siftlow.sh, replay: TMPDIR="$PWD/.work" python3 -I -B -S code/siftlow_audit.py
from collections import defaultdict
from math import gcd, prod, isqrt
from subprocess import check_output


low = [3, 5, 7, 11]
high = [37, 41, 43, 47, 53, 59, 61, 67]
P = low+high
R = 385
N = 8
D = 3**3*prod(p**(N//(1+(p > 7))) for p in P)
U = prod(high)**2
valid = [gcd(6*t+1, R) == 1 for t in range(R)]
classes = [gcd(a, R) for a in range(R)]


def data(name):
    q = {}
    norm = {}
    score = {}
    entry = {}
    for line in check_output([".work/siftlow", name], timeout=120).decode().splitlines():
        tag, *row = line.split()
        z = list(map(int, row))
        if tag == "base":
            assert z == [R, 2, 30, 15, 26, 4]
        elif tag == "group":
            b, x, y, t, top = z
            G = [p for p in high if x <= p <= y]
            assert len(G) == t and all((p*p).bit_length() == b for p in G)
            assert top == 26-b
            q[b] = G
        elif tag == "norm":
            k, g, r, t, x, y = z
            norm[k, g, r, t] = x, y
        elif tag == "score":
            s, x, y = z
            score[b, s] = x, y
        elif tag == "entry":
            k, r, s, v = z
            assert 0 <= r <= s <= 27 and r <= 26
            assert r+s <= 26 or name == 'toyjoint'
            entry[k, r, s] = v
        else:
            assert tag == "end" and z == [3, 8]
    return q, norm, score, entry


def monomials():
    a = [(1, 0, 0, 0, 1)]
    for i, p in enumerate(P):
        z = a.copy()
        for n, k, t, mask, _ in a:
            for h in range(1, (N-k)//(1+(p > 7))+1):
                z.append((n*p**h, k+h*(1+(p > 7)), t+h*(p*p).bit_length(), mask | (1 << i), p))
        a = z
    return a


def coeff(n, mask, g):
    x = D
    for i, p in enumerate(P):
        if (mask >> i) & 1 and p != 3 and g % p:
            x = x*4//3 if p <= 31 else x*2
    assert x % n == 0
    return x//n


def direct_f(top, sample):
    # No power-series or upper rounding here. Sum the admissible monomials.
    weights = {}
    for g in set(classes):
        weights[g] = [(n % R, k, min(top, t), coeff(n, mask, g))
                      for n, k, t, mask, p in sample]
    f = []
    for a, g in enumerate(classes):
        h = [[0]*(top+1) for _ in range(N+1)]
        for r, k, t, w in weights[g]:
            if valid[a*r % R]:
                h[k][t] += w
        for z in h:
            for j in range(top-1, -1, -1):
                z[j] += z[j+1]
        u = [z.copy() for z in h]
        for k in range(1, N+1):
            for j in range(top+1):
                u[k][j] += u[k-1][j]
        f.append((h, u))
    return f


def audit():
    groups, cum, sc, _ = data("toy")
    assert sorted(sum(groups.values(), [])) == high
    gr, exact, _, ent = data("toymatrix")
    assert groups == gr and set(cum) == set(exact)
    gj, full, _, jj = data("toyjoint")
    assert gj == groups and full == exact
    assert {t: x for t,x in jj.items() if t[1]+t[2] <= 26} == ent
    mon = monomials()
    norm_count = pair_count = checks = 0
    # i(lcm) * D/lcm is integral using D above, including at the forced 3.
    num = [coeff(1, mask, 1) for mask in range(1 << len(P))]
    for b, group in groups.items():
        sub = [z for z in mon if z[-1] <= group[-1]]
        top = 26-b
        f = direct_f(top, sub)
        for a, g in enumerate(classes):
            terms = [(U//(p*p), *f[a*p % R]) for p in group]
            for r in range(6):
                for t in range(top+1):
                    x, y = cum[b, g, r, t]
                    z, d = exact[b, g, r, t]
                    h = sum(w*t0[r][t]**2 for w, t0, u in terms)
                    i = sum(w*u[r][t]**2 for w, t0, u in terms)
                    j = sum(w*u[r][t]*(2*u[N][t]-u[r][t]) for w, t0, u in terms)
                    assert (h << 64) <= z*U*D*D and (i << 64) <= x*U*D*D
                    assert (j << 64) <= y*U*D*D
                    assert d == isqrt(z)+int(isqrt(z)**2 != z)
                    norm_count += 1
        totals = defaultdict(int)
        for p in group:
            tag = [(n, k, mask) for n, k, _, mask, s in sub
                   if s < p and 3*p*n >= 2**15 and valid[p*n % R]]
            for n, k, h in tag:
                for v, j, i in tag:
                    lcm = n//gcd(n, v)*v
                    totals[k, j] += (num[i | h]//lcm)*(U//(p*p))
                    pair_count += 1
        for k in range(6):
            x, y = sc[b, k]
            a = sum(v for (r, s), v in totals.items() if max(r, s) <= k)
            c = sum(v for (r, s), v in totals.items() if min(r, s) <= k)
            assert (a << 114) <= x*U*D and (c << 114) <= y*U*D
            checks += 2
        for r in range(N+1):
            for s in range(r, N+1):
                assert totals[r, s] == totals[s, r]
                assert (totals[r, s] << 114) <= ent.get((b, r, s), 0)*U*D
                checks += 1
        for r in range(N+1):
            a = sum(totals[r,s] for s in range(N+1))
            assert (a << 114) <= jj.get((b,r,27), 0)*U*D
            checks += 1
    print("monomials", len(mon), "norm_groups", norm_count, "ordered_pairs", pair_count,
          "integrated_checks", checks)


if __name__ == "__main__":
    audit()
