from math import isqrt
from collections import Counter
p = Counter()
for e in (4,-4):
    p[e+4] += 1
p[4] += 2+49284
for e in (2,-2):
    p[e+4] += 356
assert sorted(p.items()) == [(0,1),(2,356),(4,49286),(6,356),(8,1)]
norms = (176**2+11*40**2, 180**2+11*40**2)
assert norms == (48576,50000)
assert norms[0]*norms[1] == 2428800000
assert all(isqrt(v)**2!=v for v in (*norms,norms[0]*norms[1]))
assert 356**2-4*49284 == -11*80**2
print("reciprocal polynomial and all three nonsquare norm controls pass")
