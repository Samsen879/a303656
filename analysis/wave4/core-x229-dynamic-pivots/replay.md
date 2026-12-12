# X229 exact controls

Run from this directory with Python 3.9+ and assertions enabled.

```sh
sed -n '/^```python$/,/^```$/p' replay.md | sed '1d;$d' | python3 -
```

The large n comes from the second control of
[X124](../core-x124-shared-parity-contraction/README.md).
All coordinates below are checked directly. The test does not require
factoring those cofactors. Primitivity gives absence of inert divisors
by the nonsquareness of minus one. Direct gcd, Gaussian Euclidean
division and coordinate identities independently constrain the output.
The checks use two prescribed targets, not a target interval.

```python
from itertools import combinations
from math import gcd

def N(z):
    return z[0]**2 + z[1]**2

def conj(z):
    return z[0], -z[1]

def mul(z, t):
    a, b = z
    u, v = t
    return a*u-b*v, a*v+b*u

def sub(z, t):
    return z[0]-t[0], z[1]-t[1]

def add(z, t):
    return z[0]+t[0], z[1]+t[1]

def scale(k, z):
    return k*z[0], k*z[1]

def quo(z, t):
    m = N(t)
    a, b = mul(z, conj(t))
    return (2*a+m)//(2*m), (2*b+m)//(2*m)

def exact(z, t):
    q = quo(z, t)
    assert mul(q, t) == z
    return q

def val(r, p):
    assert r > 0
    e = 0
    while r % p == 0:
        e += 1
        r //= p
    return e

def check(n, s, t, P, expected):
    R, S = n-s, n-t
    T, d = (R+S)//2, (R-S)//2
    U, V = P
    assert R > S > 0 and R == T+d and S == T-d
    assert N(P) == R*S and gcd(R, S, U, V) == expected
    one, zero = (1, 0), (0, 0)
    A = (scale(R, one), one, zero)
    B = (P, zero, one)
    path = [R, S]
    while N(B[0]):
        q = quo(A[0], B[0])
        C = tuple(sub(z, mul(q, w)) for z, w in zip(A, B))
        r, x, y = C
        assert r == add(scale(R, x), mul(P, y))
        assert 2*N(r) <= N(B[0]) and N(r) % R == 0
        if N(r):
            path.append(N(r)//R)
        A, B = B, C
    G, x, y = A
    assert path[-1] == N(G)//R == expected
    assert all(u > v > 0 for u, v in zip(path, path[1:]))
    alpha, beta = exact((R, 0), G), exact(P, G)
    assert (R, S, P) == (expected*N(alpha), expected*N(beta),
                          scale(expected, mul(conj(alpha), beta)))
    q = quo(y, alpha)
    x, y = add(x, mul(beta, q)), sub(y, mul(alpha, q))
    if not N(x):
        x, y = beta, sub(y, alpha)
    assert N(x)*N(y) and add(mul(alpha, x), mul(beta, y)) == one
    c, e = N(x)+N(y), N(x)-N(y)
    a, neg_b = scale(2, mul(conj(x), y))
    b = -neg_b
    D, Z = a*a+b*b, a*V-b*U
    w = c*T+e*d+a*U+b*V
    assert D == c*c-e*e and w == expected and c*w <= 6*T
    assert 2*(c+e)*R*w == ((c+e)*R+a*U+b*V)**2 + Z*Z
    assert (e*e*T+c*e*d-c*w)**2 + (e*Z)**2 == D*w*(w-2*e*d)
    assert (e*T+c*d)**2 + Z*Z == w*(2*c*T+2*e*d-w)

    # Independently reduce the integral binary form by shears.
    def H(z):
        u, v = z
        return T*N(z)+U*(u*u-v*v)+2*V*u*v
    l, r = (1, 0), (0, 1)
    while True:
        A = H(l)
        B2 = H(add(l, r))-H(l)-H(r)
        r = sub(r, scale((B2+A)//(2*A), l))
        if H(r) >= A:
            break
        l, r = r, l
        assert H(l) < A
    assert abs(l[0]*r[1]-l[1]*r[0]) == 1
    assert abs(H(add(l, r))-A-H(r)) <= A
    assert 0 < 3*A*A <= 4*d*d
    u, v = l
    c, a, b = N(l), u*u-v*v, 2*u*v
    Z, m = a*V-b*U, T-A
    assert c*c == a*a+b*b and Z*Z == 2*c*A*T-A*A-c*c*d*d
    assert ((2*c-1)*T-(c-1)*m)**2-(2*c-1)*Z*Z == c*c*(m*m+(2*c-1)*d*d)
    return len(path), path[-1], A

assert 31-3**1-5**0 == 27 and 31-3**3-5**0 == 3
assert (val(27, 3), val(3, 3)) == (3, 1)
print(31, check(31, 4, 28, (9, 0), 3))

n = 372529029846191409
assert n % 12 == 9
groups = {
    1: [(1, 6, 462662209, 398086310),
        (1, 8, 561063034, 240285875),
        (1, 11, 95146416, 602889865),
        (1, 13, 369645360, 485686459)],
    77: [(5, 2, 34651443, 60310172),
         (11, 20, 22992165, 65636584),
         (31, 15, 67935659, 14654810),
         (35, 2, 63164520, 14089799)]
}
for K, records in groups.items():
    cells = []
    for i, j, x, y in records:
        s = 3**i + 5**j
        assert n > s and n-s == K*N((x, y)) and gcd(x, y) == 1
        assert all(val(n-s, p) == int(K == 77) for p in (7, 11))
        cells.append((s, (x, y)))
    outputs = []
    for (s, z), (t, u) in combinations(sorted(cells), 2):
        P = scale(K, conj(mul(z, u)))
        outputs.append(check(n, s, t, P, K))
    assert len(outputs) == 6
    print(K, outputs)
```

The first integer on each line labels the target 31 or the group
multiplier at the larger target. Each triple reports the number of
positive values including the initial pair, the exact Gaussian terminal
value, and the reduced binary minimum.

```text
31 (2, 3, 6)
1 [(23, 1, 109097), (21, 1, 13592825), (20, 1, 400822724), (19, 1, 11827988), (17, 1, 16317844), (19, 1, 472000464)]
77 [(19, 77, 17804559187954), (18, 77, 163902296306980), (19, 77, 23979056690579221), (16, 77, 59530886152738), (19, 77, 6572968002990004), (21, 77, 24871619104853213)]
```

The two groups coexist at one target congruent to 9 modulo 12. They
illustrate the termination test. The asymptotic result has its own
proof and does not depend on the finite controls.
