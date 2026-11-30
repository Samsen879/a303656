from collections import Counter
from fractions import Fraction as F
from math import prod
import json
from hashlib import sha256
from pathlib import Path

P = (5,13,17,41)
M = prod(P)
mods = [prod(p for i,p in enumerate(P) if s>>i&1) for s in range(16)]
T = 10**18
def ceil(x):
    return -(-x.numerator//x.denominator)
def raw(c,d):
    r = (pow(3,c,M)+pow(5,d,M))%M
    return (r+(M//5)*((pow(3,c,5)-r)%5))%M
floors = []
ticks = []
for e in (0,1):
    floor = [10000]*M
    tick = 0
    for a in range(e,6,2):
        for b in range(10):
            weights = [[0]*n for n in mods]
            for c in range(a,48,6):
                for d in range(b,80,10):
                    for n,w in zip(mods,weights):
                        w[raw(c,d)%n] += 1
            hist = Counter()
            for x in range(M):
                v = sum(w[x%n] for n,w in zip(mods,weights))
                floor[x] = min(floor[x],v)
                hist[v] += 1
            tick = max(tick,sum(ceil(F(T*n,v*v)) for v,n in hist.items()))
    ticks.append(tick)
    floors.append(Counter(floor))
assert ticks == [6757534329525069559,6737761096566205474]
assert floors[0] == floors[1] == {64:1599,67:12792,68:12792,96:1066,100:4264,101:12792}
inv = F(max(ticks)*64**2,T*M)
rho = F(9333,10000)
floor = sum(F(64*n,v*M) for v,n in floors[0].items())
assert inv < rho**3*prod(1-F(3,4*p) for p in P)
assert inv < F(938,1000)**3*prod(F(p-1,p)+F((p-1)**2,p*(2*p-1)**2) for p in P)
assert floor**2 < F(881,1000)**3

# Preserve the independently audited #1589 envelope structure.
data=Path(__file__).with_name('slice-totals.json').read_bytes()
assert sha256(data).hexdigest()=='7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8'
scores=[int(r['score']) for r in json.loads(data)]
assert len(scores)==216
den=3220063*10**15
w,n=17*2**361,366
assert w<=2**n
B=217*(F(11,10)*216)**2
eps=F(1,T)
rhs=(27*B*(F(45360*(n+6),w)+F(144,2**400)))**8*w**5
e=F(3244338169,T)
assert (e-eps)**24<rhs<e**24
caps=[F(v,den)+eps+(rho if r%2 else 1)*e for r,v in enumerate(scores)]
avg=F(sum(scores),216*den)+2*eps+(1+rho)*e/2
assert tuple(ceil(z*T) for z in (max(caps[::2]),max(caps[1::2]),avg))==(225005090738971,226889993808493,224205163438672)
assert max(caps)<F(22689,10**8) and avg<F(22421,10**8)
print('PASS: four split primes, both parity catalogs, exact finite caps')
