from math import gcd, isqrt, prod

def prime_small(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

W, a = 695533608, 644012603
s, t = 3**10 + 5**8, 3**12 + 5**8
X, u, r = 10**21, 13805303, 67
p = 19612530529577539
factors = (2, 3, 7, 43, 43, 2423, 104230307)
assert prod(factors) == p - 1 and all(map(prime_small, factors))
assert pow(3, p - 1, p) == 1
assert all(gcd(pow(3, (p-1)//q, p) - 1, p) == 1 for q in set(factors))

assert W == 216*7*19*31*11*71
assert t-s == 8*3**10 and gcd((a-s)*(a-t), W) == 1
assert all(map(prime_small, (u, 23, 47)))
assert len({u, 23, 47, p}) == 4
assert all(k % 4 == 3 for k in (u, 23, 47, p))

v, Q = 23*47*p, W*u
N = t + r*v
assert X < N <= 2*X and N % W == a and (N-s) % u == 0
assert X**340 < u**1000 <= X**341
assert X**920 < v**1000 <= X**921
c = a + W*(((s-a)*pow(W, -1, u)) % u)
assert gcd(c-t, Q) == gcd(r, Q) == 1
assert ((c-t)*pow(r, -1, Q)) % Q == v % Q
assert r % 4 == v % 4 == 3 and (N-t) % 8 == 1

p_bad = 66770641391
assert prime_small(p_bad) and p_bad % 4 == 3
assert len({23, u, p_bad}) == 3
v_bad = 23*u*p_bad
assert X**920 < v_bad**1000 <= X**921
assert (t-s) % gcd(u, v_bad) != 0
print(N, v, c, v_bad)
