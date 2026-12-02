from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import prod
import numpy as np

P=(7,11,19,23,31,43,67,71,127,271)
A=(7,11,19,31)
r=71
b=F(730590323972772871,3220063*10**15)
G=Counter((x*x+y*y)%216 for x in range(216) for y in range(216))

def cycle(a,q):
    s,x={},1%q
    while x not in s:
        s[x]=len(s)
        x=x*a%q
    return tuple(s)[s[x]:]

def data(B):
    q=216*prod(B)
    x,y=cycle(3,q),cycle(5,q)
    W=Counter()
    for a in x:
        for b0 in y:
            h=(a+b0)%q
            W[h%(q//216)]+=G[(r-h)%216]
    return W,216*len(x)*len(y)

def tensor(B):
    d=prod(B)
    W,n=data(B)
    assert n*prod(p+1 for p in B)<2**63
    assert sum(p*d for p in B)<2**63
    z=np.zeros(d,dtype=np.int64)
    for x,v in W.items():
        z[x]=v
    ij=np.ogrid[tuple(slice(0,p) for p in B)]
    key=sum(a*((d//p)*pow(d//p,-1,p)%d) for a,p in zip(ij,B))%d
    return z[key],n

def convolve(z,B):
    for j,p in enumerate(B):
        z=(p+1)*z.sum(axis=j,keepdims=True)-p*z
    return z

def cost(h):
    h=sorted(h)
    n=len(h)
    S=T=F(0)
    for j,v in enumerate(h,1):
        S+=v
        T+=v*v
        if j>n*b:
            k=S/(j-n*b)
            if j==n or k<=h[j]:
                assert k>v
                return (k*S-T)/n,j
    raise AssertionError

z,n=tensor(A)
h=[F(int(x),n*prod(A)) for x in convolve(z,A).ravel()]
g=h[:]
B=tuple(p for p in P if p not in A)
for p in B:
    z,n=tensor((*A,p))
    peak=convolve(z,A).max(axis=-1).ravel()
    g=[x-F(p*int(y),(p+1)*n*prod(A)) for x,y in zip(g,peak)]
K=prod(F(p+1,p) for p in B)
g=[max(0,x*K) for x in g]
lo,j=cost(g)
hi,k=cost(h)
assert min(g)==F(1675282188085130952704,2671781958014170149225)
assert (j,k)==(648,666)
assert F(97494,10**9)<lo<hi<F(111675,10**9)

def collision(W,d):
    hist=Counter()
    for x,n in W.items():
        hist[x%d]+=n
    return sum(n*n for n in hist.values())

def increment(p,B,e=1):
    W,n=data((*B,p**e))
    out=F(0)
    for k in range(len(B)+1):
        for J in combinations(B,k):
            d=prod(J)
            w=prod(F(1,q) if q in J else 1-F(1,q*q) for q in B)
            out+=w*(p*collision(W,d*p**e)-collision(W,d*p**(e-1)))
    return out/(p**(e+1)*n*n)

parts=[increment(p,(7,11))
       for p in (47,59,79,103,151,163,191,199,211,251)]
square=increment(7,(43,),2)
assert square==F(1819,3687943203)
D0=sum(parts)+square
assert F(15866,10**9)<D0<F(15867,10**9)
assert D0+F(81628,10**9)<lo
print('cost interval',float(lo),float(hi),j,k)
print('local finite energy',float(D0),'with 7^2/7 increment',square)
print('sufficient residual upper',float(lo-D0))

from functools import cache
@cache
def primitive(d):
    t=Counter((x+y)%d for x in cycle(3,d) for y in cycle(5,d))
    return F(d*sum(k*k for k in t.values()),sum(t.values())**2)-sum(
        primitive(j) for j in range(1,d) if d%j==0)

e83=sum(F(4 if d%4 == 0 else 1,(d*83)**2)*primitive(d*83)
        for d in range(1,217) if 216%d==0 and d%4!=2)
assert e83==F(6517,11395122456) and 216*e83>hi
print('scalar transfer charge for 83',float(216*e83))

