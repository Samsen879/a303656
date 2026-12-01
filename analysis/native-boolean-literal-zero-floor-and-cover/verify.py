from math import gcd, prod

P = (7, 19, 31, 11, 71)
M = 216 * prod(P)
q, period = 43, 27090
a, n = 644012603, 2540037215411
assert M == 695533608 and n % M == a and a % 216 == 179
assert all(a % p == 3 for p in P)
assert period % 18 == 0 and pow(5, period, 216) == 1
for p in (*P, q*q):
    assert pow(3, period, p) == pow(5, period, p) == 1

shifts = [3**c + 5**8 for c in (10, 12, 16)]
assert all(gcd(a-s, M) == 1 and (a-s) % 4 == 1 for s in shifts)
assert [s % q for s in shifts] == [23, 17, 36]
assert shifts[0] % (q*q) == 367
assert sum((r-shifts[0]) % q == 0 and (r-shifts[0]) % (q*q) != 0
           for r in range(q*q)) == 42
assert (n-shifts[0]) % (q*q) == q
assert n-shifts[1] == 334956**2 + 1558153**2
assert n-shifts[2] == 215551**2 + 1579092**2
per_q_count=[sum((r-s)%q!=0 for s in shifts) for r in range(q*q)]
assert all(k>=2 for k in per_q_count)
print("zero-floor and alternative-class controls verified", per_q_count.count(2))
