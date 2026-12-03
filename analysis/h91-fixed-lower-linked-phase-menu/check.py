from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
t0 = 64631324164245514393583497656027420890866667
T0 = 280022543739129545452861894442299335787885807
p, q, C = 20278919, 2017, 10079*1439*90227
d, L = 457*q, 1009*q*q
u1 = 307420308145306299905604
u2 = 192478129868005032021956294874649296780465

def pell(n, m):
    def mul(a, b):
        x, z = a
        y, w = b
        return (x*y+250*z*w) % m, (x*w+z*y) % m
    a, b = (1, 0), (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, b)
        b = mul(b, b)
        n //= 2
    return a

def at(u, m):
    return pell(E+S*(t0+T0*u), m)

def w(u, m):
    z = at(u, m)[1]
    return (100*z**4+36*z*z+5) % m

assert all(all(r % i for i in range(2, isqrt(r)+1))
           for r in (p, q, 457, 1009))
assert pell(S*T0*d, p) == (1, 0)
a, b = pell(S*T0*d, p*p)
assert a == 1 and b % p == 0 and b//p
assert w(28441, p) == 0
assert ((w(28441+d, p*p)-w(28441, p*p))//p) % p == 8015758
assert pell(S*T0*1009, q*q) == (1, 1209*q)
assert [w(u, q*q) for u in (301399, 1535660)] == [0, 0]
assert [u % q for u in (301399, 1535660)] == [866, 723]
assert pow(11, (p-1)//2, p) == p-1
assert (46**2-11*3**2, 657**2 % q, 1360**2 % q) == (q, 11, 11)
assert p-1 == q*10054 and gcd(10054, q) == 1
assert u1 % L == u2 % L == 3283700407
assert pell(S*T0*L, q**3) == (1, 0)

for h, u, unit, N, pair in (
    (1, u1, 8921987, 2572761, (212837409, 310829640)),
    (2, u2, 8049453,   59579, (244786689, 297694936)),
):
    assert u % d == 28441 and u % 1009 == 717 and u % q == 203
    assert at(u, q**3) == (2163103881, 5643542756)
    assert w(u, p**(2*h+1)) == unit*p**(2*h)
    raw = w(u, q**3)
    assert raw == 5330531634 and raw % q == 0 and raw//q % q == 532
    assert N == raw//q*pow(1621*C*C*pow(p, 2*h, q*q), -1, q*q) % (q*q)
    x, y = pair
    assert (x % 88, y % 88) == (81, 0)
    assert (x*x-11*y*y) % (q*q) == N

assert 2572761*pow(p, -2, q*q) % (q*q) == 59579 != 2572761
print("PASS: identical native Pell read, different exact normalized norm phases and matched oriented controls")
