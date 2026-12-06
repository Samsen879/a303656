from collections import Counter
from fractions import Fraction as F
from math import lcm

def order(a, m):
    z, k = a % m, 1
    while z != 1:
        z, k = z*a % m, k+1
    return k

p, a = 11, 2
M = lcm(*(order(3,m) for m in (16,49,121)))
N = lcm(*(order(5,m) for m in (16,27,49,121)))
u, v = 55, 52
A, B = 3**(6+M*(u-1)), 5**(6+N*(v-1))
T = F(2*(A+B)-1, 2)
X = T/2
old = 16*27*49
delta = p**a*(-pow(p**a,-1,old) % old)
n = A+B-delta
assert X < n <= 2*X and delta % old == old-1
assert A+B > T and max(A//3**M+B, A+B//5**N) < n
assert pow(3,M,p**a) == pow(5,N,p**a) == 1
assert pow(3,M,p**3) != 1 and pow(5,N,p**3) != 1
assert all((n-x-y) % old == 1
           for x in (3**6,A%old) for y in (5**6,B%old))
assert sum((n-pow(3,6+M*i,p**3)-pow(5,6+N*j,p**3))%p**3==0
           for i in range(p) for j in range(p)) == p

G = p**8
xs = [pow(3,6+M*i,G) for i in range(u)]
ys = [pow(5,6+N*j,G) for j in range(v)]

def vp(z):
    assert z
    h = 0
    while z % p == 0:
        z //= p
        h += 1
    return h

counts = []
for h in (1,2):
    m, mod = p**h, p**(a+h)
    r1, r2 = u%m, v%m
    table = {(n-x)%mod for x in xs[:r1]}
    tail = sum(y%mod in table for y in ys[:r2])
    counts.append((u*v-r1*r2)//m+tail)

key = p**4
left = {x%key:x for x in xs}
assert len(left) == u
terminal = [(n-left[(n-y)%key]-y)%G for y in ys if (n-y)%key in left]
assert len(terminal) == counts[1]
outer = u*v-counts[0]+sum(vp(z)%2==0 for z in terminal)
raw = Counter(vp((n-x-y)%G) for x in xs for y in ys)
assert outer == sum(c for h,c in raw.items() if h%2==0)

physical = outer-(vp(delta)%2==0)
assert (counts,physical) == ([260,23],2620)
print(M,N,sorted(raw.items()),counts,physical,
      F(physical)-F(11,12)*(u*v-1))
