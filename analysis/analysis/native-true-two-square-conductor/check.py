from collections import Counter
from fractions import Fraction as F
from math import prod

p, q = 11, 23
D = p*p*q

def order(a, m):
    v, j = a % m, 1
    while v != 1:
        v, j = v*a % m, j+1
    return j

def profile(m, d):
    A = order(pow(3,8,m),m)
    B = order(pow(5,216,m),m)
    return Counter((pow(3,8*i,m)+pow(5,d+216*j,m)) % m
                   for i in range(A) for j in range(B))

def energy(d, e):
    def collision(m):
        a, b = profile(m,d), profile(m,e)
        return F(sum(v*b[x] for x,v in a.items()),
                 sum(a.values())*sum(b.values()))
    divisors = [(D,1),(D//p,-1),(D//q,-1),(p,1)]
    return sum(sign*m*collision(m) for m,sign in divisors)/D**2

energies = [energy(d,e) for d,e in [(8,8),(8,80),(80,80)]]
assert energies == [F(12,203729515)]*3
print(energies)

def ramanujan(h):
    return prod(u*(h%u == 0)-(u//l)*(h%(u//l) == 0)
                for l,u in [(p,p*p),(q,q)])

X = 5**2880
s, t = 3**1000+5**224, 3**2008+5**296
M, x = 1512, 3*X//5+5
Y = M*8192+17

for r in (287,1043):
    a,b = (x-r)//M,(x+Y-r)//M

    def term(j):
        n = r+M*j
        return ramanujan(n-s)*ramanujan(n-t)

    direct = sum(term(j) for j in range(a+1,b+1))
    by_floors = sum(term(j)*((b-j)//D-(a-j)//D) for j in range(D))
    assert direct == by_floors
    print(r%216,b-a,F(direct-(b-a)*ramanujan(t-s),D**2))
