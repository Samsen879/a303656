from math import gcd
from hashlib import sha256
from crt_negative import A,S,E

def block(n):
    x, p = n, 2
    while p*p <= x:
        d = 1
        while x%p == 0:
            x //= p
            d *= p
        if d%4 == 3:
            assert gcd(d,n//d) == 1
            return d
        p = 3 if p==2 else p+2
    return x if x%4 == 3 else 0

t = 1682346754368
assert t%28224 == 0 and all(not block(t+a) for a in A)
assert all(block(t+e) for e in E)
X = {j for j in range(-32,91) if not block(2*t+j)}
V = {j+2*s for j in X for s in S if 2<=j+2*s<=92}
assert sorted(j for j in X if j%2) == [-31,-27,-19,9,25,49,73,85]
assert (sum(0<=j<=58 for j in X),len(V),sum(j%2==0 for j in V)) == (19,74,43)
raw = ''.join(f'{j},{int(j in X)}\n' for j in range(-32,91))
assert sha256(raw.encode()).hexdigest() == (
    '615b554ddf01fa0ec5bc05c18c47cfd82789d61e0182510d6ab74c892b6ed0ff')

t=1682346754368
assert 2*t-31==743113**2+1677044**2
print("PASS full 123-source near miss; 19 inner and 74 total targets")
