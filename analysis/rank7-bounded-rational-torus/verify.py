from hashlib import sha256
from math import gcd, isqrt
from time import perf_counter

S = 5**35
d = 1 - S*S

def test_engine(n):
    def mul(a, b):
        if not a or not b:
            return []
        w = (2*n.bit_length() + min(len(a), len(b)).bit_length() + 7)//8
        x = int.from_bytes(b"".join(v.to_bytes(w, "little") for v in a), "little")
        y = int.from_bytes(b"".join(v.to_bytes(w, "little") for v in b), "little")
        z = (x*y).to_bytes(w*(len(a)+len(b)-1), "little")
        return [int.from_bytes(z[i:i+w], "little") % n
                for i in range(0, len(z), w)]

    def rem(a, b):
        assert b[-1] == 1
        k = len(a) - len(b) + 1
        if k <= 0:
            return a
        if len(b) <= 17 or k <= 8:
            a = a[:]
            for i in range(k-1, -1, -1):
                u = a[i+len(b)-1]
                if u:
                    for j, v in enumerate(b[:-1]):
                        a[i+j] = (a[i+j]-u*v) % n
            return a[:len(b)-1]
        # Power-series inversion of the reversed monic divisor.
        inv, rev = [1], b[::-1]
        while len(inv) < k:
            m = min(k, 2*len(inv))
            correction = [(-v) % n for v in mul(inv, rev[:m])[:m]]
            correction[0] = (correction[0]+2) % n
            inv = mul(inv, correction)[:m]
        q = mul(a[::-1][:k], inv)[:k][::-1]
        qb = mul(q, b)
        return [(a[j]-qb[j]) % n for j in range(len(b)-1)]

    def tree(points):
        assert points and len(points) & (len(points)-1) == 0
        rows = [[[-v % n, 1] for v in points]]
        while len(rows[-1]) > 1:
            row = rows[-1]
            rows.append([mul(row[i], row[i+1])
                         for i in range(0, len(row), 2)])
        return rows

    def test(babies, giants):
        f = tree(babies)[-1][0]
        rows = tree(giants)
        residues = [rem(f, rows[-1][0])]
        for row in reversed(rows[:-1]):
            residues = [rem(residues[i//2], g) for i, g in enumerate(row)]
        value = 1
        for r in residues:
            value = value*(r[0] if r else 0) % n
        return gcd(n, value)

    return test

def torus(D, n):
    def mul(u, v):
        a, b = u
        c, e = v
        return (a*c+D*b*e) % n, (a*e+b*c) % n

    def power(w, e):
        assert e >= 0
        r = (1, 0)
        while e:
            if e & 1:
                r = mul(r, w)
            w = mul(w, w)
            e //= 2
        return r

    def run(first, step, length):
        result = []
        for _ in range(length):
            result.append(first[0])
            first = mul(first, step)
        return result

    return power, run

def data(n):
    assert gcd(n, 2*S*d) == 1
    a = pow(S, -1, n)
    return [(d, (a, a)), (-d, (S % n, 1))]

def panel(n, B):
    result = []
    check = test_engine(n)
    for D, w in data(n):
        power, run = torus(D, n)
        step = power(w, n)
        result.append(check(run((1, 0), w, B), run(step, step, B)))
    return result

def prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p)+1))

n = 239*359
assert all(prime(p) and p % 4 == 3 and n % (p*p)
           for p in (239, 359))
assert panel(n, 4) == [n, 359]
for D, w in data(n):
    power, _ = torus(D, n)
    for m in (n-1, n+1):
        for sign in (-1, 1):
            for k in range(4):
                for j in range(4):
                    assert gcd(n, power(w, m+sign*4*k)[0]-power(w, j)[0]) == 1
D, w = data(n)[0]
power, _ = torus(D, n)
assert gcd(n, power(w, 2*n)[0]-power(w, 2)[0]) == 239

C, residue = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200,
                    441*39929)
assert residue == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
start = perf_counter()
result = panel(C, 1024)
assert result == [1, 1]
count = sum(gcd(a, b) == 1 for a in range(2, 512) for b in range(2, a))
assert count == 79085
print(result, count, round(perf_counter()-start, 3))
