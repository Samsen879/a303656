from fractions import Fraction as F
from math import isqrt

X, Q = 2**16, 13
R = [0]*(2*X+1)
for x in range(isqrt(2*X)+1):
    for y in range(isqrt(2*X-x*x)+1):
        if x or y:
            R[x*x+y*y] += (1+(x>0))*(1+(y>0))
R = [n//4 for n in R]

s, t = 3**10+5**5, 3**10+5**6
rho = [0]*Q
for x in range(Q):
    for y in range(Q):
        rho[(x*x+y*y)%Q] += 1
gram = F(sum(rho[(r-s)%Q]*rho[(r-t)%Q] for r in range(Q)), Q**3)
kappa = F(1953,2500)  # v2(t-s)=2, odd part=5**5

for U,V in ((69000,80000),(2*X-11000,2*X)):
    J = V-U
    assert X <= U < V <= 2*X and J**5 >= X**4 and Q**4 <= X
    count, a, b = [0]*Q, [0]*Q, [0]*Q
    cross = 0
    for n in range(U+1,V+1):
        j = n%Q
        x = R[n-s] if n>s else 0
        y = R[n-t] if n>t else 0
        count[j] += 1
        a[j] += x
        b[j] += y
        cross += x*y
    active = F(max(0,V-max(U,t)),J)
    projected = sum(F(x*y,k) for x,y,k in zip(a,b,count))
    print(U,V,active,cross,active*kappa,gram,(cross-projected)/J)
