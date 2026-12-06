from functools import cache
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm

@cache
def q3(c=1,d=3):
    a,b=81,3
    U,V=19683,27
    def profile(p,u,v):
        X=[pow(3,c+2*x,p) for x in range(u)]
        Y=[pow(5,d+18*y,p) for y in range(v)]
        H=[Counter() for _ in range(p)]
        for x,s in enumerate(X):
            for y,t in enumerate(Y):
                H[(s+t)%p][(x%a)*b+y%b]+=1
        return H
    def masks(p):
        return {sum(1<<j for j in h) for h in profile(p,a,b)}
    base={x|y|z for x,y,z in product(*(masks(p) for p in (7,19,163)))}
    step=U*V//(a*b)
    M=max(h.bit_count() for h in base)
    P=[]
    for p,r,s in ((487,243,3),(1459,729,27),(39367,19683,27)):
        H=profile(p,r,s)
        top=sorted(((sum(v.values()),j) for j,v in enumerate(H)),reverse=True)
        P.append((H,top,U*V//(r*s)))
    caps=sum(top[0][0]*w for _,top,w in P)
    def extra(mask):
        v=0
        for H,top,w in P:
            under=0
            for n,j in top:
                if n<=under:break
                under=max(under,sum(n for k,n in H[j].items() if not (mask>>k)&1))
            v+=w*under
        return v
    best=M*step
    visits=0
    for bits,mask in sorted(((m.bit_count(),m) for m in base),reverse=True):
        if bits*step+caps<=best:
            break
        best=max(best,bits*step+extra(mask))
        visits+=1
    return (len(base),M,step,caps,visits,best),F(best,U*V)
if __name__=='__main__':print(q3())
