from fractions import Fraction as Q
from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

def mul(a, b, m):
    x, z = a
    y, w = b
    return (x*y+250*z*w)%m, (x*w+y*z)%m

def pell(n, m):
    a, g = (1, 0), (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, g, m)
        g = mul(g, g, m)
        n //= 2
    return a

def W(z):
    return 100*z**4 + 36*z*z + 5

def read(t, m):
    return W(pell(E+S*t, m)[1]) % m

L, M = 811*1621, 10079*161263
p, q = 66587, 90227
for r in (13, 197, 229, p, q):
    assert all(r % j for j in range(2, isqrt(r)+1))
assert gcd(L*M, 13*197*229*p*q) == 1
for r, d, m, hits in [(p, 2561, 26, [1725]),
                      (q, 45113, 2, [22025, 39496])]:
    assert r%4 == 3 and r-1 == m*d and pow(250, (r-1)//2, r) == 1
    start, step = pell(E,r), pell(S,r)
    point, observed = start, []
    for t in range(d):
        x, z = point
        if W(z)%r == 0:
            observed.append(t)
            assert (400*z**3+72*z)*x % r
        point = mul(point,step,r)
        assert (point == start) == (t == d-1)
    assert observed == hits
    x, z = pell(S*d,r*r)
    assert x == 1 and z%r == 0 and z != 0
assert 1725%197 == 149 and [t%197 for t in (22025,39496)] == [158,96]

controls = [
    (5203562765064879139895361792488, (9,149), (1,0)),
    (4045282332994180648025469263850, (10,149), (0,0)),
    (5662171261011653162057045128700, (9,150), (0,0)),
    (1802216420126305142196210382249, (9,158), (0,1)),
    (325309461459662755562805712087368736, (9,149), (2,0)),
]
for t, phase, valuations in controls:
    assert (t%L,t%M) == (43494,3013)
    assert (t%13,t%197) == phase and t%229 == 41
    assert read(t,1621**2) == 1224*1621
    assert read(t,161263**2) == 99101*161263
    for r, v in zip((p,q),valuations):
        assert read(t,r**(v+1)) % r**v == 0
        assert read(t,r**(v+1)) != 0
assert read(controls[0][0],q*q) == read(controls[-1][0],q*q) == 4735153016
a, b = Q(p,2561*(p+1)), Q(2*q,45113*(q+1))
assert 1-a-b == Q(293502797144933,293630467447668)
print("PASS")
