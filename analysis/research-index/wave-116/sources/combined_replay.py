from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial

P = list(product(range(2), repeat=2))
G = Counter((a*a+b*b, a % 2, b % 2)
            for a, b in product(range(-12, 13), repeat=2))

def r(n):
    return sum(G[n, i, j] for i, j in P)

def S(x, m):
    return sum(r(j)*r(j+m) for j in range(x // 1 + 1)) if x >= 0 else 0

def A(x, m):
    return sum(G[n,i,j]*G[n+m,i,j]
               for n in range(x // 1 + 1) for i,j in P)

for m in range(2, 65, 2):
    for j in range(65):
        x = F(j, 2)
        s = S(x/2, m//2)
        assert S(x,m) == (s if m % 4 else 2*A(x,m)-s)

c = [F(8), F(4)]
for k in range(2, 12):
    c.append(12*sum(F(1, 2**j) for j in range(k-1))-c[-1]/2)
    assert c[-1] == F(8*abs(2**(k+1)-3), 2**k)

H = [(9//d, 2*j, d) for d in (1,3,9) for j in range(d)]
assert len(H) == 13
assert all(a % 2 == d % 2 == 1 and b % 2 == 0 for a,b,d in H)
assert sum(a % 3 == b % 3 == d % 3 == 0 for a,b,d in H) == 1

# 真实标签 s=1+1，t=9+25，h=32。t 分别落在上端和下端。
assert S(0,32)-S(-17,32) == 4
assert S(17,32)-S(0,32) == sum(r(j)*r(j+32) for j in range(1,18))

def exp_hi(t):
    return sum(t**i/factorial(i) for i in range(25)) \
        + t**25/factorial(25)/(1-t/26)

assert exp_hi(F(5,2)) < 13 and exp_hi(F(7,2)) < 35
assert exp_hi(F(11,4)) < 16 and F(13,4)**5 < F(9,4)**8
assert 625*3**10*9 < 10**9
assert 5*16*(96+576+720+144) < 10**6
assert 9*10**9 + F(4,3)*4*3*10**9*10**6 < 2*10**16

d = F(4984780015, 10**18)
B = (F(11,10)*216)**2
eta = d**3/(432*217*B*144*2**235)
eps = eta/8
assert F(2943,10**111) < eta < F(2944,10**111)
assert F(1,2**361) <= eps < F(1,2**360)
assert F(30240*518,2**512) < eps
assert 217*B*F(45360*382,2**141) < d**3/432
print(2080, *c[:5], len(H), 361)
