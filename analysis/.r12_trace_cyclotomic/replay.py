from math import gcd, isqrt

p = 14699
q = p*p
N = p+1
one = (1, 0)
beta = (39480499, 2496966)
R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n)+1))

def mul(a, b, m):
    x, y = a
    u, v = b
    return (x*u+250*y*v) % m, (x*v+y*u) % m

def power(a, e, m):
    b = one
    while e:
        if e & 1:
            b = mul(b, a, m)
        a = mul(a, a, m)
        e //= 2
    return b

def norm(w):
    x, y = w
    return x*x-250*y*y

def lift(w, D):
    def f(z):
        return ((2*z[0]+178)**2-D) % q
    assert norm(w) % p == 1 and f(w) % p == 0
    z = mul(w, (1-(norm(w)-1)*pow(2, -1, q), 0), q)
    r = f(z)
    s = (f(mul(z, (1, p), q))-r)//p % p
    z = mul(z, (1, -p*(r//p)*pow(s, -1, p)), q)
    assert norm(z) % q == 1 and f(z) == 0
    return z

def resultant(d, c):
    a, b = (2, 0), (-178, 20)
    u, v = 2, c
    for _ in range(1, d):
        x, y = b
        a, b = b, (-178*x+820*y-a[0], 20*x-178*y-a[1])
        u, v = v, c*v-u
    x, y = b
    return abs((x-v)**2-41*y*y)

def vp(n):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

assert prime(p) and p % 4 == 3 and pow(250, (p-1)//2, p) == p-1
assert N == 2**2*3*5**2*7**2
U = [lift(w, 16400) for w in [(9760, 6961), (4761, 7126)]]
V = [lift(w, 14400) for w in [(14670, 6964), (14550, 4451)]]
assert [2*u[0] % p for u in U] == [4821, 9522]
assert [2*v[0] % p for v in V] == [-58 % p, -298 % p]
assert all(power(w, N//gcd(N, 128), p) == one for w in (U[1], V[0]))
assert power(U[1], 525, p) == power(V[0], 525, p) == one
assert power(U[1], 525, q) == (1, 62382556)
assert power(V[0], 525, q) == (1, 94073600)

orders = [[(4900, 2940), (100, 2940)], [(525, 3), (7350, 1470)]]
for i, u in enumerate(U):
    for j, v in enumerate(V):
        relative = (mul(u, (v[0], -v[1]), q), mul(u, v, q))
        for z, h in zip(relative, orders[i][j]):
            assert N % h == 0 and power(z, h, p) == one
            assert all(power(z, h//r, p) != one
                       for r in (2, 3, 5, 7) if h % r == 0)
            x, y = power(z, h, q)
            assert x == 1 and y != 0 and y % p == 0
            assert power(z, 525, q) != one
            assert power((x, y), p, p**3) == (1, p*y)

for c, expected in [(-58, [(3, 1), (525, 1)]), (-298, [])]:
    C = {}
    for d in range(1, 526):
        if 525 % d:
            continue
        value = resultant(d, c)
        for h, b in C.items():
            if d % h == 0:
                value, remainder = divmod(value, b)
                assert remainder == 0
        C[d] = value
    support = [(h, vp(b)) for h, b in C.items() if vp(b)]
    assert support == expected
    assert vp(resultant(525, c)) == sum(e for _, e in expected)
    print(c, support)

def t(k, m):
    y, w = power(beta, R+M*k, m)
    z = 2*y*w % m
    return (500*z**4+180*z*z) % m

G = power(beta, 4*M, p)
assert G != one and power(G, 7, p) == one
residues = tuple((t(205, q)+o) % q for o in (8, 9))
assert residues == (189586342, 189586343) and all(r % p for r in residues)
m = 4259**2
assert prime(4259) and 4259 % 4 == 3 and power(beta, M, m) == one
assert (2*t(0, m)+73) % m == 4259*4017
print("PASS: order 525 square false positive, frozen order 7, e=73")
