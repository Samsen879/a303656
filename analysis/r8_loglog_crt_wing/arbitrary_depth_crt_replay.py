"""Native positive/negative CRT controls; standard-library exact arithmetic."""
from math import gcd, lcm


def order(a, m):
    z, n = a % m, 1
    while z != 1:
        z, n = z*a % m, n+1
    return n


rows = {}
for p in (19, 5, 11, 31, 151, 251):
    m = p if p % 4 == 3 else p*p
    a = order(9, m)
    b = 1 if p == 5 else order(pow(5, 18, m), m)
    rows[p] = (m, a, b)
assert rows == {
    19: (19, 9, 1), 5: (25, 10, 1), 11: (11, 5, 5),
    31: (31, 15, 1), 151: (151, 25, 25), 251: (251, 125, 25)}
global_x = lcm(*(a for m, a, b in rows.values()))
assert global_x == 2250
old = [19, 5, 11, 31]
old_x = lcm(*(rows[p][1] for p in old))
assert old_x == 90
for p in (151, 251):
    m, a, b = rows[p]
    step = old_x
    assert all(step % rows[t][1] == 0 for t in old)
    assert a // gcd(a, step) == 5
    assert len({pow(9, step*k, m) for k in range(5)}) == 5
    print("row", p, "depth step", step, "preserves", old, "and has order 5")
    old.append(p)
    old_x = lcm(old_x, a)
# A new-row-only step changes old phases.
bad_local = rows[151][1] // 5
assert bad_local == 5 and bad_local % rows[19][1] != 0
assert pow(9, bad_local, 19) != 1
# A full-global-period/ell step changes only the top ell-adic digit.
bad_global = global_x // 5
assert bad_global == 450 and pow(9, bad_global, 151) == 1
print("new-only step fails old phase; global-top step fails lower-depth injectivity: PASS")
