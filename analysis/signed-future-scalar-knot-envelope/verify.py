from collections import Counter
from fractions import Fraction as F
from itertools import product

def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs)

def norms(m):
    c = Counter((u*u+v*v) % m for u,v in product(range(m), repeat=2))
    return [F(c[t], m) for t in range(m)]

X, gamma = F(457,4), F(7,5)
p, q, q0 = 19, 7, 216
M, Q = q0*p*q, q0*p*q*q
lengths = [next(i for i in range(20) if (4*b**i)**100 > X**99)
           for b in (3,5)]
J = [3**u+5**v for u,v in product(*map(range,lengths))]
assert lengths == [4,3] and J.count(28) == 2
assert all((2*X-s)//1-(X-s)//1 == 114 for s in J)
assert pow(3,129,Q) == pow(3,3,Q) and pow(5,126,Q) == 1
H = [pow(3,u,M)+pow(5,v,M)
     for u,v in product(range(3,21), range(18))]
phase = [pow(9,u,p*q)+1 for u in range(9)]
assert pow(9,9,p*q) == pow(5,18,p*q) == 1
N8, N27 = norms(8), norms(27)

def low(x):
    return N8[x%8]*N27[x%27]

def clip(s,a):
    return max(F(0), 1-gamma*(s-a))

lo, hi, m = F(2,3), F(1), F(6,7)
assert max(Counter(s%q for s in phase).values()) == 3
v = mean(1-F(2-(s%q == t%q),q)-m*m
         for s,t in product(phase, repeat=2))
assert v == (m-lo)*(hi-m) == F(4,147)
A = [m*mean(F(s%p == y) for s in phase) for y in range(p)]
first = [((hi-m)*clip(lo,a)+(m-lo)*clip(hi,a))/(hi-lo) for a in A]
assert set(first) == {F(1,35), F(3,35)}
assert all(clip(m,a) == 0 for a in A)

g = [[clip(mean(F(s%p != y and s%q != z) for s in phase),0)
      for z in range(q)] for y in range(p)]
row = list(map(mean,g))
k1 = [-(first[s%p]-mean(first))/p for s in range(p*q)]
k2 = [-mean((F(p+1,p)-(y%p == s%p))*(g[y][s%q]-row[y])
            for y in range(p))/q for s in range(p*q)]

def signed(k,n):
    return (mean(low(n-s)*k[s%(p*q)] for s in J)
            - mean(low(n-s)*k[s%(p*q)] for s in H))

for n, first_want, total_want in [
    (50, F(389,1228122), F(1358149,386858430)),
    (74, -F(671,2046870), -F(17389,25790562)),
]:
    assert n%8 == 2 and n%3 == 2
    assert signed(k1,n) == first_want
    assert signed(k1,n)+signed(k2,n) == total_want
