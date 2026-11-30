from math import isqrt

def factor(n):
    out = []
    for p in range(2, isqrt(n) + 1):
        if p * p > n:
            break
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p, e))
    if n > 1:
        out.append((n, 1))
    return out

s, t = (3**c + 5**5 for c in (4, 10))
h = (t-s)//9
for X, n, expected in [
    (2**24, 17624315, [(False, True), (True, True)]),
    (2**37, 171377602643, [(False, True), (False, True)]),
]:
    Y = isqrt(X)//4
    assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
    rows = []
    for u in (s, t):
        assert u % 7 != 2 and (n-u) % 9 == 0
        m = (n-u)//9
        assert m % 24 == 5
        f = factor(m)
        odd = [e for p, e in f if p <= Y and p % 4 == 3 and e % 2]
        rows.append((not odd, 1 not in odd))
        print(Y, m, f, rows[-1])
    assert rows == expected
assert h == 6552 and all(h % p**3 for p in (11, 19))

