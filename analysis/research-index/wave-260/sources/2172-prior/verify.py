from math import gcd, isqrt, prod

Q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
n = Q*Q*49*39929*C
r, rem = divmod(Q*Q*(3**113-7986363) + 8*5**70 + 1, 9)
assert rem == 0 and gcd(n, r) == 1
assert n % 128 == 64 and n//64 % 8 == 1
assert n % 49 == 0 and n//49 % 7 == 2 and r % 7 == 3

P = 114399845016951322909879911366867541743002035181
bases = (37, 41, 67362697, P)
assert r == 3*1627*prod(bases) and r % 8 == 1

def maximal(period):
    # Distinct cyclotomic blocks share no prime outside the period.
    exceptional = (2, 3, 5, 7)
    blocks = {}
    G = 1
    for d in range(1, period+1):
        if period % d:
            continue
        value = bases[0]**d - 1
        for e, block in blocks.items():
            if d % e == 0:
                value, rem = divmod(value, block)
                assert rem == 0
        blocks[d] = value
        for ell in exceptional:
            while value % ell == 0:
                value //= ell
        for p in bases[1:]:
            if value == 1:
                break
            value = gcd(value, pow(p, period, value)-1)
        G *= value
    for ell in exceptional:
        m = ell
        while all(pow(p, period, m) == 1 for p in bases):
            G *= ell
            m *= ell
    return G

M = 120960
G = maximal(M)
G2 = maximal(2*M)
extra = (257, 769, 23041, 26881, 241921)
assert all(all(m % j for j in range(2, isqrt(m)+1)) for m in extra)
assert G2 == 2*G*prod(extra) and G % 1024 == 512
assert all(pow(p, M, 1024) in (1, 513) for p in bases)
assert [tuple(int(pow(p, M, m) == m-1) for p in bases)
        for m in extra] == [
    (1,1,1,1), (1,0,1,1), (0,1,1,0), (1,1,0,0), (1,0,1,1)
]
assert all(pow(p, M, m) in (1, m-1) for m in extra for p in bases)

def ratio(a, m):
    return prod(pow(p, j if i == 0 else -j, m)
                for i, (p, j) in enumerate(zip(bases, a))) % m

def form(d, t, m):
    return (4*n*t-(d*t-r//d)**2) % m

rows = [
    (37, (6960,40755,103752,2616), (127920,40755,103752,123576), int(
        "3695897220800957622686104645154759155634187307188685779898430435064619049"
        "001279383435256108109307944470279596571420634669310196578305800"
    )),
    (111, (2880,77643,65088,120658), (2880,77643,186048,120658), int(
        "1309498239412282764289717055188235340575167351842336419071871309738942311"
        "13716327815212885356259781549478370370495470628273405553622017568"
    )),
]
# Check the displayed children and count the valid sign assignments.
for d, parent, child, v in rows:
    assert tuple(a % M for a in child) == parent
    t = ratio(child, G2)
    assert t % 8 == 1 and t % 7 in (3, 5, 6)
    assert (d*t-r//d) % 112 == 0

    # Reconstruct the root independently if the decimal witness differs.
    if form(d, t, G2) != 4*v*v % G2:
        v, modulus, remaining = 0, 1, G2
        for p in range(2, 241922):
            m = 1
            while remaining % p == 0:
                remaining //= p
                m *= p
            if m == 1:
                continue
            w = next(x for x in range(m) if 4*x*x % m == form(d, t, m))
            v += modulus*((w-v)*pow(modulus, -1, m) % m)
            modulus *= m
        assert remaining == 1 and modulus == G2
    assert form(d, t, G2) == 4*v*v % G2

    allowed = []
    for m in extra:
        z = ratio(parent, m)
        allowed.append({
            sign for sign in (0, 1)
            if (v0 := form(d, (-1)**sign*z, m)) == 0
            or pow(v0, (m-1)//2, m) == 1
        })
    A, B1, C0, D, B2 = allowed
    assert len(A)*len(B1 & B2)*len(C0)*len(D) == 2
    print(d, child, "persistent modulo G_(2M)")

assert len({sum(((row&b).bit_count()%2)<<j for j,row in enumerate((15,13,6,3))) for b in range(16)})==16
