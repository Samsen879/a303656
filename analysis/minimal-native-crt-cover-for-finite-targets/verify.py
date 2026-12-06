from math import isqrt, lcm

def factor(n):
    f = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = 1
    return f

def gates(r):
    f = factor(r)
    g = {p: e+1 for p, e in f.items() if p % 4 == 3 and e % 2}
    if len(g) % 2:
        g[2] = f.get(2, 0)+2
    return tuple(sorted(g.items()))

def table(n, cmax, dmax):
    return [(c, d, n-3**c-5**d)
            for c in range(cmax+1) for d in range(dmax+1)
            if 3**c+5**d <= n]

def optimum(residuals):
    profiles = [dict(g) for g in {gates(r) for r in residuals} - {()}]
    rows = [
        row for i, row in enumerate(profiles)
        if not any(i != j and all(p in row and row[p] <= e
                                  for p, e in other.items())
                   for j, other in enumerate(profiles))
    ]
    levels = {}
    for i, row in enumerate(rows):
        for p, e in row.items():
            depths = levels.setdefault(p, {})
            depths[e] = depths.get(e, 0) | (1 << i)
    state = {0: 1}
    for p, depths in levels.items():
        nxt, hit = state.copy(), 0
        for e, bits in sorted(depths.items()):
            hit |= bits
            for mask, value in state.items():
                key, cost = mask | hit, value * p**e
                nxt[key] = min(nxt.get(key, cost), cost)
        state = nxt
    return state[(1 << len(rows))-1]

def accepts(r, factors):
    if r == 0:
        return True
    for p, e in factors.items():
        odd, v = r, 0
        while odd % p == 0:
            odd //= p
            v += 1
        if p == 2 and e >= v+2 and odd % 4 == 3:
            return False
        if p % 4 == 3 and e > v and v % 2:
            return False
    return True

for n, cm, expected in [
    (386, 5, (512, 5184, 10368, 10368)),
    (2026, 6, (15488, 189728, 1707552, 1707552, 1707552)),
]:
    dm = len(expected)-1
    assert 3**(cm+1) > n and 5**(dm+1) > n and 3**cm+5**dm <= n
    for d, M in enumerate(expected):
        residuals = [r for _, _, r in table(n, cm, d)]
        assert optimum(residuals) == M
        f = factor(M)
        good = [r for r in residuals if accepts(r, f)]
        assert len(good) == sum(not gates(r) for r in residuals)
        for r in good:
            assert any(isqrt(r-a*a)**2 == r-a*a
                       for a in range(isqrt(r//2)+1))

assert optimum([384, 380, 378, 352]) == 10368
assert optimum([2024, 1992, 1944, 1778]) == 1707552

rows = [gates(r) for _, _, r in table(386, 5, 3) if gates(r)]
assert lcm(*(min(p**e for p, e in row) for row in rows)) == 3415104

def extends_d0(M):
    f = factor(M)
    return all(not accepts(r, f) for _, _, r in table(386, 5, 1)
               if gates(r))

assert extends_d0(41472)
assert all(not extends_d0(m) for m in range(512, 41472, 512))
