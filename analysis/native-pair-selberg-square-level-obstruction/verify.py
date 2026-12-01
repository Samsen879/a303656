from fractions import Fraction as F
from math import lcm

L, n = 2940465204810, 1339546211
visible = (379,271,1567,163,811,431,827,2287)

def shift(x, m):
    return (pow(3,10+L*x,m) + pow(5,8,m)) % m

assert all((n-shift(x,p)) % p for x in (0,1) for p in visible)
assert (shift(1,43**2)-shift(0,43**2)) % 43**2 == 1204
assert 1204 % 43 == 0 and 1204 % 43**2 != 0
assert (shift(1,947)-shift(0,947)) % 947 == 613

def bad(p, v):
    return 1 - F(p-1,p+1)*sum(F(1,p**j) for j in range(v+1))

g = {1:F(1), 43:bad(43,1), 947:bad(947,0)}
assert (g[43], g[947]) == (F(1,43), F(1,474))
g[43*947] = g[43]*g[947]
G = 1 + sum(g[p]/(1-g[p]) for p in (43,947))
w = {1:F(1), **{p:-1/((1-g[p])*G) for p in (43,947)}}
assert sum(w[d]*w[e]*g[lcm(d,e)] for d in w for e in w) == 1/G
assert 1/G == F(19866,20381)
