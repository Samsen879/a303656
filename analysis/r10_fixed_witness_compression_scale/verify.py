from itertools import product
from math import gcd, isqrt

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def norm(a):
    return dot(a, a)

def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))

def square(n):
    return n >= 0 and isqrt(n)**2 == n

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0
z = 2370
m = C-z*z
h, x = m, pow(2, (m-1)//4, m)
assert (x*x+1) % m == 0
while x*x > m:
    h, x = x, h % x
v = x, isqrt(m-x*x), z
x, y, z = v
assert norm(v) == C and gcd(*v) == 1

i = -y*pow(x, -1, z) % z
u, w = (z, 0, -x), (i, 1, -(x*i+y)//z)
assert cross(u, w) == v
while True:
    if norm(w) < norm(u):
        u, w = w, u
    j = (2*dot(u,w)+norm(u)) // (2*norm(u))
    if j == 0:
        break
    w = tuple(b-j*a for a, b in zip(u, w))
if dot(u,w) < 0:
    w = tuple(-i for i in w)
assert cross(u,w) in (v, tuple(-i for i in v))

A, B, D = norm(u), norm(w), dot(u,w)
E, S = A+B-2*D, A+B+2*D
assert A*B-D*D == C and 0 < 2*D < A <= B and S < 3*A
assert (A % 8, B % 8, E % 8) == (5, 2, 5)
primes = (3, 5, 7, 17)
sq = [{i*i % p for i in range(p)} for p in primes]
counts = [0]*4
for a, b, c in product(range(6), repeat=3):
    J = a*b+a*c+b*c
    if 2 <= a+b+c <= 5 and J:
        disc = (a*A+b*B+c*E)**2-4*C*J
        j = next(i for i, p in enumerate(primes) if disc % p not in sq[i])
        counts[j] += 1
assert counts == [12, 12, 11, 5]

K = 100*S
pm, rm = K*B//C, K*A//C
one = 0
for i in range(-isqrt(pm), isqrt(pm)+1):
    for j in range(-isqrt(rm), isqrt(rm)+1):
        n = A*i*i+2*D*i*j+B*j*j
        if (i > 0 or i == 0 and j > 0) and gcd(i,j) == 1 and n <= K:
            one += 1
            assert not square(n)

two = 0
sq64 = {i*i % 64 for i in range(64)}
for p in range(1, pm+1):
    for r in range(1, rm+1):
        d = isqrt((K*B-C*p)*(K*A-C*r))
        h = isqrt(p*r-1)
        lo, hi = max(-h, -((d+K*D)//C)), min(h, (d-K*D)//C)
        for q in range(lo, hi+1):
            two += 1
            t = A*p+2*D*q+B*r
            disc = t*t-4*C*(p*r-q*q)
            assert disc % 64 not in sq64 or not square(disc)
assert (pm, rm, one, two) == (311, 308, 281, 12_725_744)

def check(M, k, v, out):
    cols = tuple(zip(*M))
    assert all(dot(a,b) == k*(i == j) for i,a in enumerate(cols)
               for j,b in enumerate(cols))
    assert tuple(dot(row,v) for row in M) == out

check(((2,-1,2),(-1,2,2),(2,2,-1)), 9, (1,2,6), (12,15,0))
check(((1,-2,-2),(-2,1,-2),(-2,-2,1)), 9, (1,1,4), (-9,-9,0))
check(((-4,2,2),(-2,-4,1),(-2,-1,-4),(-1,2,-2)),
      25, (17,-10,-6), (-100,0,0,-25))
assert 42**2-4*425 == 8**2 and gcd(425,25) == 25
check(((1,-1,1),(1,1,0),(-1,0,1),(0,1,1)), 3, (1,2,4), (3,3,3,6))
assert norm((1,1,1,2)) == 7
print("A, B, D, S =", A, B, D, S)
print("STOP through", K, "square-scale denominator >=", isqrt(K)+1)
