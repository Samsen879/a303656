from math import gcd, isqrt, prod

W, a = 695533608, 644012603
s, t = 3**10 + 5**8, 3**12 + 5**8
X, N = 77195976023056, 101595151532339
left = (5, 23, 43, 19843, 1035379)
right = (79, 27529, 46714903)

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))

assert prod(left) == N-s and prod(right) == N-t
assert all(map(prime, left+right))
assert X < N <= 2*X and N % W == a
assert gcd((a-s)*(a-t), W) == 1 and t-s == 8*3**10

def check(factors, lo, hi, expected):
    mark = min(p for p in factors if p <= 100 and p % 4 == 3)
    ds = [(1, 1)]
    for p in factors:
        if p % 4 == 3:
            ds += [(p*d, -m) for d, m in ds]
    inside = lambda d: X**lo < d**1000 <= X**hi
    old = [(d, m) for d, m in ds if inside(d)]
    new = [(d, m*(inside(d)-inside(mark*d))) for d, m in ds
           if d % mark and inside(d) != inside(mark*d)]
    assert old == new == [expected]
    return mark

u, v = 44521297, 46714903
p = check(left, 550, 551, (u, 1))
p2 = check(right, 552, 553, (v, -1))
r, q = (N-s)//u, (N-t)//v
assert (p, p2, r, q) == (23, 79, 2281945, 2174791)
assert r % p == q % p2 == 0
assert gcd(r, q) == gcd(r*q, W) == 1 and r*u-q*v == t-s

P = W*r*q
def hits(lo, hi):
    return (hi-N)//P - (lo-N)//P
assert hits(X, 2*X) == hits(N-1, N) == 1
assert hits(N, N+1) == 0
for ell, roots in [(13, (1, 10)), (47, (39, 22))]:
    assert ((-u*pow(W*q, -1, ell)) % ell,
            (-v*pow(W*r, -1, ell)) % ell) == roots
    assert roots[0] != roots[1]
