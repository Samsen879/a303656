from math import isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

def mul(a, b, m):
    x, y = a
    u, v = b
    return (x*u+10*y*v) % m, (x*v+y*u) % m

def eta(e, m):
    a, b = (1, 0), (19, 6)
    while e:
        if e & 1:
            a = mul(a, b, m)
        b = mul(b, b, m)
        e //= 2
    return a

def block(u, r, s, m):
    return (u**8+5*u**6+7*u**4+5*u*u+1
            + s*r*(u**7+2*u**5+2*u**3+u)) % m

assert E % 64 == S % 64 == 0 and E//8 > 82002
assert eta(5, 10**10) == (39480499, 5*2496966)
assert 39480499**2 > 2**50
assert 24641**2 < 24640**2+70400 < 24642**2

a, b, H = 56, 325, 43192
A, B, C = 17600*b*b+2*a*b, a*(2*b-a), 356*a*b
assert H*H == A+B+C

for p, layer, second_sign in ((98561, 2, 1), (4481, 1, -1)):
    assert all(p % d for d in range(2, isqrt(p)+1)) and H % p
    m = p*p
    r = next(i for i in range(1, p) if (i*i-10) % p == 0)
    r = (r-(r*r-10)*pow(2*r, -1, m)) % m
    assert (r*r-10) % m == 0
    x, y = eta(E//8, m)
    x80, y80 = eta(10*E, m)
    x40, y40 = eta(5*E, m)
    locations = []
    for rr, sign in ((r, 1), (-r, second_sign)):
        u = (x+y*rr) % m
        found = [(j, s) for j in (1, 2) for s in (-1, 1)
                 if block(pow(u, j, m), rr, s, m) % p == 0]
        assert len(found) == 1 and found[0][0] == layer
        j, s = found[0]
        assert block(pow(u, j, m), rr, s, m) != 0
        order = 40*j
        assert pow(u, order, p) == 1
        assert all(pow(u, order//q, p) != 1 for q in (2, 5))
        locations.append(s)

        G = (H*H+(A-B)*x40*y40*rr) % m
        w = sign*G % m
        rhs = H*H*((A+B)*x80+C+(A-B)*y80*rr)
        assert (w*w-rhs) % m == 0
        assert ((w+G) % m == 0) == (sign == -1)
    assert locations[0] == -locations[1]
    print(p, r, layer, locations, second_sign)