from fractions import Fraction as F
from math import isqrt, prod

X, z, y = 100000, 17, 173
limit = 2*X + 18
ps = [p for p in range(2,isqrt(limit)+1)
      if all(p%d for d in range(2,isqrt(p)+1))]
sq = {a*a+b*b for a in range(isqrt(limit)+1)
      for b in range(isqrt(limit-a*a)+1)}

def factors(n):
    out = []
    for p in ps:
        if p*p > n:
            break
        while n%p == 0:
            out.append(p)
            n //= p
    return out+([n] if n>1 else [])

def assign(n):
    fs = factors(n)
    if fs[-1] > y:
        return None
    if any(p>z and p%4==3 for p in fs):
        return "inert"
    if prod(p for p in fs if p<=z)**4 > X:
        return "small"
    P = 1
    for p in reversed(fs):
        assert p>z and p%4==1
        P *= p
        if P**4 > X**3:
            assert P**4 <= X**3*y**4
            return P
    raise AssertionError("stopping threshold not reached")

r0 = 0
while y**(4*r0) < X**3:
    r0 += 1
budget = prod(F(p,p-2) for p in ps if z<p<=y and p%4==1)/2**r0

for h in (6,18):
    rows, exc = {}, {"inert":0, "small":0}
    for n in range(X+1,2*X+1):
        if n+h not in sq:
            continue
        P = assign(n+h)
        if isinstance(P,str):
            exc[P] += 1
        elif P is not None:
            rows[n] = P

    products = set(rows.values())
    switched = {P*k-h:P for P in products
                for k in range((X+h)//P+1,(2*X+h)//P+1)
                if k in sq and assign(P*k)==P}
    assert rows == switched
    assert sum(F(1,P) for P in products) <= budget
    repeats = [(n,P,factors(P)) for n,P in rows.items()
               if len(set(factors(P)))<len(factors(P))]
    print(h,exc["inert"],exc["small"],len(rows),
          sum(n in sq for n in rows),len(repeats),min(repeats))

