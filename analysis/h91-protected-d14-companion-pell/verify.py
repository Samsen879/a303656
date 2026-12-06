from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def power(m, q):
    def mul(a, b):
        y, w = a
        x, v = b
        return (y*x+250*w*v) % q, (y*v+w*x) % q
    a, b = (1, 0), (39480499, 2496966)
    while m:
        if m & 1:
            a = mul(a, b)
        b = mul(b, b)
        m //= 2
    return a

def zmod(m, q):
    y, w = power(m, q)
    return 2*y*w % q

for q in (4, 7, 9, 11):
    assert power(R, q) == power(M, q) == (1, 0)
assert power(M, 5) == (1, 0) and zmod(R, 5) == 3
g = (50*3**2+9)*pow(9, -1, 125) % 125
assert g == 51 and (11+14*g*g) % 125 == 50
assert all(h*h % 125 != 50 for h in range(125))

q = 4259**2
assert power(M, q) == (1, 0)
z = zmod(R, q)
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017
print("v=w=1 excluded; e73", 4259*4017)

def norm11(cap):
    seen = set()
    for h, k in ((5, 1), (5, -1)):
        while abs(k) <= cap:
            assert h*h-14*k*k == 11
            if abs(k) not in seen:
                seen.add(abs(k))
                yield h, abs(k)
            h, k = 15*h+56*k, 4*h+15*k

def intersect(Z):
    assert Z >= 0 and Z % 308 == 0
    assert isqrt(1+250*Z*Z)**2 == 1+250*Z*Z
    X = 50*Z*Z+9
    for h, K in norm11(isqrt(X*X//56)):
        d = X*X-56*K*K
        x = isqrt(d)
        if x*x != d:
            continue
        e, o = (X-x)//2, (X+x)//2
        if e % 2:
            e, o = o, e
        g = gcd(X, K)
        assert e*o == 14*K*K and gcd(e, o) == g
        yield h, K, g, e, o, x

assert sorted(norm11(200)) == [(5,1), (19,5), (131,35), (565,151)]
assert list(intersect(0)) == [(5,1,1,2,7,5)]
assert 5**2+10**2 == 5*25
print("control", list(intersect(0)))

