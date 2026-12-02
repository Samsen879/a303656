from fractions import Fraction as F
from itertools import product
from collections import Counter
from bisect import bisect_left
from math import comb, prod

seed = 566731091
P, Q = (7,19,31,11,71), (43,127,211,631,883)
def tag(u,v,p):
    return (pow(3,2*u,p)+pow(5,5+18*v,p)) % p

T = [sum(all(tag(u,v,p) != seed%p for p in P) for v in range(5))
     for u in range(315)]
n = 7*sum(T)
H = Counter()
for u,v in product(range(315),range(7)):
    if T[u]:
        H[tag(u,v,43),tag(u,v,127)] += T[u]
A, B = [0]*43, [0]*127
for (i,j),h in H.items():
    A[i] += h
    B[j] += h
assert sum(A) == sum(B) == n == 9387

peaks = [max(Counter(tag(u,v,p) for u,v in
                     product(range(315),range(35))).values()) for p in Q]
ell = (1-sum(min(F(1,7),F(h,n)) for h in peaks))/prod(F(p-1,p) for p in Q)
b = 1+F(85488999,10**12)/(1-ell)
U = F(43*127,42*126)
c, den = U/n, 43*127
Y = sorted(c*h for h in B)
S = [[F(0)] for _ in range(4)]
for y in Y:
    for j in range(4):
        S[j].append(S[j][-1]+y**j)

def parts(d):
    raw = F(0)
    for a in A:
        z = c*(n-a)-b
        k = bisect_left(Y,z)
        raw += sum((-1)**j*comb(d,j)*z**(d-j)*S[j][k]
                   for j in range(d+1))
    def hinge(x):
        return max(F(0),x-b)**d
    corr = sum(hinge(c*(n-A[i]-B[j]+h))-hinge(c*(n-A[i]-B[j]))
               for (i,j),h in H.items())
    return raw/den, corr/den

a2,c2 = parts(2)
a3,c3 = parts(3)
fac = (1-ell/b)/(ell*b*b)
lo = fac*(a2+c2)+(a3+c3)/(b**3*U)
err = (1-b/U)*(a3+c3)/b**4

def gap(x):
    return fac*(x-b)**2+(x-b)**3/(b**3*x) if x>b else F(0)

J = sorted(range(127),key=lambda j:(B[j],j))
old = sum(len(K)*gap(c*(n-A[i]-F(sum(B[j]-H[i,j] for j in K),len(K))))
          for K in (J[:64],J[64:]) for i in range(43))/den
exact = sum(gap(c*(n-a-v+H[i,j]))
            for i,a in enumerate(A) for j,v in enumerate(B))/den
assert old < lo < exact <= lo+err
assert c2 > 0 and c3 > 0
print(n,len(H),len(set(A)),len(set(B)))
print(*(x*10**15//1 for x in (old,lo,exact)))
print(-(-err*10**15//1), (fac*c2+c3/(b**3*U))*10**15//1)
