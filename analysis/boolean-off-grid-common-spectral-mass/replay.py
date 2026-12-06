from math import isqrt

X, R = 442368, 432
lo, hi = X//4, X//2
T = (hi-lo)//R
assert T*R == hi-lo
s, t, a = 32, 368, 4
assert (a-s)%16 == (a-t)%16 == 4
r = ((a-t)//4)%108

b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

counts = [0]*R
for w in range(lo+1,hi+1):
    if w%4==1 and w%3==2 and b[w]:
        counts[w%R] += 1

rows = {}
for p in range(5,hi+1,4):
    if not (X**2 < p**3 and p**4 <= X**3):
        continue
    if any(p%d==0 for d in range(2,isqrt(p)+1)):
        continue
    us = [p*k for k in range(lo//p+1,hi//p+1)
          if b[k] and p*k%108==r]
    if us:
        assert all(b[u] and u%4==1 and u%3==2 for u in us)
        rows[p] = [(u,counts[u%R],T-counts[u%R]) for u in us]

print(T,len(rows),sum(map(len,rows.values())),rows[5881])
