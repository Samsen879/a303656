from math import gcd, isqrt, prod

Q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
n = Q*Q*49*39929*C
r, rem = divmod(Q*Q*(3**113-7986363) + 8*5**70 + 1, 9)
assert rem == 0 and gcd(n, r) == 1
assert n % 128 == 64 and n % 49 == 0 and (n//49) % 7 == 2
assert r % 8 == 1 and r % 7 == 3

P = 114399845016951322909879911366867541743002035181
bases = (37, 41, 67362697, P)
assert r == 3*1627*prod(bases)

def maximal(period):
    # Cyclotomic blocks are disjoint away from primes dividing period.
    # Restore those primes separately using exact modular powers.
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
assert G == int(
    "693818574063504517850705263724769497962892385995679403135521257"
    "03294590436416047314922958861801626547372426614303838430937012286425600"
)
extra = (257, 769, 23041, 26881, 241921)
assert all(m >= 2 and all(m % d for d in range(2, isqrt(m)+1))
           for m in extra)
assert maximal(2*M) == 2*G*prod(extra)

def ratio(a, m):
    signed = (a[0], -a[1], -a[2], -a[3])
    return prod(pow(p, j, m) for p, j in zip(bases, signed)) % m

def form(d, t, m):
    return (4*n*t-(d*t-r//d)**2) % m

rows = [
    (37, (75240,43587,36504,8064), int(
        "155400773894798283282881615925685364929945666872138308972777"
        "05867982963576172972115113883570806777876941400759602782868043483292987400"
    ), 26881, (13692,26591)),
    (111, (12,76202,62053,83978), int(
        "519299871020184921753345654803713605561222071193161390581177"
        "4664494366504620042748662676548472886755943215646632013031269138476342784"
    ), 257, (126,177)),
]
for d, a, v, m, expected in rows:
    assert r % d == 0 and G % 112 == 0
    t = ratio(a, G)
    assert t % 8 == 1 and t % 7 in (3, 5, 6)
    assert (d*t-r//d) % 112 == 0
    assert form(d, t, G) == 4*v*v % G

    assert all(pow(p, M, m) in (1, m-1) for p in bases)
    t = ratio(a, m)
    values = (form(d, t, m), form(d, -t, m))
    assert values == expected
    assert all(pow(x, (m-1)//2, m) == m-1 for x in values)

assert all(pow(p, M, 1024) in (1, 513) for p in bases)
print("PASS exact persistent classes and doubled-period refinement")
