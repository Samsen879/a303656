from collections import Counter
from fractions import Fraction as F
from math import isqrt

def cycle(a,m):
    x,out = a % m,[1]
    while x != 1:
        out.append(x)
        x = x*a % m
    return out

def collision(m):
    c = Counter((3*x+5*y)%m for x in cycle(9,m) for y in cycle(25,m))
    return F(sum(n*n for n in c.values()),sum(c.values())**2)

r,s = collision(7),collision(49)
print(r,s,F(48,343)*(1-r)+(r-s)/49)
for h in range(49):
    def profile(u):
        return F(8,7) if u%7 else F(int(u%49==0))
    bad = sum(profile(u) for u in range(49)
              if (u+h)%7==0 and (u+h)%49)/49
    assert bad == (F(48,343) if h%7 else F(1,49) if h else 0)

for X,s,t,a in ((432*1024,152,3368,220),(432*4096,3152,2130272,4)):
    assert s%16 == t%16 and (a-t)%16 == 4
    lo,hi = max(0,(X-t)//4),(2*X-t)//4
    h,r = (t-s)//4,((a-t)//4)%108
    b = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            b[i*i+j*j] = 1
    total=blocked=hits=0
    for p in range(5,hi+1,4):
        if not X < p**4 <= X**3 or any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        k = lo//p+1
        k += (r*pow(p,-1,108)-k)%108
        for k in range(k,hi//p+1,108):
            if not b[k]:
                continue
            w = p*k+h
            bad = w%7==0 and w%49!=0
            assert not bad or not b[w]
            total += 1
            blocked += bad
            hits += b[w]
    print(X,(lo,hi),total,blocked,hits)
