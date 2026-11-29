from itertools import product
from math import isqrt

def powers(a, cap):
    p = 1
    while p <= cap:
        yield p
        p *= a

def counts(a, b, X, H, q):
    labels = [(u,v) for u,v in product(powers(a,2*X), powers(b,2*X))
              if u+v <= 2*X]
    rows = [(u,v,w,z) for (u,v),(w,z) in product(labels,labels)
            if 0 < abs(u+v-w-z) <= H and (u+v-w-z) % q == 0]
    return len(rows), sum(4*max(row) <= H for row in rows)

assert [counts(a,b,4096,64,q) for a,b in [(3,5),(7,13)]
        for q in [1,24]] == [(262,30),(40,0),(48,12),(8,0)]
assert 3**6+1-(3**4+5**4) == 24
assert 7**2+1-(7+13) == 7**4+13**2-(7**3+13**3) == 30
assert (1+5)-(3+1) == (3**2+1)-(3+5) == 2

def b(n):
    return any(isqrt(n-a*a)**2 == n-a*a for a in range(isqrt(n)+1))

assert [sum(b(n)*b(n+h) for n in range(33,65)) for h in (2,4,12,30)] \
       == [2,7,7,3]
