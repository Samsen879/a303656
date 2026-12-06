from collections import Counter, defaultdict
from fractions import Fraction as F
from math import isqrt

X, hi, q, t = F(65537, 2), 65537, 7560, F(180)
R = isqrt(hi)
K = Counter(a*a+b*b for a in range(-R,R+1)
            for b in range(-R,R+1) if a*a+b*b <= hi)

def powers(a):
    out, v = [], 1
    while v <= hi:
        out.append(v)
        v *= a
    return out

tags = [a+b for a in powers(3) for b in powers(5) if a+b <= hi]
for r in (71,179):
    cells = defaultdict(list)
    for n in range(r+216*((X-r)//216+1),hi+1,216):
        cells[n%q].append(sum(K[n-s] for s in tags))
    N = sum(map(len,cells.values()))
    D = W = soft = linear = F(0)
    clipped = high_up = 0
    for row in cells.values():
        h = F(sum(row),len(row))
        a = max(0,t-h)
        soft += len(row)*(a/t)**2
        for v in row:
            d = v-h
            lo, up = max(0,-d), max(0,d)
            D += d*d
            linear += 2*a*d/t**2
            if h < t:
                c = min(up,a)
                z = lo*lo+c*c+2*a*(up-c)
                clipped += up>a
            else:
                z = (t/h)**2*lo**2
                high_up += up>0
            W += z
            assert z/t**2+(a/t)**2-2*a*d/t**2 >= int(v==0)
    assert linear == 0 and W < D
    print(r,N,len(tags),len(cells),clipped,high_up,
          (W/D)*10**6//1,(D/t**2+soft)*10**6//N,
          (W/t**2+soft)*10**6//N)
