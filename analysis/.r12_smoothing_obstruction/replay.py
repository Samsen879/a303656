from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

X = 10
def powers(a):
    v = 1
    while v <= 2*X:
        yield v
        v *= a

L = Counter(a+b for a,b in product(powers(3),powers(5)) if a+b<=2*X)
z = range(-isqrt(2*X),isqrt(2*X)+1)
r = Counter(a*a+b*b for a,b in product(z,repeat=2) if a*a+b*b<=2*X)
W = range(X+1,2*X+1)
G = [sum(m*r[n-s] for s,m in L.items()) for n in W]
raw = sum(g*g for g in G)
diag = sum(m*m*sum(r[n-s]**2 for n in W) for s,m in L.items())

def c(h):
    return sum(F(4 if d%2 else 24,d)
               for d in range(1,h+1) if h%d==0 and d%4!=2)

def E(Y,h):
    return sum(r[j]*r[j+h] for j in range(1,Y+1))-c(h)*Y

main = error = F(0)
for s,ms in L.items():
    for t,mt in L.items():
        if s>=t:
            continue
        h = t-s
        lo,hi = max(X-t,0),2*X-t
        origin = r[h] if X<t else 0
        main += 2*ms*mt*(c(h)*(hi-lo)+origin)
        error += 2*ms*mt*(E(hi,h)-E(lo,h))

smooth = sum(F((a+b)**2,2) for a,b in zip(G[::2],G[1::2]))
assert raw==diag+main+error
assert raw-smooth==sum(F((a-b)**2,2)
                       for a,b in zip(G[::2],G[1::2]))>0
assert (raw,diag,main,error)==(3505,1137,F(29744,15),F(5776,15))
print("actual G:",G)
print("raw, diagonal, main, signed endpoint residual:",raw,diag,main,error)
print("two-point smoothing, lost square mass:",smooth,raw-smooth)
