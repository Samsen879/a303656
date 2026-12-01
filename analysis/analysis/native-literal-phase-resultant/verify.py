from collections import Counter

p = 271
n = 179 + 216*p*25**27

def order(t):
    return next(d for d in range(1, p) if pow(t, d, p) == 1)

assert (order(9), order(25)) == (15, 27)
for j0, expected in [(1, []), (2, [(9, 26, 165)])]:
    b = pow(25, j0, p)
    roots = [t for t in range(1, p) if pow(t, 45, p) == pow(b, 45, p)]
    assert Counter(map(order, roots)) == {27: 9, 135: 36}
    hits = []
    for i in range(0, 15, 3):
        for j in range(j0, 27, 3):
            m = n - 9**i - 25**j
            assert m > 0
            if m % p == 0:
                hits.append((i, j, m//p % p))
    assert hits == expected
    compressed = set()
    for t in roots:
        x = n*pow(1+t, -1, p) % p
        y = t*x % p
        if pow(x, 5, p) == 1 and pow(y, 9, p) == pow(b, 9, p):
            compressed.add((x, y))
    assert compressed == {(pow(9,i,p), pow(25,j,p)) for i,j,_ in hits}

print('Both literal coset controls verified.')
