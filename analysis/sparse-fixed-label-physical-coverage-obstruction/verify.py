from math import isqrt

ps = [7, 11, 19, 23, 31, 43]
tags = [3**c + 5**d for c,d in
        [(0,0),(1,1),(2,2),(3,3),(4,4),(6,2)]]
mods = [216] + ps

def crt(residues):
    a, B = 0, 1
    for u, p in zip(residues, mods):
        a += B*((u-a)*pow(B,-1,p) % p)
        B *= p
    return a, B

def dead(n):
    return all((n-s)%p == 0 and (n-s)%(p*p) != 0
               for s,p in zip(tags, ps))

a, B = crt([71]+tags)
X = 10**12
row = range(a+B*((X-a)//B+1), 2*X+1, B)
hits = [n for n in row if dead(n)]
assert (len(row),len(hits),hits[0]) == (103,68,1009656905903)
assert hits[0] == 425659**2 + 910204**2 + 6
print(B,len(row),len(hits),hits[0])

pairs = [(1,8)]
for s,p in zip(tags,ps):
    assert (s-6)%p
    pairs.append(next((u,v) for u in range(1,p) for v in range(p)
                      if (u*u+v*v+6-s)%p == 0))
x,_ = crt([u for u,v in pairs])
y,_ = crt([v for u,v in pairs])
X = 10**24
lo = (isqrt(X-y*y-6)-x)//B+1
hi = (isqrt(2*X-y*y-6)-x)//B
for j in range(lo,hi+1):
    u = x+B*j
    n = u*u+y*y+6
    if dead(n):
        assert n%216 == 71 and X < n <= 2*X
        print(lo,hi,u,y,n)
        break
else:
    raise AssertionError("no witness")
