from math import gcd

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
M, D, f, w, vstar = 65016, 17*37, 11, 191, 48762
assert (w*w+1) % D == 0 and J % 13 == 0

for a, b, v, rem, d, e in (
    (1200991, 65016,   46761957961866,        0,  1,  1),
    (2631343, 130032,       196397082,  1247752, 13,  1),
    (309441847, 1235304,    329224770,120570131, 13, 19),
):
    g = a//f
    assert a % f == 0 and a % M == 30703 and b % M == 0
    assert gcd(b,f) == gcd(a,D) == 1
    assert gcd(g,J) % d == 0 and gcd(g,b) % e == 0
    assert v % M == vstar and (J-b*v) % f == 0
    assert (J-b*v) % a == rem

    x, y = J-b*v+a*a, a*(v+b)
    assert (x-w*y) % D == 0
    assert x*x+y*y > 0 and (x*x+y*y) % D == 0
    if rem == 0:
        u = (J-b*v)//a
        n = s+49*((u+a)**2+(v+b)**2)
        assert n-t == 49*((u-a)**2+(v-b)**2) > 0
        assert (n%216,n%343,n%43) == (71,341,20)
