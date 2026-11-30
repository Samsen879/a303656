from math import gcd, isqrt

rows = [
    (1,32,2467,144,3041811), (1,34,563,2,158203),
    (1,36,443,106,97903), (1,37,2143,160,4594592),
    (1,40,463,16,214832), (1,41,283,2,13301),
    (2,1,487,216,237656), (2,5,307,72,46971),
    (2,9,163,18,13203), (2,13,331,96,109892),
    (2,17,479,102,114481), (2,25,151,6,2265),
    (2,29,643,12,206403), (2,37,227,23,25651),
    (2,41,467,74,108811), (2,45,787,33,309291),
    (2,49,1051,276,1105652), (2,53,751,6,56325),
    (2,61,431,8,18533), (2,65,359,36,64261),
    (2,73,4259,40,1209556), (2,81,347,20,60031),
    (2,85,211,28,44732), (2,89,587,35,171991),
]

def mul(x, y, q):
    a, b = x
    c, d = y
    return (a*c+250*b*d) % q, (a*d+b*c) % q

def beta(m, q):
    x, y = (1, 0), (39480499, 2496966)
    while m:
        if m & 1:
            x = mul(x, y, q)
        y = mul(y, y, q)
        m //= 2
    return x

def target(z):
    return 500*z**4+180*z*z

def tm(m, q):
    y, w = beta(m, q)
    return target(2*y*w % q) % q

def val(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

R, M = 0, 25034856
for c, d, p, r, N in rows:
    g = gcd(M, N)
    assert (r-R) % g == 0
    R += M*((r-R)//g * pow(M//g, -1, N//g) % (N//g))
    M *= N//g
    R %= M

assert 0 < R < M and R % 2 == M % 2 == 0
assert beta(R, 4) == beta(M, 4) == (1, 0)
for c, d, p, r, N in rows:
    assert R % N == r and M % N == 0 and p % 4 == 3
    assert all(p % j for j in range(2, isqrt(p)+1))
    assert beta(N, p*p) == (1, 0)
    x = (c*tm(R, p*p)+d) % (p*p)
    assert x and x % p == 0

P = (3, 7, 11, 19, 23, 31)
for p in P:
    assert beta(R, p*p) == beta(M, p*p) == (1, 0)
D = (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)
forms = {(1,d) for d in D} | {(2,d) for d in range(-31,90,4)}
assert len(forms) == 47
for c, d in forms-{row[:2] for row in rows}:
    e = val(d, 2)
    assert (e+2 <= 6 and d//2**e % 4 == 3) or any(
        val(d, p) in (1, 3) for p in P)
assert (2*tm(R, 4259**2)+73) % 4259**2 == 4259*4017
print("47 gates, e73", 4259*4017)

def recover(b, d1, d2):
    assert b >= 3 and b % 2 and 0 < d1 < d2
    assert d1*d2 == 4*b**4-18*b*b-11
    z, rem = divmod(d1+d2, 20*b)
    if rem or z % 4:
        return None
    x, y = 50*z*z+9-4*b*b, d2-d1
    assert x*x+y*y == 5*(target(z)+25)
    for sign in (1, -1):
        A, B = 2*x+sign*y, 2*y-sign*x
        if A % 5 == B % 5 == 0:
            A, B = A//5, B//5
            assert A*A+B*B == target(z)+25
            return z, (A, B)
    raise AssertionError("expected a Gaussian divisor of norm 5")

assert all(2039 % j for j in range(2, isqrt(2039)+1))
assert recover(5, 1, 2039) is None
z, xy = recover(271, 92845, 232355)
assert (z, xy) == (60, (-17600, 78555))
assert isqrt(1+250*z*z)**2 != 1+250*z*z
print("gap control", z, xy)

