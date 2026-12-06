from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

q0, q, r = 216*7, 216*7*5, 11
moduli = (8,27,7,5)
nu = {}
for d in moduli:
    h = Counter((a*a+b*b)%d for a,b in product(range(d),repeat=2))
    nu[d] = [F(h[i],d) for i in range(d)]

def inverse(a):
    return sum(1/x for x in a)/len(a)

assert nu[5] == [F(9,5)]+[F(4,5)]*4
assert inverse(nu[5]) == F(10,9) < F(9,8)
assert all(pow(3,c+12,q)==pow(3,c,q) for c in range(3,15))
assert all(pow(5,d+18,q)==pow(5,d,q) for d in range(1,19))
labels = [3**c+5**d for c,d in product(range(3,15),range(1,19))]

def profile(n,ds):
    return sum(prod(nu[p][(n-t)%p] for p in ds)
               for t in labels)/len(labels)

worst, masses = F(0), set()
for n in range(r,q0,216):
    h = profile(n,moduli[:3])
    full = [profile(n+q0*j,moduli) for j in range(5)]
    assert h==sum(full)/5 and min(full)>0
    worst = max(worst,inverse([x/h for x in full]))
    phase = [3**c+5**18 for c in range(4,16,2)]
    S = F(sum((n-t)%7!=0 for t in phase),len(phase))*F(7,6)
    masses.add(S)
    assert h>=F(2,27)*F(48,49)*S
assert worst==F(55,52)<F(10,9)
print("native maximum split inverse:",worst)
print("native inert masses:",*sorted(masses))

X = 10000
sample = Counter(n%q for n in range(X+1,2*X+1) if n%216==r)
N, m = sum(sample.values()), q//216
_, b = divmod(N,m)
tv = sum(abs(F(sample[i],N)-F(1,m)) for i in range(r,q,216))/2
assert tv==F(b*(m-b),N*m)==F(132,805)
print("window count, remainder, TV:",N,b,tv)
