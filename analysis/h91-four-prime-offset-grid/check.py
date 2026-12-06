from hashlib import sha256
from pathlib import Path
prior = Path(__file__).resolve().with_name("prior_check.py").read_bytes()
assert sha256(prior).hexdigest()=="c177e3052f5705832be321a21ffa4190fe625f0b55e5add94fe7e2297f3858d3"
exec(compile(prior,"<pinned #2593 checker>","exec"))
lm, lp = 2593, 78434794601
om, op = 1297, 392173973
mm = 32184426972670035760641486354153214930790315295824673865890991727276369901
mp = 1090255856615864296297334841219514554776735953963681104360344213967343
assert op == 7013*55921 and lp-1 == 200*op and lm+1 == 2*om
for p in (lm, lp, om, 7013, 55921):
    assert all(p % d for d in range(2, isqrt(p)+1))
assert gcd(om, op) == gcd(E*M*nq*mm*mp, om*op) == 1

def original(k, m):
    v = mul(half(5*m), power(eps, L*D*k, 5*m), 5*m)
    a, b5 = power(v, 10, 5*m)
    assert b5 % 5 == 0
    return a % m, b5//5

assert original(0, 4) == (3, 2)
assert power(eps, L*D, 20) == (1, 0)
for s, ell, order, factors, clock in (
    (-1, lm, om, (om,), mm),
    (1, lp, op, (7013, 55921), mp),
):
    c = F(s, 1)
    h, rem = divmod(c, ell)
    assert rem == 0 and c % 4 == 3 and c > 0
    assert gcd(h, 2*5*31*ell*om*op) == 1
    assert power(eps, L*D*clock, h) == (1, 0)
    assert jac(-249, ell) == -1 and jac(-1, ell) == 1
    assert jac(10, ell) == s
    assert power(eps, 2*L*D*order, ell) == (1, 0)
    assert all(power(eps, 2*L*D*(order//p), ell) != (1, 0)
               for p in factors)

W, step = torus(lm), power(eps, 2*L*D, lm)
count = {1: 0, -1: 0}
for _ in range(om):
    a, b5 = power(W, 5, lm)
    count[jac(a+b5*pow(5, -1, lm), lm)] += 1
    W = mul(W, step, lm)
assert W == torus(lm) and count == {1: 640, -1: 657}

T = lcm(E, M, nq, mm, mp)
for k, expected in ((0, (-1, -1)), (T, (1, 1)), (3*T, (-1, 1))):
    signs = []
    for s in (1, -1):
        c = F(s, 1)
        a, b = original(k, 4*c)
        line = (a-s*b) % (4*c)
        assert gcd(line, c) == 1 and line % 4 == 1
        signs.append(jac(line, c))
    assert tuple(signs) == expected
    assert F(*original(k, q)) % q == 1188898098
    assert F(*original(k, 41**3)) % 41**3 == 31*41**2
    assert F(*original(k, 3803)) % 3803 == 898

a, b = original(0, q)
assert [jac(a-v*b, q) for v in roots] == [-1, -1, -1]
assert jac(895811639, q) == -1 and jac(a, q) == 1
assert 280062**2 < lp < 280063**2
delta = Fraction(999*280063, lp-1)
line_lo = Fraction(640, om)*(Fraction(1, 2)-delta)
line_hi = Fraction(657, om)*(Fraction(1, 2)+delta)
assert line_lo == Fraction(623001829808, 2543248214905)
assert line_hi == Fraction(25949647415709, 101729928596200)
assert err == Fraction(37529953, 6953101856)
assert 100*(Fraction(1, 8)+err)*line_hi < Fraction(332623, 100000)
print("PASS two independent line clocks and <3.32623% bound")
