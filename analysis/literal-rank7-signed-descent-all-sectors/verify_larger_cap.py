from math import factorial, gcd, isqrt, prod

C, z = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert z == 0 and C.bit_length() == 832
T = 39929*C
s = isqrt(T)
assert T.bit_length() == 848 and s*s < T
r, z = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
P = 114399845016951322909879911366867541743002035181
prs = (3, 37, 41, 1627, 67362697, P)
roots = (1, 22, 14, 554, 57403127,
         62116241460059386400502626236697586857177715760)
assert z == 0 and r == prod(prs)

for p in (2, 3, 5, 37, 41, 1627, 101, 311, 154081, 20873, 691,
          298777, 897433, 935593, 17029, 21031, 547, 659, 3301, 15643):
    assert all(p % d for d in range(2, isqrt(p)+1))

# For each prime divisor of p, the certified product divides the order
# of 2. A product exceeding sqrt(p) excludes a composite p.
U = 426470542843260637225950707197
for p, ps in (
    (67362697, (935593,)),
    (10027833173, (17029, 21031)),
    (37227880075679, (547, 659, 3301, 15643)),
    (U, (10027833173, 37227880075679)), (P, (U,)),
    (4146253, (101, 311)), (152232029, (154081,)),
    (304464059, (152232029,)), (14694593, (20873,)),
    (104956512561919, (14694593,)), (419826050247677, (104956512561919,)),
    (1792663, (298777,)), (84357522057301, (691, 1792663)),
    (26278457345174065370513, (84357522057301,)),
):
    f = prod(ps)
    assert f*f > p and (p-1) % f == 0 and pow(2, p-1, p) == 1
    assert all(gcd(pow(2, (p-1)//q, p)-1, p) == 1 for q in ps)

states = [(1, 0)]
for p, a in zip(prs, roots):
    assert 0 < a < p and (a*a-T) % p == 0
    more = []
    for D, R in states:
        inv = pow(D, -1, p)
        more.extend((D*p, R+D*((v-R)*inv % p)) for v in (a, -a))
    states += more
assert len(set(states)) == 729

E = 679385171844878128555049190413
H = 1 << 40334
assert E > 2**99 and 2*r*(2**101)**2 < s
count, hits = 0, []
for j, (D, R) in enumerate(states):
    assert 0 <= R < D and (R*R-T) % D == 0
    u, v, b0, b1 = -R, D, 1, 0
    c = r//D
    i = 0
    while True:
        a = (s+u)//v
        b = a*b1+b0
        if b >= H:
            break
        u = a*v-u
        v, z = divmod(T-u*u, v)
        assert v > 0 and z == 0 and v >= D*2**194
        if v < D*2**202:
            hits.append((j, i, D, v, gcd(v, c) == 1 and b*c < H))
        b0, b1, i = b1, b, i+1
    count += i

assert count == 17177783
assert len(hits) == 24 and sum(row[-1] for row in hits) == 21
row, = [h for h in hits if h[-1] and h[3] < h[2]*E**2]
j, i, D, v, _ = row
assert (j, i, D) == (676, 20173, r) and v//(D*2**194) == 2

F = prod((2, 5, 897433, 4146253, 304464059,
          419826050247677, 26278457345174065370513))
A, z = divmod(v, 4*F)
assert z == 0 and gcd(A, F) == 1 and r//F == 456
assert gcd(A, factorial(456)) == 1 and isqrt(A)**2 != A
assert F*457 > r
assert [(j, i) for j, i, D, Q, ok in hits if ok and Q < D*(E+1)**2
        ] == [(676, 20173), (715, 19836)]
print(count, len(hits), E)
print("PASS: literal T=39929*C wider multiplier cap with same q cutoff")
