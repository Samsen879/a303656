from collections import Counter
from math import isqrt

def cycle(a, q):
    seen, out, x = {}, [], 1 % q
    while x not in seen:
        seen[x] = len(out)
        out.append(x)
        x = a*x % q
    return out[seen[x]:]

for A, B in [(3, 5), (7, 13)]:
    for j in range(2, 9):
        q = 2**j
        C = Counter((a+b) % q for a in cycle(A, q) for b in cycle(B, q))
        assert set(C) == set(range(0, q, 2)) and len(set(C.values())) == 1
    for M in (1, 3, 7, 9, 21, 27, 45, 119):
        D = len(cycle(B, M))
        k = (D & -D).bit_length() + 1
        q0 = 2**k*M
        for j in range(k, k+4):
            q = 2**j*M
            C = set(cycle(B, q))
            assert all((r+q0) % q in C for r in C)

# For the separate second-axis law, one fewer dyadic bit can fail.
for B, M in [(5, 3), (13, 7)]:
    C = set(cycle(B, 8*M))
    assert 1 in C and 1+4*M not in C

def powers(a, bound):
    x = 1
    while x <= bound:
        yield x
        x *= a

X = 3*2**14
b = bytearray(2*X+1)
for a in range(isqrt(2*X)+1):
    for z in range(isqrt(2*X-a*a)+1):
        b[a*a+z*z] = 1
assert all(b[u] == (u % 9 == 0 and b[u//9]) for u in range(3, 2*X+1, 3))

for A, B in [(3, 5), (7, 13)]:
    shifts = [a+d for a in powers(A, 2*X) for d in powers(B, 2*X)]
    counts = [0, 0, 0]
    for s in shifts:
        for n in range(max(X+1, s), 2*X+1):
            counts[n % 3] += b[n-s]
    print((A, B), len(shifts), counts)
