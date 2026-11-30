from fractions import Fraction as F
from math import prod

tags = [3**(4+6*i)+5**d for i in range(21) for d in (5,23)]
P = (19,127,43)
w = [F(1)]*len(tags)
r, Q, targets = 443, 1512, []
for p in P:
    mass = [sum(a for s,a in zip(tags,w) if s%p == t) for t in range(p)]
    t = max(range(p), key=mass.__getitem__)
    targets.append(t)
    w = [a*F(p+1,p)/(p if s%p == t else 1) for s,a in zip(tags,w)]
    r += Q*((t-r)*pow(Q,-1,p)%p)
    Q *= p

assert targets == [6,10,24] and (r,Q) == (10888355,156883608)
assert sum(w)/len(tags) == F(6328678400,10765930081)

s = tags[9]
D = prod(p for p in P if (r-s)%p == 0)
X = 3**260
n0 = r+Q*((X-r)//Q+1)
m0, M = (n0-s)//9, Q//9
j = (-(m0//D)*pow(M//D,-1,D))%D
n = n0+j*Q
assert (D,j,n-X) == (817,242,37976714930)
assert X < n < n+Q <= 2*X
assert (n-s)//9 % D**2 == 0 and (n+Q-s)//9 % D**2 != 0
print(targets, sum(w)/len(tags), D, j)

