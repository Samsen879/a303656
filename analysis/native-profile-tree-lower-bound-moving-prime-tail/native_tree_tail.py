from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

P = (7,19,31,11,71)
Q = (43,127,211,631,883)
seed = 566731091
assert seed%216 == 11 and all(seed%p == 3 for p in P)

def tag(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

def live(c,d):
    return [(u,v) for u in range(315) for v in range(5)
            if all(tag(c,d,u,v,p) != 3 for p in P)]

phases = [(c,d) for c in range(2) for d in range(18)
          if (1,2,2,0,1,2,0,0)[(11-3**c-5**d)%8]
          and ((11-5**d)%3 or (11-5**d)%27 in (9,18))]
c,d = max(phases,key=lambda z:len(live(*z)))
S = live(c,d)
assert (c,d,len(S)) == (0,5,1341)
G = Counter(tuple(tag(c,d,u,v+5*j,p) for p in Q)
            for u,v in S for j in range(7))
n = sum(G.values())
d0 = prod(F(p-1,p) for p in Q)
assert n == 9387 and set(G.values()) == {1}

ell = F(5407686363684509,5796623360354400)
V = F(6596538701637223364875576721456129,
      77162428309189300957372500000000000000)
b = 1+V/(1-ell)
hits = [[0]*p for p in Q]
for j,addr in enumerate(G):
    for i,y in enumerate(addr):
        hits[i][y] |= 1 << j

grid = ([12,5,3,13,36,18], [8,2,1,5,29,25],
        [0,20,5,30,1,22], [0,404,222,20,3,12], [2,71,1,18,11])

def count(t):
    mask = 0
    for i,y in enumerate(t):
        mask |= hits[i][y]
    return mask.bit_count()

M = prod(map(len,grid))
mx = max(map(count,product(*grid)))
delta_count = min(
    abs(count(t[:i]+(y,)+t[i:])-count(t[:i]+(z,)+t[i:]))
    for i in range(5)
    for t in product(*(grid[:i]+grid[i+1:]))
    for y in grid[i] for z in grid[i] if y<z)
delta = 1/(n*d0)
a = (n-mx)*delta
assert (M,mx,delta_count) == (6480,338,1) and a>b
unit = (2/(ell*b*b)-2/a**3)*delta**2/(8*prod(Q))
no883 = 2*(len(grid[-1])//2)*prod(map(len,grid[:-1]))
out = (unit*10**24//1,(M-32)*unit*10**24//1,no883*unit*10**24//1)
assert out == (362,2337034,1878906)
print("grid",M,mx,delta_count)
print("scaled lower controls",*out)

def second(cols):
    total = 0
    for mask in range(1<<len(cols)):
        E = [i for j,i in enumerate(cols) if mask>>j&1]
        h = Counter()
        for addr,w in G.items():
            h[tuple(addr[i] for i in E)] += w
        total += prod(Q[i]-2 for i in cols if i not in E)*sum(k*k for k in h.values())
    return F(total*prod(Q[i] for i in cols),n*n*prod((Q[i]-1)**2 for i in cols))

v883 = second(range(5))-second(range(4))
assert v883*10**12//1 == 2676761
print("omit 883 L2 squared, floor at 1e12",v883*10**12//1)
