from collections import Counter
from math import comb, prod

def indices(d, n):
    if d == 0:
        yield ()
    else:
        for i in range(n + 1):
            for a in indices(d - 1, n - i):
                yield (i,) + a

def check(p, d):
    k = 2*p + 3
    q = p**k
    I = list(indices(d, 2*p))
    E = [[prod(comb(i + 1 + p*x, y)
               for i, (x, y) in enumerate(zip(a, b))) % q
          for b in I] for a in I]
    n = len(I)

    def val(x):
        if not x:
            return k
        v = 0
        while x % p == 0:
            x //= p
            v += 1
        return v

    got = []
    for s in range(n):
        v, i, j = min((val(E[i][j]), i, j)
                      for i in range(s, n) for j in range(s, n))
        assert v < k
        got.append(v)
        E[s], E[i] = E[i], E[s]
        for row in E[s:]:
            row[s], row[j] = row[j], row[s]
        f = p**v
        inverse = pow(E[s][s] // f, -1, q // f)
        for i in range(s + 1, n):
            c = E[i][s] // f * inverse % (q // f)
            if c:
                E[i][s+1:] = [(x-c*y) % q for x, y in
                              zip(E[i][s+1:], E[s][s+1:])]

    want = []
    for a in I:
        if max(a) >= p:
            continue
        m, t = sum(a), sum(x != 0 for x in a)
        if m == 1:
            want += [0, p, 2*p]
        elif m == 2 and t == 1:
            want += [0, p+1, 2*p+2]
        elif m == 2:
            want += [0, p+1, p+1, 2*p, 2*p, 2*p+2]
        elif 3 <= m <= p+1:
            want += [m-1] + [p+m-1]*(t-1) + [p+m]
        else:
            want += [m]
    assert got == sorted(want)
    print(p, d, n, sorted(Counter(got).items()))

for p, ds in [(3, (1,2,3)), (5, (1,2,3)), (7, (1,2))]:
    for d in ds:
        check(p, d)
