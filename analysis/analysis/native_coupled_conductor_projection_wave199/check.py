from fractions import Fraction as F

def phase(i, d, p):
    return (pow(3, 1176*i, p) + pow(5, d, p)) % p

for p, o, lift in ((19, 3, 248), (163, 27, 4239), (271, 5, 814)):
    assert next(i for i in range(1, p) if pow(3, 1176*i, p) == 1) == o
    assert pow(3, 1176*o, p*p) == lift and (lift-1) % p == 0
    assert lift != 1 and pow(5, 10584, p) == 1

assert all(phase(i, 8, 19) == phase(i, 3536, 19) for i in range(3))
assert {phase(i, 8, 19) for i in range(3)} == {5, 11, 15}
assert {phase(i, 8, 271) for i in range(5)}.isdisjoint(
    {phase(i, 3536, 271) for i in range(5)})
edges = [(i, j) for i in range(27) for j in range(27)
         if phase(i, 8, 163) == phase(j, 3536, 163)]
assert edges == [(10, 14), (13, 4), (21, 13)]

change = F(0)
for h in range(19):
    w = [1 if phase(i, 8, 19) == h else 20 for i in range(27)]
    T = sum(w)
    D = sum(w[i]*w[j] for i, j in edges)
    g = F(D, 163*T*T) - F(1, 163**2)
    joint = (1+g)*(1-F(1, 271**2))-1
    want = {5: F(-3433907, 240004233267),
            11: F(-11857747, 240004233267),
            15: F(-3433907, 240004233267)}
    assert joint == want.get(h, F(-456721, 17561285361))
    change += F(T*T, 19*(27*19)**2)*g*(1-F(1, 271**2))
assert change == F(-239142400, 19018872045963)

def crt(x, m, y, q):
    return x + m*((y-x)*pow(m, -1, q) % q)

def norm_unit(a, p, k):
    x, y = next((x, y) for x in range(1, p) for y in range(p)
                if (x*x+y*y-a) % p == 0)
    q = p
    for _ in range(1, k):
        x += q*((a-x*x-y*y)//q*pow(2*x, -1, p) % p)
        q *= p
    return x, y

s, t = 3**2352+5**8, 3**3528+5**3536
for r in (71, 179):
    for dead, live in ((s, t), (t, s)):
        u = crt(31, 216, 1, 7)
        v = crt(162 if r == 71 else 0, 216, 0, 7)
        M = 1512
        for p, k, residue in ((19, 1, 11), (163, 2, dead+163), (271, 1, 0)):
            q = p**k
            a = (residue-live)*pow(49, -1, q) % q
            assert a % p
            x, y = norm_unit(a, p, k)
            u, v, M = crt(u, M, x, q), crt(v, M, y, q), M*q
        u += M*(s+t)
        n = live + 49*(u*u+v*v)
        assert n > max(s, t)
        assert (n%216, n%343, n%19, n%271) == (r, 341, 11, 0)
        assert (n-dead) % 163**2 == 163
        assert (n-live)//49 == u*u+v*v
print("shared periods, exact coefficients, and four norm/veto controls passed")