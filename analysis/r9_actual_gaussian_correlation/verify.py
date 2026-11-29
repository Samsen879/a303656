from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

def cycle(a,q):
    seen,x={},1%q
    while x not in seen:
        seen[x]=len(seen)
        x=a*x%q
    return tuple(seen)[seen[x]:]

def rho(a,b,q):
    c=Counter((x+y)%q for x,y in product(cycle(a,q),cycle(b,q)))
    return F(sum(v*v for v in c.values()),sum(c.values())**2)

def r(n):
    if n<0:
        return 0
    count=0
    for x in range(-isqrt(n),isqrt(n)+1):
        y=n-x*x
        if isqrt(y)**2==y:
            count+=1 if y==0 else 2
    return count

def window(X,t,s):
    def pref(Y):
        return sum(r(j)*r(j+t-s) for j in range(1,Y+1))
    v=pref(2*X-t)-pref(X-t)+(X<t<=2*X)*r(t-s)
    assert v==sum(r(n-s)*r(n-t) for n in range(X+1,2*X+1))
    return v

assert [r(n) for n in range(6)]==[1,4,4,0,4,8]
assert 3+25==27+1
assert window(15,28,2)==window(14,28,2)==8
assert window(15,28,28)==33
assert window(26,50,14)==36
for a,b,p,expected in [(3,5,3,11.043862848),(7,13,7,12.850736605)]:
    assert rho(a,b,8*p)==F(1,4) and rho(a,b,8)*rho(a,b,p)==F(1,8)
    partial=sum((4 if q%2 else 24)*rho(a,b,q)/q for q in range(1,513) if q%2 or q%4==0)
    assert abs(float(partial)-expected)<1e-8
    print(a,b,float(partial))
