from math import lcm

def v(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def progression(odd, s2):
    orders = {p: next(o for o in range(1, p) if pow(5, o, p) == 1)
              for p in odd}
    P = lcm(*orders.values())
    w = 2 + v(P, 2)
    B = P * 2**next(a for a in (0, 3) if s2 is None or abs(w+a-s2) >= 2)
    for p, o in orders.items():
        w = v(5**o-1, p) + v(P, p)
        B *= p**next(a for a in range(4) if (w+a) % 2 == 0 and w+a != odd[p])
    k = v(B, 2)
    unit = (pow(5, 2**k, 2**(k+4))-1) // 2**(k+2)
    u, U = pow(unit * (B >> k), -1, 4), 4
    for p in odd:
        u += U * ((1-u) * pow(U, -1, p) % p)
        U *= p
    return B*u, B*U

def norms(m):
    squares = {x*x % m for x in range(m)}
    return {(x+y) % m for x in squares for y in squares}

j0, Q = progression({3: 2, 7: 2}, 2)
js = [j0+i*Q for i in range(4)]
d = js[-1]+1
assert (j0, Q, d) == (6371568, 12446784, 43711921)

def h(j, m):
    return (3 + pow(5, d-j, m)) % m

rows = [(2, 7, 76), (3, 4, 17), (7, 4, 57), (11, 2, 62), (23, 2, 102)]
for p, e, a, offset in [(2, 7, 76, 4), (3, 4, 17, 9), (7, 4, 57, 49)]:
    assert (a-h(0, p**e)) % p**e == offset

hits = {}
for p, e, a in rows + [(19, 2, 331)]:
    m = p**e
    allowed = norms(m)
    assert (a-h(0, m)) % m in allowed
    hits[p] = [i for i, j in enumerate(js) if (a-h(j, m)) % m not in allowed]
assert hits == {2: [], 3: [], 7: [], 11: [0], 23: [1], 19: [0, 1, 2, 3]}
assert [v((331-h(j, 361)) % 361, 19) for j in js] == [1]*4
print(hits)
print("surviving exponents with rows 2,3,7,11,23:", d-js[2], d-js[3])

