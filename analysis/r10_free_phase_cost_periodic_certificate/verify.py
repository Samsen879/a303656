from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor

t = F(9, 2)
res = {1: (7, 11), -1: (1, 5)}

def families(s):
    return [(F(k), F(3), s) for k in (1, 2, 3)] + [
        (F(r)/t, F(12)/t, -s*F(4,3)) for r in res[s]]

def h(s, x):
    c = sum(ceil((t*x-r)/12) for r in res[s])
    return floor(x)-F(4,3)*c if s == 1 else F(4,3)*c-ceil(x)

def cuts(s, a, b):
    return sorted({a,b} | {
        x+k*step for x,step,_ in families(s)
        for k in range(ceil(b/step)+1) if a < x+k*step < b})

def pieces(s, a, b):
    v = cuts(s,a,b)
    return [(l,r,h(s,(l+r)/2)) for l,r in zip(v,v[1:])]

def osc(s):
    v = [F(0)]
    for l,r,z in pieces(s,F(0),F(8)):
        v.append(v[-1]+(r-l)*(z-F(1,6)))
    assert v[-1] == 0
    return max(v)-min(v)

def lb(s, a, b=F(64)):
    return (sum(z*(1/l-1/r) for l,r,z in pieces(s,a,b))
            + F(1,6)/b-osc(s)/b**2)

assert h(-1,1/t) == -1 and h(1,7/t) == 1
assert h(-1,F(1)) == F(1,3) and h(1,F(1)) == 1
for s,a in ((1,F(14,9)), (-1,F(2,9))):
    assert osc(s) == F(14,27)
    assert all(lb(s,v,F(16)) > 0 for v in cuts(s,a,F(16)))

P = [7,11,19,23,31,43]
seeds = sorted([(q*q,q,1) for q in P] +
               [(q*q,p*q,-1) for p,q in combinations(P,2)])[:16]
base = t/2+lb(-1,1/t)/2
gain = [lb(s,F(A,m)/t)/(2*m) for A,m,s in seeds]
assert base+gain[0]+gain[2] > F(59,20)
units = [floor(10**6*g) for g in gain]
assert units == [2698,1126,5471,788,1656,1809,557,1069,
                 1196,1289,337,522,616,685,701,172]
assert sum(units)+floor(base*10**6) == 2964697
assert base+sum(gain) > F(2964697,10**6)

n,D = 7*11*19,1602
assert n < D <= 19*11**2 and n % 12 == 11
assert 1-int(n%11 == 0)-int(n%19 == 0) == -1
