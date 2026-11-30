from math import isqrt

def chi(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def predicted(p):
    if p in (5, 17, 59) or chi(17, p) == -1:
        return 0
    if chi(59, p) == -1:
        return 2
    r = next(r for r in range(1, p) if (r*r - 59) % p == 0)
    return 4 if chi(44 + 2*r, p) == 1 else 0

def exhaustive(p):
    return sum(
        (y*y + 2*(u*u - 1)) % p == 0
        and (1 + 3*u*u + 5*u*y) % p == 0
        for u in range(p) for y in range(p)
    )

for p in range(3, 200, 2):
    if all(p % d for d in range(2, isqrt(p) + 1)):
        assert predicted(p) == exhaustive(p), p
print("Verified all odd primes through 199")

