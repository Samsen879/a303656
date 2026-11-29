from collections import Counter
from fractions import Fraction as F
from math import lcm, isqrt

def local(h,p):
    if h%p:
        return F(1)
    return F(p*p-(p if h%(p*p) else p-1),p*p-2*(p-1))

def powers(p,limit):
    a = 1
    while a <= limit:
        yield a
        a *= p

X,Q = 10000,9*49
labels = [a+b for a in powers(3,2*X) for b in powers(5,2*X)
          if a+b<=2*X]
counts = Counter(labels)
r = Counter(a-b for a in labels for b in labels if a>=b)
N,H = len(labels),(len(labels)**2-r[0])//2
assert r[0]==sum(m*m for m in counts.values()) and counts[28]==2
assert sum(r[h] for h in r if h>0)==H

def loss(h):
    return local(h,3)*local(h,7)

hist = Counter(a%Q for a in labels)
for j in (1,2):
    moment = sum(n*loss(h)**j for h,n in r.items() if h>0)/H
    residues = sum(m*n*loss(u-v)**j
                   for u,m in hist.items() for v,n in hist.items())
    assert moment==(residues-r[0]*loss(0)**j)/(2*H)
    print(N,len(counts),r[0],H,j,moment)

def cycle(a):
    seen,x = {},1
    while x not in seen:
        seen[x] = len(seen)
        x = x*a%Q
    return list(seen)[seen[x]:]

a,b = cycle(3),cycle(5)
nu = Counter((u+v)%Q for u in a for v in b)
diff = Counter()
for u,m in nu.items():
    for v,n in nu.items():
        diff[(u-v)%Q] += m*n

def avg(f):
    return sum(n*f(h) for h,n in diff.items())/(len(a)*len(b))**2

print(len(a),len(b),avg(loss),
      avg(loss)-avg(lambda h:local(h,3))*avg(lambda h:local(h,7)))

ps = [p for p in range(7,48) if p%4==3
      and all(p%d for d in range(2,isqrt(p)+1))]
c = lcm(*(p-1 for p in ps))
part = F(1)
for p in ps:
    hp = pow(3,c,p*p)-1
    assert hp%p==0
    part *= local(hp,p)
print(c,len(ps),part)

