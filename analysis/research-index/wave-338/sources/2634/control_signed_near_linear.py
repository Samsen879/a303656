from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor, isqrt

def gauss(a, k, d):
    return Counter((a*x*x+k*x) % d for x in range(d))

def multiply(A, B):
    C = Counter()
    for (i,x), (j,y) in product(A.items(), B.items()):
        C[(i+j) % 8] += x*y
    return C

def norm(A):
    C = multiply(A, Counter({-i % 8: x for i,x in A.items()}))
    return tuple(C[j]-C[j+4] for j in range(4))  # z^4 = -1

assert (64-4) % 5 == 0
for a, sign in ((1,-1), (3,1)):
    A = gauss(5*a, 0, 8)
    C = multiply(A, gauss(5*a, 10, 8))
    D = multiply(A, gauss(5*a, 40, 8))
    assert norm(C) == norm(D) == (256,0,0,0)
    assert norm(C+D) == (512,256*sign,0,-256*sign)

q, X = 65537, F(8590065667,4)
assert X < q*q and 2*q <= X/128**2
labels = [3**u+5**v for u,v in product(range(4),range(3))]
assert labels.count(28) == 2
assert floor(2*X)-floor(X) == 2147516417
roots = [[] for _ in range(q)]
for v in range(q):
    roots[v*v % q].append(v)

def disk(T, shift, a):
    count = 0
    for u in range(isqrt(T)+1):
        R = isqrt(T-u*u)
        count += (1 if u == 0 else 2)*sum(
            (R-r)//q - (-R-1-r)//q for r in roots[(a-shift-u*u) % q])
    return count

physical = tuple(sum(disk(floor(2*X)-h,h,a)-disk(floor(X)-h,h,a)
                     for h in labels) for a in (0,18))
modular = tuple(sum(len(roots[(a-h-u*u) % q]) for h in labels
                    for u in range(q)) for a in (0,18))
assert physical == (1236008,1235768) and modular == (786432,786432)

print("PASS literal noninteger long-period window and exact wrapped Gauss alias")
