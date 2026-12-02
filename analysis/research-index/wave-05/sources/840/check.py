from math import gcd, isqrt

X, Q = 10152000, 432*5*7**4
n = X + 4
ts = [n, n+Q]
assert ts == list(range(n, 2*X+1, Q))
assert n-Q <= X and all(z % 216 == 4 for z in ts)

def s(c, d):
    return 3**c + 5**d

def rem(z, cd):
    h = z-s(*cd)
    assert h > 0 and h % 16 == 4
    return h//4

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def norm(u):
    return any(i*i + isqrt(u-i*i)**2 == u
               for i in range(isqrt(u)+1))

def hi(p):
    return prime(p) and p%4 == 1 and X**2 < p**3 and p**10 <= X**7

lo = [p for p in range(5,30,4)
      if prime(p) and X < p**10 and p**5 <= X]
assert lo == [13,17] and 30**5 > X

t, a, b = (3,9), (11,1), (7,1)
U, A, B = [[rem(z, cd) for z in ts] for cd in (t,a,b)]
assert all(gcd(u,35) == 1 for u in U+A+B)
assert all(s(*c) < s(*t) and all(x != y for x,y in zip(c,t))
           for c in (a,b))
assert hi(49993) and U[0] % 49993 == 0 and norm(U[0])
assert not any(U[1] % p == 0 and hi(p)
               for p in range(5,isqrt(U[1])+1,4))
# Any high divisor exceeds sqrt(U[1]), so check its complementary divisor.
assert not any(U[1] % d == 0 and hi(U[1]//d)
               for d in range(1,isqrt(U[1])+1))
hits = lambda row: [[p for p in lo if u%p == 0 and norm(u)] for u in row]
assert hits(A) == [[17],[]] and hits(B) == [[],[17]]
assert gcd(U[0]//49993,A[0]//17) == 1

# Original g=1 with a shared raw factor, in the same X-window.
z, p, q = 16187908, 47381, 17
assert X < z <= 2*X and z%216 == 4 and hi(p)
assert s(5,7) > s(3,1)
u, v = rem(z,(5,7)), rem(z,(3,1))
assert norm(u) and norm(v) and u%p == v%q == 0
assert gcd(u,v) == 17 and gcd(u//p,v//q) == 1
print(U, A, B, (u,v))
