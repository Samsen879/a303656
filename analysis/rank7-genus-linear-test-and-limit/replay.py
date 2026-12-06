from math import gcd, isqrt, lcm

def leg(a, p):
    r = pow(a % p, (p-1)//2, p)
    assert r in (1, p-1)
    return 1 if r == 1 else -1

def genus(factors):
    primes = [p for p, _ in factors]
    target = (-1, *(leg(3, p) for p in primes))
    rows = []
    for mask in range(1 << len(factors)):
        U = V = 1
        for i, (p, e) in enumerate(factors):
            if mask >> i & 1:
                U *= p**e
            else:
                V *= p**e
        rows.append((1 if U % 4 == 1 else -1,
                     *(leg(V if U % p == 0 else U, p) for p in primes)))
    return target, rows

def scalar_order(p):
    x, y = 1, 0
    for j in range(1, p*p+1):
        x, y = (109*x-737*8*y) % p, (8*x+109*y) % p
        if y == 0:
            assert x != 0
            return j
    raise AssertionError

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and C % 120 == 89
assert gcd(C, 441*39929*2370) == 1 and C % 39929 == 16409
print("literal", C.bit_length(), C % 24, C % 120, C % 39929)

for p in (11, 37, 41, 67, 101):
    assert all(p % q for q in range(2, isqrt(p)+1))
assert 109**2 + 737*8**2 == 3**10 and 109 % 3
assert 3**8 < 1+16*737

panels = []
for p, a, b, u, v in ((101, 14, 61, 10, 1), (41, 30, 48, 5, 4)):
    f = p**a * 37**b
    D = 737*f*f
    assert D.bit_length() == 832 and D % 24 == 17
    assert D % 11 == 0 and D % 121 != 0

    # Restore a primitive ternary witness from (2,2,27).
    assert u*u+v*v == p and 6*6+1 == 37
    x, y = 2, 2
    for r, s, count in ((u, v, 2*a), (6, 1, 2*b)):
        for _ in range(count):
            x, y = r*x-s*y, s*x+r*y
    assert gcd(x, y, 27*f) == 1 and x*x+y*y+(27*f)**2 == D

    target, rows = genus([(11, 1), (67, 1), (p, 2*a), (37, 2*b)])
    panels.append((target, rows))
    masks = [i for i, row in enumerate(rows) if row == target]
    assert masks == [1, 2, 5, 6, 9, 10, 13, 14]
    k, j = scalar_order(p), scalar_order(37)
    m = 10*lcm(k, j)
    v2 = (m & -m).bit_length()-1
    assert (k, j, v2) == ((25, 9, 1) if p == 101 else (10, 9, 2))
    print(p, D.bit_length(), target, masks, k, j, v2)
assert panels[0] == panels[1]

f = isqrt((1 << 831)//593)+1
while gcd(f, 6) > 1:
    f += 1
D = 593*f*f
assert D.bit_length() == 832 and D % 24 == 17
assert D == (8*f)**2+(23*f)**2
print("norm control", D.bit_length(), D % 24)
