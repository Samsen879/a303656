from fractions import Fraction as Q
from math import isqrt, lcm

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
b, B = 399680053537090, 2136761495307287
p, q = 66587, 90227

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
    return 100*z**4+36*z*z+5

def read(j, m):
    return W(pell(E+S*(b+B*j), m)[1])%m

for r, d, m, wanted in [(p, 13*197, 26, [1900]),
                         (q, 197*229, 2, [11745,44661])]:
    assert r%4 == 3 and all(r%i for i in range(2,isqrt(r)+1))
    assert r-1 == m*d and pow(250,(r-1)//2,r) == 1
    x,z = pell(S*d,r*r)
    assert x == 1 and z%r == 0 and z != 0
    start = state = pell(E+S*b,r)
    step = pell(S*B,r)
    hits = []
    for j in range(d):
        x,z = state
        if W(z)%r == 0:
            hits.append(j)
            assert (400*z**3+72*z)*x % r
        state = mul(state,step,r)
        assert (state == start) == (j == d-1)
    assert hits == wanted

for r, value in [(1621,1224),(161263,99101)]:
    assert pell(S*B,r*r) == (1,0) and read(0,r*r) == value*r
period = lcm(2561,45113)*p*q
assert period == 3523473642235781
for r in (p,q):
    assert pell(S*B*period,r*r) == (1,0)

def odd_hits(start, length):
    hits = {}
    for i in range(length):
        for r in (p,q):
            value = read(start+i,r*r)
            assert value != 0
            if value%r == 0:
                hits[i,r] = value
    return hits

assert odd_hits(462875,6) == {(0,q):7757446779, (5,p):2066927067}
assert odd_hits(462881,6) == {}
assert 6*(Q(1,2561)+Q(2,45113)) < 1
print("PASS")
