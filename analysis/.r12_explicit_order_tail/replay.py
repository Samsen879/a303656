from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

assert F(8,3)+F(5,96) < F(11,4)
assert F(11,4)**5 < 13**2 and F(11,4)**7 < 35**2

def cycle(a,q):
    seen = {}
    x = 1%q
    while x not in seen:
        seen[x] = len(seen)
        x = a*x%q
    return [v for v,j in seen.items() if j>=seen[x]]

def law(q):
    a,b = cycle(3,q),cycle(5,q)
    h = Counter((x+y)%q for x,y in product(a,b))
    return {x:F(n,len(a)*len(b)) for x,n in h.items()}

def norm2(q):
    h = Counter((a*a+b*b)%q for a,b in product(range(q),repeat=2))
    P = law(q)
    H = [sum(F(h[(x-y)%q],q)*p for y,p in P.items()) for x in range(q)]
    assert sum(H)==q
    return sum(x*x for x in H)/q

def order3(d):
    while d%3==0:
        d//=3
    if d==1:
        return 1
    x,j = 3%d,1
    while x!=1:
        x = x*3%d
        j+=1
    return j

E = {}
for d in (d for d in range(1,421) if 420%d==0):
    E[d] = d*sum(p*p for p in law(d).values())-sum(
        x for a,x in E.items() if d%a==0)
    assert 0<=E[d]<=F(d,order3(d))
missing = [d for d in E if 60%d]
def weight(d):
    return 1 if d%2 else 4 if d%4==0 else 0
gain = sum(F(weight(d),d*d)*E[d] for d in missing)
cap = 4*sum(F(1,d*order3(d)) for d in missing)
assert min(missing)>5 and 0<gain==norm2(420)-norm2(60)<=cap
print("Fourier 60 -> 420, increment and finite order cap:",gain,cap)

X = 10
def powers(a):
    x = 1
    while x<=2*X:
        yield x
        x*=a
labels = Counter(s+t for s,t in product(powers(3),powers(5)) if s+t<=2*X)
z = range(-isqrt(2*X),isqrt(2*X)+1)
r = Counter(x*x+y*y for x,y in product(z,repeat=2) if x*x+y*y<=2*X)
window = range(X+1,2*X+1)
raw = sum(sum(m*r[n-s] for s,m in labels.items())**2 for n in window)
diag = sum(m*m*sum(r[n-s]**2 for n in window) for s,m in labels.items())
def coef(h):
    return sum(F(4 if d%2 else 24,d)
               for d in range(1,h+1) if h%d==0 and d%4!=2)
main = sum(2*a*b*(coef(t-s)*(2*X-t-max(X-t,0))
                  +(r[t-s] if X<t<=2*X else 0))
           for s,a in labels.items() for t,b in labels.items() if s<t)
assert (raw,diag,main)==(3505,1137,F(29744,15))
print("real raw moment, diagonal, distinct main, remainder:",
      raw,diag,main,raw-diag-main)

X,q,d,a = 10000,7560,216,11
counts = Counter(n%q for n in range(X+1,2*X+1) if n%d==a)
N,m = sum(counts.values()),q//d
b = N%m
tv = sum(abs(F(counts[x],N)-F(1,m)) for x in range(a,q,d))/2
assert tv==F(b*(m-b),N*m)==F(132,805)
print("slice TV:",N,m,b,tv)
