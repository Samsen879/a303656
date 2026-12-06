from collections import Counter
from fractions import Fraction as F
from math import isqrt

X, hi, q = F(65537, 2), 65537, 1512
R = isqrt(hi)
norm = Counter(a*a+b*b for a in range(-R,R+1)
               for b in range(-R,R+1) if a*a+b*b <= hi)
tags = [3**c+5**d for c in range(11) for d in range(8)
        if 3**c+5**d <= hi]

def orbit(a, m):
    seen, t = {}, 1
    while t not in seen:
        seen[t] = len(seen)
        t = t*a % m
    return list(seen)[seen[t]:]

sq = Counter(x*x % q for x in range(q))
K = Counter()
for a in sq:
    for b in sq:
        K[(a+b) % q] += sq[a]*sq[b]
L = Counter((a+b) % q for a in orbit(3,q) for b in orbit(5,q))

def optimal(rows):
    # 返回这个区域允许的零目标数上界，权重尚未除以全格点数。
    rows = sorted(rows, key=lambda row: row[1])
    D = sum(S-n*m*m for n,m,S in rows)
    if not D:
        return F(0)
    U = S = F(0)
    for i,(n,m,_) in enumerate(rows):
        U += n*m
        S += n*m*m
        t = (D+S)/U
        if i+1 == len(rows) or t <= rows[i+1][1]:
            return sum(n*max(0,1-m/t) for n,m,_ in rows)

for r in (71,179):
    H = {t%7:F(sum(z*K[(t-s)%q] for s,z in L.items()),
                q*sum(L.values())) for t in (r+216*i for i in range(7))}
    low = [j for j in range(7) if H[j] <= F(5,6)]
    high = [j for j in range(7) if j not in low]
    B = [[] for _ in range(7)]
    for n in range(r+216*((X-r)//216+1), hi+1, 216):
        B[n%7].append(sum(norm[n-s] for s in tags))
    T = [(len(b),F(sum(b),len(b)),sum(v*v for v in b)) for b in B]
    N = sum(map(len,B))
    pooled = optimal(T)/N
    local = sum(optimal([T[j] for j in J]) for J in (low,high))/N
    fine = sum(optimal([row]) for row in T)/N
    assert fine <= local < pooled
    assert min(map(min,B)) > 0
    n,m,S = T[0]
    y = F(S,n)/m
    z = 1-m/y
    assert 0 in high and z > 0
    assert (1-z)*y == m and (1-z)*y*y == F(S,n)
    print(r,N,len(tags),low,[x*10**9//1 for x in (pooled,local,fine)],
          sum(v<=160 for j in high for v in B[j]),z)
