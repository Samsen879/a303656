from math import gcd, isqrt

X, n = 10**9, 1910093620
t, s = 3**13 + 5**3, 3**3 + 5
p, q, l, r = 1697953, 13, 5659, 6491
assert X < n <= 2*X and n % 216 == 4
assert X < t*t and t**4 <= X**3 and s**4 <= X
assert (n-t) % 16 == (n-s) % 16 == 4
assert p**3 > X**2 and p**10 <= X**7
assert q**10 > X and q**5 <= X
assert all(all(z % d for d in range(2, isqrt(z)+1))
           for z in (p,q,l,r))
assert p%4 == q%4 == 1 and l%4 == r%4 == 3
assert l**12 > X**5 and r**12 > X**5
u, v = (n-t)//4, (n-s)//4
assert u == p*281 and v == q*l*r and gcd(u*v,35) == 1
assert gcd(281,l*r) == 1 and 281 == 5**2+16**2
