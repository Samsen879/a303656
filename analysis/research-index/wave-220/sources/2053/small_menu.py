from math import isqrt

S = {3**c + 5**d for c in range(4) for d in range(3)}
assert len(S) == 11
assert 3 + 25 == 27 + 1 == 28

X = 921527246248463591139402348118153923502656
n0 = 921527246248463591697707696471054121205225
n1 = 1452041756376675750632060632491213487405705
x = 1199033609519271108889
y = -119833883438132162876

common = {
    2: 43, 4: 11, 6: 23, 14: 7, 26: 11,
    28: 7, 32: 19, 34: 31, 52: 23,
}
for n, dead, live in (
    (n0, common | {8: 47, 10: 59}, set()),
    (n1, common | {10: 47}, {8}),
):
    assert X <= n <= 2*X and n % 72 == 25 and max(S) < X
    assert set(dead) == S - live
    for s, p in dead.items():
        assert p % 4 == 3
        assert all(p % d for d in range(2, isqrt(p)+1))
        assert (n-s) % (p*p) in range(p, p*p, p)

assert n1 == 8 + x*x + y*y
print("Verified zero and singleton on the same active dyadic menu.")
