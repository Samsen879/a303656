from math import gcd, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
B = (39480499, 2496966)
one = (1, 0)

def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p)+1))

def mul(a, b, q):
    x, y = a
    u, v = b
    return (x*u+250*y*v) % q, (x*v+y*u) % q

def power(z, e, q):
    a = one
    while e:
        if e & 1:
            a = mul(a, z, q)
        z = mul(z, z, q)
        e //= 2
    return a

def inv(z, q):
    return z[0] % q, -z[1] % q

def bound(p):
    return p+1 if pow(250, (p-1)//2, p) == p-1 else p-1

def sqroots(a, p, h):
    z = pow(a % p, (p+1)//4, p)
    if z*z % p != a % p:
        return ()
    t = pow(2*z, -1, p)
    m = p
    for _ in range(1, h):
        z += m*((a-z*z)//m*t % p)
        m *= p
    assert (z*z-a) % m == 0
    return z, -z % m

def roots(o, p, h):
    q = p**h
    for z in sqroots(16400 if o == 8 else 14400, p, h):
        y = (z-178)*pow(2, -1, q) % q
        for w in sqroots((y*y-1)*pow(250, -1, q) % q, p, h):
            yield y, w

def address(z, p, h):
    q, N = p**h, bound(p)
    f = pow(1-250*p*p, -1, q)
    gamma = ((1+250*p*p)*f % q, 2*p*f % q)
    a, b = power(z, N, q), power(gamma, N, q)
    out = 0
    for j in range(1, h):
        m = p**j
        assert a[0] % m == 1 and a[1] % m == 0
        digit = a[1]//m*pow(2*N, -1, p) % p
        a = mul(a, inv(power(b, digit, q), q), q)
        b = power(b, p, q)
        out += digit*(m//p)
    assert a == one
    return out

def chart(p, h, fac):
    assert p > 5 and p % 4 == 3 and prime(p) and p not in (7,37,41,911)
    assert all(prime(r) for r in fac)
    q, d = p**h, prod(fac)
    W, G = (power(B, 4*e, q) for e in (R, M))
    assert bound(p) % d == 0 and power(G, d, p) == one
    assert all(power(G, d//r, p) != one for r in fac)
    n = isqrt(d-1)+1
    baby = {power(G, j, p): j for j in range(n)}
    giant = power(G, -n % d, p)
    w0 = address(W, p, h)
    rows = []
    for o in (8, 9):
        for U in roots(o, p, h):
            E = mul(U, inv(W, p), p)
            if power(E, d, p) != one:
                continue
            for j in range(n):
                if E in baby:
                    r = (j*n+baby[E]) % d
                    break
                E = mul(E, giant, p)
            else:
                raise AssertionError("missing phase")
            assert mul(W, power(G, r, p), p) == tuple(x % p for x in U)
            rows.append((o, r, (address(U, p, h)-w0) % (q//p)))
    return address(G, p, h), sorted(rows)

def residual(k, o, q, c=1):
    y, w = power(B, R+M*k, q)
    z = 2*y*w % q
    return (c*(500*z**4+180*z*z)+o) % q

assert B[0]**2-250*B[1]**2 == 1
panel = [
    (79, (), 9, [(0,0)]),
    (83, (41,), 9, [(3,29),(31,49)]),
    (10374487, (76283,), 9, [(47,7575192)]),
    (9887, (103,), 9, [(28,3185),(91,7764)]),
    (352951, (181,), 9, [(84,227254)]),
    (77171, (59,109), 8, [(297,36079),(2558,8378)]),
    (128551, (857,), 8, [(104,5766)]),
]
for p, fac, o, expected in panel:
    d = prod(fac)
    delta, rows = chart(p, 3, fac)
    assert all(b == o for b, _, _ in rows)
    got = [(r, (delta*205-a) % p) for _, r, a in rows]
    assert got == expected
    if p == 79:
        assert delta % p and (delta*205-rows[0][2]) % (p*p) == 16*p
        assert residual(205, 9, p**3) == 40*p*p
    else:
        assert all(v and gcd(r-205, d) == 1 for r, v in got)
    for _, r, a in rows:
        assert residual(r, o, p) == 0
        if delta % p:
            m = p*p
            l = a*pow(delta, -1, m) % m
            k = r+d*((l-r)*pow(d, -1, m) % m)
            assert residual(k, o, p**3) == 0
            assert residual(k+d*p, o, p**3) in range(p*p, p**3, p*p)
        else:
            assert residual(r, o, p*p) in range(p, p*p, p)
    print(p, d, got)

L = 79**2*41*76283*103*181*857
assert (59*L, 109*L) == (18399856533168990907, 33992955290091864557)
assert 3839 == 205+46*79 and residual(3839, 9, 79**4) == 58*79**3
assert chart(79, 5, ()) == (22049408, [(9,0,4470549)])
assert residual(13091216, 9, 79**5) == 0
assert residual(13091216+79**3, 9, 79**5) in range(79**4, 79**5, 79**4)

p = 14699
assert chart(p, 2, (7,))[1] == []
assert [residual(205, o, p*p) for o in (8,9)] == [189586342,189586343]
U = next(z for z in roots(8,p,2) if tuple(a%p for a in z) == (4761,7126))
V = next(z for z in roots(9,p,2) if tuple(a%p for a in z) == (14670,6964))
assert power(U, 525, p) == power(V, 525, p) == one
assert (address(U,p,2), address(V,p,2)) == (620,1406)

p = 4259
assert prime(p) and p % 4 == 3 and power(B, M, p*p) == one
assert residual(0, 73, p*p, 2) == p*4017
print("PASS", 59*L, 109*L, 13091216, (620,1406), "e=73")
