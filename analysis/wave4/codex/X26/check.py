from math import lcm

def crt(residues):
    x, modulus = 0, 1
    for a, q in residues:
        x += modulus * ((a - x) * pow(modulus, -1, q) % q)
        modulus *= q
    return x, modulus

def valuation(x, p):
    assert x > 0
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v

def check(n8, cases):
    primes = (7, 11, 19, 23, 31, 43)
    assert all(p % 4 == 3 and all(p % d for d in range(2, p)) for p in primes)
    pairs = list(zip(primes[::2], primes[1::2]))
    period = lcm(*(p * (p - 1) for p in primes))
    conditions = [(n8, 8)]
    seeds = [3**c + 5**d for c, d, _, _ in cases]
    for seed, pair in zip(seeds, pairs):
        for p in pair:
            assert (seed - 10) % p
            assert all((seed - other) % p for other in seeds if other != seed)
            conditions.append((seed + p, p*p))
    coordinates = [[(1 if n8 == 3 else 0, 8)], [(0, 8)]]
    for a, q in conditions[1:]:
        x, y = next((x, y) for x in range(q) for y in range(q)
                    if (x*x + y*y + 10 - a) % q == 0)
        coordinates[0].append((x, q))
        coordinates[1].append((y, q))
    x, modulus = crt(coordinates[0])
    y, _ = crt(coordinates[1])
    n = (x + modulus)**2 + y*y + 10
    assert all(n % q == a % q for a, q in conditions)
    for j, (c, d, e, r) in enumerate(cases):
        q = 2**(e + 3)
        for c_step in (0, 1):
            v = c + c_step*period
            lifts = [d + j*period for j in range(2**e)
                     if (n - pow(3, v, q) - pow(5, d + j*period, q)) % q == 2**e*r]
            assert len(lifts) == 1
            for i, pair in enumerate(pairs):
                for p in pair:
                    residual = (n - pow(3, v, p*p) - pow(5, lifts[0], p*p)) % (p*p)
                    assert (residual == p) if i == j else (residual % p != 0)
        if (n - seeds[j]) % q == 2**e*r:
            residual = n - seeds[j]
            assert valuation(residual, 2) == e and (residual >> e) % 8 == r
            assert all(valuation(residual, p) == 1 for p in pairs[j])
    print(n8, 'modulo 8:', len(cases), 'independent classes checked')

check(3, [(0, 0, 0, 1), (0, 1, 0, 5), (0, 2, 0, 1)])
check(2, [(1, 1, 1, 1), (0, 1, 2, 5), (0, 0, 3, 1)])
