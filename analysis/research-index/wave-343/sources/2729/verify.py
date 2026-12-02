from fractions import Fraction as F
from itertools import product

p, q, gamma = 19, 7, F(61,50)
X = F(457,4)
lengths = [next(i for i in range(20) if (4*b**i)**100 > X**99)
           for b in (3,5)]
J = [3**u + 5**v for u,v in product(*map(range,lengths))]
H = [pow(3,u,133) + pow(5,v,133) for u,v in product(range(18), repeat=2)]
phase = [pow(9,u,133)+1 for u in range(9)]
assert len(J) == 12 and J.count(28) == 2
assert all((2*X-s)//1 - (X-s)//1 == 114 for s in J)

def mean(xs):
    xs = list(xs)
    return sum(xs)/len(xs)

def clip(s, a):
    return max(F(0), 1-gamma*(s-a))

def nu(x, r):
    return F(r+1,r) - (x%r == 0)

def profile(L, y, z):
    return mean(nu(y-s,p)*nu(z-s,q) for s in L)

S = [mean(F(s%q != z) for s in phase) for z in range(q)]
A = [[mean(F(s%q != z and s%p == y) for s in phase)
      for z in range(q)] for y in range(p)]
g = [[clip(s,a) for s,a in zip(S,row)] for row in A]
V = [[profile(J,y,z)-profile(H,y,z) for z in range(q)] for y in range(p)]
row = list(map(mean,g))
col = list(map(mean,zip(*g)))
g0 = mean(row)
assert mean(V[y][z]*(g[y][z]-row[y]-col[z]+g0)
            for y,z in product(range(p),range(q))) == -F(2074,322382025)
U = [mean(clip(s,mean(a)) for s in S) for a in A]
assert mean((row[y]-g0-U[y]+mean(U))**2
            for y in range(p)) == F(29768,975106125)
assert gamma**2*mean(mean((v-mean(a))**2 for v in a) for a in A) == F(3721,3491250)

K, B = F(11,90*2**26), F(1,50)
assert (F(300,49)*F(3,2))**3 * F(3,2)*K*K*(B*B/2)**2 < F(54,10**9)**3
assert F(204,1000)*F(54,10**9) < F(1,9500)**2
