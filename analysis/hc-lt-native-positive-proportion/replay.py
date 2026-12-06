from math import isqrt

def boolean_norm(m):
    for p in range(3, isqrt(m) + 1, 4):
        parity = 0
        while m % p == 0:
            m //= p
            parity ^= 1
        if parity:
            return False
        if p*p > m:
            break
    return m % 4 != 3

X, k = 2*3**24 + 20, 14
A = 3**k
Y = 2*X // (8*A)
norms = {a*a + b*b for a in range(isqrt(Y) + 1)
         for b in range(isqrt(Y - a*a) + 1)}
for rho in (10, 14):
    d0 = int(rho == 14)
    c0 = next(c for c in range(0, 8, 2)
              if (3**c + 5**d0 - rho + 8) % 32 == 0)
    H = [3**c + 5**d for c in range(k+1, X.bit_length()) if c % 8 == c0
         for d in range(d0, X.bit_length(), 8*A)
         if 2*(3**c + 5**d) <= X and 8*5**d <= X]
    ns = [n for n in range(X + (5**d0 + 2*A - X) % (3*A), 2*X+1, 3*A)
          if n % 32 == rho]
    counts = []
    for n in ns:
        assert n % 24 == rho
        count = 0
        for h in H:
            u, rem = divmod(n-h, 8*A)
            assert rem == 0 and u % 12 == 1
            assert boolean_norm(n-h) == (u in norms)
            count += u in norms
        counts.append(count)
    print(rho, len(ns), len(H), sum(counts), sum(t*t for t in counts),
          [next(n for n, t in zip(ns, counts) if t == i) for i in range(3)])
