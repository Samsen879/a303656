from collections import Counter
from fractions import Fraction as F
from math import lcm

def order(a, m):
    x, k = a % m, 1
    while x != 1:
        x, k = x*a % m, k+1
    return k

def collision(count, m):
    bins = Counter()
    for x, n in count.items():
        bins[x % m] += n
    return F(sum(n*n for n in bins.values()), sum(bins.values())**2)

a = 7*23
L, D = order(9,a), lcm(18,order(5,a))
base, weighted = Counter(), Counter()
for i in range(L):
    for d in range(D):
        s = (pow(9,i,a)+pow(5,d,a)) % a
        v = (17-pow(5,d,27)) % 27
        w = 1 if v == 0 else (0 if v % 3 == 0 and v % 9 else 4)
        base[s] += 1
        weighted[s] += w

assert collision(base,a) <= F(1,L)
c7, c23, joint = [collision(weighted,m) for m in (7,23,a)]
assert joint != c7*c23
print(L, D, collision(base,a), F(1,L))
print(c7, c23, joint)

for k in (1,2,3):
    def local(x):
        if x == 0:
            return F(1,7) if k % 2 else F(1)
        v = 0
        while x % 7 == 0:
            x //= 7
            v += 1
        return F(8,7) if v % 2 == 0 else F(0)

    n = 7**k
    u = [local(x)-1 for x in range(n)]
    cor = [sum(u[x]*u[(x+h)%n] for x in range(n))/n for h in (0,1,7)]
    assert cor[1] == -F(1,49) and max(map(abs,cor)) <= F(1,7)
    print(k, *cor)
