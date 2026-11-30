A = 3**540 - 3**113 + 7986363
T0 = 5**5
D = 441 * 39929

def f(t, modulus):
    return (pow(t,54,modulus) - pow(t,40,modulus) + A) % modulus

def lift(p, r, depth):
    m = p
    assert f(r,m) == 0
    for _ in range(depth-1):
        (r,) = (r+j*m for j in range(p) if f(r+j*m,p*m) == 0)
        m *= p
    return r

def unit(x, p):
    assert x
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v, x % p

C, rem = divmod(T0**54-T0**40+A, D)
assert rem == 0 and C.bit_length() == 832
assert D == 21**2 * (100**2 + 173**2)
assert A % 9 == 6 and (C%3, C%7) == (2,1)

for p, root, depth, expected in [
    (3, 2, 5, [(2,2),(-2,2)]),
    (7, 3, 3, [(0,5),(-2,3)]),
]:
    alpha = lift(p,root,depth)
    b = T0-441*97
    assert unit(441*189,p)[0] >= depth
    v,u = unit(T0-b,p)
    row = []
    for x in (alpha,-alpha):
        w,z = unit(x-b,p)
        assert w < depth
        row.append((w-v,z*pow(u,-1,p) % p))
    assert row == expected
    assert all(v%2 == 0 and pow(z,(p-1)//2,p) == p-1 for v,z in row)
    print(p, alpha, row)
