from functools import cache
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

@cache
def cap13(c=1,d=3):
    def values(p,a,b):
        X=[pow(3,c+2*x,p) for x in range(a)]
        Y=[pow(5,d+18*y,p) for y in range(b)]
        H=defaultdict(Counter)
        for u,(y,v) in product(X,enumerate(Y)):
            H[(u+v)%p][y%13]+=1
        return H
    L=values(547,7,91)
    H=values(599,299,299)
    size=2093**2
    a=sorted(((sum(v.values())*(size//637),t) for t,v in L.items()),reverse=True)
    b=sorted(((sum(v.values())*49,t) for t,v in H.items()),reverse=True)
    u=0
    for x,i in a:
        if x+b[0][0]<=u:break
        for y,j in b:
            if x+y<=u:break
            u=max(u,x+y-sum(n*H[j][r] for r,n in L[i].items()))
    assert (u,a[0][0]+b[0][0])==(34819,34858)
    return F(u,size)
if __name__=='__main__': print(cap13())
