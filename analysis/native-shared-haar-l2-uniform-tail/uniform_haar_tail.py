from collections import Counter
from fractions import Fraction as F
from math import lcm, prod

P, Q = (7,19,31,11,71), (43,127,211,631,883)
t = 566731091
assert t%216 == 11 and all(t%p == 3 for p in P)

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
assert all(pow(9,315,p)==pow(5,630,p)==1 for p in Q)
G = Counter(tuple(tag(c,d,u,v+5*j,p) for p in Q)
            for u,v in S for j in range(7))
n = sum(G.values())
assert n == 9387

s = F(len(S),1575)
ids = [[i for i in range(5) if mask>>i&1] for mask in range(32)]
orders = [next(j for j in range(1,p) if pow(9,j,p)==1) for p in Q]
C = []
for I in ids:
    H = Counter()
    for addr,w in G.items():
        H[tuple(addr[i] for i in I)] += w
    q = F(sum(k*k for k in H.values()),n*n)
    assert q <= 1/(s*lcm(*(orders[i] for i in I)))
    C.append(q)

g = [F(p,(p-1)**2) for p in Q]
a = [1-g[i]/p for i,p in enumerate(Q)]
def energy(mask):
    return sum(C[j]*prod(g[i] for i in ids[j])*
               prod(a[i] for i in ids[mask] if not j>>i&1)
               for j in range(32) if not (j&~mask))

for i,p in enumerate(Q):
    bit = 1<<i
    old = bit-1
    actual = energy(old|bit)-energy(old)
    signed = g[i]*sum(
        prod(g[k] for k in ids[j]) *
        prod(a[k] for k in ids[old] if not j>>k&1) *
        (C[j|bit]-C[j]/p) for j in range(bit))
    positive = g[i]*sum(prod(g[k] for k in ids[j])*C[j|bit]
                        for j in range(bit))
    order_bound = g[i]/s*sum(
        prod(g[k] for k in ids[j]) *
        F(1,lcm(orders[i],*(orders[k] for k in ids[j])))
        for j in range(bit))
    assert 0 <= actual == signed <= positive <= order_bound
    print(p,actual*10**12//1,-(-positive*10**12//1),
          -(-order_bound*10**12//1))

assert C[3] != C[1]*C[2]
print("orders",orders)
print("43,127 shared",C[3],C[1]*C[2])
