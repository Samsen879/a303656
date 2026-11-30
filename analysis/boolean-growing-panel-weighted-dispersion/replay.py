from collections import Counter
from fractions import Fraction as F
from math import isqrt

X,p,R = 442368,5881,756
assert X**2 < p**3 and p**4 <= X**3 and p%4 == 1
assert all(p%d for d in range(2,isqrt(p)+1))
lo,hi = X//4,X//2
N = (hi-lo+R-1)//R*R
labels = sorted(3**c+5**d for c in range(3,13,2)
                for d in range(1,13,2)
                if 3**c+5**d <= X//8 and (3**c+5**d)%16 == 0)
r = 368
direct = Counter()
for j,t in enumerate(labels):
    if t%432 == r:
        for s in labels[:j]:
            direct[(t-s)//4] += 2

def blocks(a):
    if len(a)<2:
        return Counter()
    m = len(a)//2
    left,right = a[:m],a[m:]
    out = blocks(left)+blocks(right)
    for t in right:
        if t%432 == r:
            for s in left:
                out[(t-s)//4] += 2
    return out

assert direct == blocks(labels)
fiber = [u for u in range(lo+1,hi+1) if u%108 == ((4-r)//4)%108]
def norm(n):
    return any(isqrt(n-x*x)**2 == n-x*x for x in range(isqrt(n)+1))
hits = {u for u in fiber if u%p == 0 and norm(u//p)}
kernel = Counter()
for h,m in direct.items():
    for u in fiber:
        kernel[(u+h-lo-1)%N] += m*(len(fiber)*(u in hits)-len(hits))

sums = Counter()
for w,z in kernel.items():
    sums[w%R] += z
copies = N//R
res = [copies*kernel[w]-sums[w%R] for w in range(N)]
assert all(sum(res[j::R]) == 0 for j in range(R))
energy = sum(z*z for z in res)
assert copies*sum(z*z for z in kernel.values()) == (
    sum(z*z for z in sums.values())+F(energy,copies))
print(len(labels),r,len(fiber),len(hits),sum(direct.values()),N,copies,energy)
