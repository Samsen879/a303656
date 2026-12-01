from fractions import Fraction as F

def phase(p, d):
    a = pow(3, 1176, p)
    assert pow(5, 10584, p) == 1
    values = [1]
    while values[-1]*a % p != 1:
        values.append(values[-1]*a % p)
    return sorted((v + pow(5, d, p)) % p for v in values)

assert phase(19, 8) == phase(19, 3536) == [5, 11, 15]
assert phase(271, 8) == [30, 87, 115, 124, 214]
assert phase(271, 3536) == [46, 133, 190, 218, 227]
assert pow(3, 1176*3, 19**2) == 248
assert pow(3, 1176*5, 271**2) == 814
assert F(1, 19*3)-F(1, 19**2) == F(16, 1083)
p = 271
assert F(1, 10*p)-F(1, p*p) == F(261, 734410)

def crt(x, m, y, q):
    return x + m*((y-x)*pow(m, -1, q) % q)

s = 3**1176 + 5**8
t = 3**2352 + 5**3536
q, M = p*p, 1512
assert s % 343 == t % 343 == 292
assert s % p != t % p

for r in (71, 179):
    for dead, live in ((s, t), (t, s)):
        want = (dead+p-live)*pow(49, -1, q) % q
        a, b = next((a, b) for a in range(1, p) for b in range(p)
                    if (a*a+b*b-want) % p == 0)
        a += p*((want-a*a-b*b)//p*pow(2*a, -1, p) % p)
        u0 = crt(31, 216, 1, 7)
        v0 = crt(162 if r == 71 else 0, 216, 0, 7)
        u = crt(u0, M, a, q) + q*M*(s+t)
        v = crt(v0, M, b, q)
        n = live + 49*(u*u+v*v)
        assert n > max(s, t)
        assert n % 216 == r and n % 343 == 341
        assert (n-dead) % q == p
        assert (n-live) % p != 0
        assert (n-live)//49 == u*u+v*v
print("exact phases, coefficient floor, and four native norm/veto witnesses passed")