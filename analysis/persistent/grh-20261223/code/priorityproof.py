"""Here: python3 -I -B -S code/priorityproof.py"""
from fractions import Fraction as F
from itertools import product
from random import Random
def loss(y,x):return x*x-max(0,x-y)**2
def prices(y,x):
    z=0
    out=[]
    for t in x:
        out.append(loss(y,z+t)-loss(y,z))
        z+=t
    return out
def verify():
    rng=Random(490451)
    cases=tests=0
    for n in range(1,9):
        for rep in range(250):
            y=rng.randrange(25)
            v=[rng.randrange(25) for _ in range(n)]
            e=prices(y,v)
            y1=y+rng.randrange(25);v1=[x+rng.randrange(25) for x in v]
            f=prices(y1,v1)
            assert all(0<=x<=z for x,z in zip(e,f))
            assert sum(f)<=sum(v1)*min(sum(v1),2*y1)
            for keep in product((0,1),repeat=n):
                x=sum(t*r for t,r in zip(v,keep))
                assert loss(y,x)<=sum(t*r for t,r in zip(e,keep))
                tests+=1
            cases+=1
    print('threshold comparisons and masks',cases,tests,'PASS')
    vals=[F(x,100) for x in range(0,101,5)]
    t=0
    for a,b in product(vals,repeat=2):
        price=[prices(17,z) for z in ((6,6),(6,0),(0,6))]
        for r in price:
            if a>b:r=r[::-1]
            x,y=sorted((a,b))
            p=r[0]*x+r[1]*y
            assert p==sum(r)*x+(y-x)*r[1]
            t+=1
    print('ordered mixtures',t,'PASS')
if __name__=='__main__':verify()
