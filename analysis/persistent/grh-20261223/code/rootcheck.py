"""Here: python3 -I -B -S code/rootcheck.py | cmp - code/receipts/rootcheck.txt
Small initial block. Integer units for both actions and random activation.
"""
from pathlib import Path
from random import Random
from itertools import product
from collections import Counter
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fibregraph import worst,actions
from three import terms,bound

def reward(a,h):
    # x=a/216, w=2, sigma=1/2, h in units of 1/24.
    z=2*a
    return 2*(z*z if z<=216 else 432*z-216**2)-max(0,9*h-z)**2

def trial(rng,j,ratios,count):
    O=list(product(range(9),repeat=2))
    B=set()
    for p in (7,19):
        z=0 if (p==7 and j==0 or p==19 and j==1) else rng.randrange(1,p)
        B.update((x,y) for x,y in O if (3*9**x+25**y)%p==z)
    n=len(B)
    K=[0 if z in B else 1 for z in O] if 4*n<=81 else [4*n-81 if z in B else 4*n for z in O]
    t=sum(K)
    h=ratios[j]
    # Two local zero tests, two graphs needing the future input u,
    # one artificial activation, and one other root-only test.
    data=[(7,2,1,'zero'),(5,2,0,'zero'),(7,1,1,'graph'),
          (7,2,1,'graph'),(7,2,0,'art'),(5,1,0,'other')]
    nrows=len(data);U=range(5)
    A=[rng.randrange(1,11) for i in data] # nominal weights over 24
    coef=[];hit=[]
    for i,(q,d,b,kind) in enumerate(data):
        v=rng.randrange(9);w=rng.randrange(2)
        m=rng.randrange(1,d+1)
        if kind=='zero':
            a=[[int(((x-v*(2*y)) if not w else (2*y-v*x))%(3**m)==0)*9//3**(d-m)]*5
               for k,y in O for x in (2*k+1,)]
        elif kind=='art':
            a=[[9//3**d]*5 for z in O]
        else:
            a=[]
            for z in O:
                f=lambda:rng.randrange(2,10) if rng.randrange(3**d)==0 else 0
                a.append([f() for u in U] if b else [f()]*5)
        p=F(sum(v*sum(a[l]) for l,v in enumerate(K)),t*45)
        s=F(4,3)*h/3**d
        if p>s:
            assert kind in ('graph','other')
            a=[[int(z*s/p) for z in row] for row in a]
        p=F(sum(v*sum(a[l]) for l,v in enumerate(K)),t*45)
        assert 0<=p<=s
        count['marginals']+=1
        coef.append(a)
        if kind=='graph':
            out=[[rng.randrange(5) for u in U] for z in O]
            hit.append([[sum(1<<y for y in U if y==r) for r in row] for row in out])
        elif b:
            # Local rule not necessarily a graph of u.
            v=v%5
            hit.append([[sum(1<<y for y in U if ((u-v*y) if w else (y-v*u))%5==0) for u in U] for z in O])
        else:hit.append([[31]*5 for z in O])
    # Direct maximisation in the second block against real values.
    values=[]
    for l,z in enumerate(O):
        due=sum(A[i]*coef[i][l][0] for i,(q,*_) in enumerate(data) if q==5)
        assert all(len(set(coef[i][l]))==1 for i,(q,d,b,k) in enumerate(data) if not b)
        last=[]
        for u,y in product(U,repeat=2):
            a=sum(A[i]*coef[i][l][u] for i,(q,*_) in enumerate(data) if q==7 and hit[i][l][u]>>y&1)
            last.append(reward(a,0))
        values.append(max(score+375*reward(due,g) for g,score in worst(last,25)))
        count['histories']+=1
    true=F(sum(x*y for x,y in zip(values,K)),t)
    # Nested 5 price of the depth 1 and depth <=2 sets at the root.
    def W(x):
        v=[0]*5
        due=0
        for i,(q,d,b,_) in enumerate(data):
            if d>x:continue
            if q==5:due+=9*A[i]
            else:
                for u in range(1 if b else 5):v[u]+=9*A[i]
        v=[reward(z,0) for z in v]
        return max(375*(reward(due,g)+min(v))+(75//s)*r*(sum(v)-5*min(v)) for r,s,g in actions)
    a,b=W(1),W(2)
    upper=F(4,3)*h*(F(a,3)+F(b-a,9))
    assert 0<=true<=upper
    count['strict']+=true<upper
    count['tables']+=1

if __name__=='__main__':
    rng=Random(673)
    ratios=bound(terms(),F(48,10000))[1:]
    for j in range(3):
        C=Counter()
        for i in range(100):trial(rng,j,ratios,C)
        print(j+1,*sorted(C.items()))
