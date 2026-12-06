from fractions import Fraction

def b2(n):
    assert n > 0
    p = 2
    while p*p <= n:
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        if p % 4 == 3 and v % 2:
            return False
        p += 1
    return n % 4 != 3

q, ds = 163, (3, 21, 39)
assert all(q % d for d in range(2, 13))

def order(a):
    return next(i for i in range(1, q) if pow(a,i,q) == 1)

assert (order(9), order(5)) == (81, 54)
assert [pow(5,d,81) for d in ds] == [44,71,17]
N = [[0]*q for _ in ds]
for row,d in zip(N,ds):
    for i in range(81):
        row[(pow(9,i,q)+pow(5,d,q)) % q] += 1
num = sum((3*row[b]-sum(z[b] for z in N))**2
          for row in N for b in range(q))
assert Fraction(num,27*q*81**2) == Fraction(82,3208329)

s = 3**4 + 5**3
for r,m in [(71,1), (179,5)]:
    for d,want in [(3,True), (21,False)]:
        t = 3**6 + 5**d
        n = t + 81*m
        assert n % 216 == r and t < n <= t+405
        assert b2(n-t) and b2(n-s) == want
