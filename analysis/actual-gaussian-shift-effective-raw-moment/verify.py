from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

eps,theta = F(1,256),F(7,64)
assert 1-F(1,16)+eps < F(31,32)
assert F(1,2)+theta+eps+F(3,16) < F(31,32)
assert 625*3**10*9 < 10**9
assert 5*(96+576+720+144)*16 < 10**6
assert 9*10**9+F(4,3)*4*3*10**9*10**6 < 2*10**16
assert 12*200*10*2*10**16*32+144 < 10**26

def gauss(n):
    R = isqrt(n)
    return Counter(a*a+b*b for a,b in product(range(-R,R+1),repeat=2))

def matrices(x,m,theta_group=False):
    total = 0
    R = isqrt(4*x)
    for A,B in product(range(-R,R+1),repeat=2):
        n = A*A+B*B
        if n>4*x:
            continue
        z = 4*m+n
        for C in range(-isqrt(z),isqrt(z)+1):
            D = isqrt(z-C*C)
            if C*C+D*D!=z:
                continue
            for d0 in ({D,-D} if D else {0}):
                if (C-A)%2 or (B-d0)%2:
                    continue
                a,b,c,d = (C-A)//2,(B+d0)//2,(B-d0)//2,(C+A)//2
                assert a*d-b*c==m
                if not theta_group or (a-d)%2==(b-c)%2==0:
                    total += 1
    return total

odds = []
for m in (1,3,5,9):
    H = gauss(64+m)
    value = sum(H[n]*H[n+m] for n in range(65))
    assert value==matrices(64,m,True)
    odds.append(value)
assert odds==[532,688,600,708]

evens = []
for m in (1,2,3,4,6):
    R = isqrt(4*(64+m))
    H = Counter((a*a+b*b,(a%2,b%2))
                for a,b in product(range(-R,R+1),repeat=2))
    value = sum(H[n,p]*H[n+4*m,p] for n in range(257)
                for p in product(range(2),repeat=2))
    assert value==matrices(64,m)
    evens.append(value)
assert evens==[1540,2300,2000,2796,3184]

X = 128
labels = Counter(3**c+5**d for c,d in product(range(6),range(4))
                 if 3**c+5**d<=2*X)
H = gauss(2*X)
window = range(X+1,2*X+1)
raw = sum(sum(w*H[n-s] for s,w in labels.items())**2 for n in window)
diag = sum(w*w*sum(H[n-s]**2 for n in window) for s,w in labels.items())

def prefix(y,h):
    return sum(H[j]*H[j+h] for j in range(y+1))

off = sum(2*w*v*(prefix(2*X-t,t-s)-prefix(X-t,t-s))
          for s,w in labels.items() for t,v in labels.items() if s<t)
assert (sum(labels.values()),raw,diag,off)==(22,522741,85317,437424)
assert raw==diag+off
print("odd",odds,"even",evens)
print("native raw",22,raw,diag,off)
