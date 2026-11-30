from collections import Counter
from math import comb, prod

def indices(d, n):
    if not d:
        yield ()
    else:
        for i in range(n + 1):
            for a in indices(d - 1, n - i):
                yield (i,) + a

def check(p, radii):
    I = list(indices(len(radii), 2*p))
    k = 2*p*max(radii) + 3
    q = p**k
    E = [[prod(comb(i + 1 + p**r*x, y)
               for i, (r, x, y) in enumerate(zip(radii, a, b))) % q
          for b in I] for a in I]

    def val(x):
        if not x:
            return k
        v = 0
        while x % p == 0:
            x //= p
            v += 1
        return v

    got = []
    for h in range(len(I)):
        v, i, j = min((val(E[i][j]), i, j)
                      for i in range(h, len(I)) for j in range(h, len(I)))
        assert v < k
        got.append(v)
        E[h], E[i] = E[i], E[h]
        for row in E[h:]:
            row[h], row[j] = row[j], row[h]
        g = p**v
        inv = pow(E[h][h] // g, -1, q // g)
        for i in range(h + 1, len(I)):
            c = E[i][h] // g * inv % (q // g)
            if c:
                E[i][h+1:] = [(x-c*y) % q for x, y in
                              zip(E[i][h+1:], E[h][h+1:])]

    want = []
    for a in I:
        if max(a) >= p:
            continue
        m = sum(a)
        w = sum(x*r for x, r in zip(a, radii))
        T = sorted(r for x, r in zip(a, radii) if x)
        if m == 1:
            r, = T
            want += [r-1, p*r, (2*p-1)*r+1]
        elif m == 2 and len(T) == 1:
            r, = T
            want += [2*r-2, (p+1)*r, 2*p*r+2]
        elif m == 2:
            r, s = T
            e = r + (2*p-1)*s
            f = p*(r+s)
            want += [w-2, p*r+s, r+p*s, (2*p-1)*r+s,
                     min(e, f+1), max(e, f+1)+1]
        elif 3 <= m <= p+1:
            D = [w+(p-1)*r for r in T]
            want += [w-1] + D[:-1] + [D[-1]+1]
        else:
            want.append(w)
    assert got == sorted(want)
    print(p, radii, len(I), sorted(Counter(got).items()))

for case in [(3,(1,1)), (3,(1,2)), (3,(1,3)), (3,(3,1,2)),
             (3,(2,2,3)), (5,(1,2)), (5,(2,1,4)), (7,(1,3))]:
    check(*case)
