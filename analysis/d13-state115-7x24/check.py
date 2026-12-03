from math import gcd, prod

d, E = 16416, 9824664692498665570145013293200417
L, U = 616035366399731492102689, 629284043240904691930465
lo, hi = 3688764, 3728218

def exact(n, m):
    q, r = divmod(n, m)
    assert r == 0
    return q

def h(n):
    return 3**n + 1

def phi3(n):
    primes = [p for p in (2, 3, 17, 19) if n % p == 0]
    numerator = denominator = 1
    for mask in range(1 << len(primes)):
        divisor = prod(p for i, p in enumerate(primes) if mask >> i & 1)
        term = 3**(n // divisor) - 1
        if mask.bit_count() % 2:
            denominator *= term
        else:
            numerator *= term
    return exact(numerator, denominator)

M = exact(h(4104)*h(72), h(1368)*h(216)*34226703361)
H = phi3(15504)*exact(phi3(139536), 5302369)
N = exact(h(69768), 2*H)
Q = exact(N, E)
assert M.bit_length() == 4074 and gcd(M, exact(Q, M)) == 1

primes, W = [], d
for r in range(2, 12001):
    if any(r % p == 0 for p in primes if p*p <= r):
        continue
    primes.append(r)
    x = r
    while x*r <= 129187362:
        x *= r
    W *= x
v = pow(2, W, M)
assert gcd(v-1, M) == 1

def axes(a, b, ell):
    return 1+d*a*ell, 1+d*b*ell

def height(a, b, ell):
    return prod(axes(a, b, ell))

assert height(7,24,lo-1) < L <= height(7,24,lo)
assert height(7,24,hi) <= U < height(7,24,hi+1)
assert [r for r in range(17) if (1+7*d*r)%17 in (8,9)] == [14,16]

small = [p for p in primes if p <= 97]
for r, expected in ((14,37), (16,33)):
    left = right = orders = 1
    raw = kept = 0
    for ell in range(lo+(r-lo)%17, hi+1, 17):
        p, q = axes(7,24,ell)
        assert L <= p*q <= U and p*q % 279072 == 246241
        assert E*p*q % 32 == 1 and p % 17 == q % 17
        left, right = left*p % M, right*q % M
        raw += 1
        if all(ell%t and p%t and q%t for t in small):
            orders = orders*(pow(v,ell,M)-1) % M
            kept += 1
    assert (raw, kept) == (2321, expected)
    assert all(gcd(x,M) == 1 for x in (left,right,orders))

p, q = axes(7,24,3720889)
assert N % (E*p*q) == 17440038371613250642279138535284156616225345308470402730
assert 5*(2120739740544-1) < 36*(296728557121-1)
closed = {(3,20), (4,21), (5,22), (6,23), (7,24)}
for a in range(1,8):
    for b in range(a+17, (36*a+4)//5, 17):
        if (a,b) not in closed:
            assert a*b >= 200 and a+b >= 33
assert height(8,25,3380807) < L <= height(8,25,3380808)
assert height(8,25,3416968) <= U < height(8,25,3416969)
print("PASS state 115 (7,24); shared-order cap 3416968")
