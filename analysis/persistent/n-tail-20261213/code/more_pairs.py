#!/usr/bin/env python3
"""Here: python3 -I -B -S code/more_pairs.py"""
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from rms_window import lift,exp,log

def check(p,B,H,t,a,j,st):
    f=len(B)
    iv=[0]+[pow(x,-1,p) for x in range(1,p)]
    S={w for w in B if pow((t-w)%p,H,p)==pow(a,H,p)}
    v=Counter(x*y%p for x,y in product(S,repeat=2))
    M=sum(k**(j+1) for k in v.values())
    assert M*f**j>=len(S)**(2*j+2)
    classes=defaultdict(list)
    total=0;bad=0
    for d in B:
        U={x:(x+d*iv[x])%p for x in B}
        seq={x:{w for w in S if x*w%p in S and d*iv[x]*w%p in S} for x in B}
        for X in product(B,repeat=j):
            W=seq[1].intersection(*(seq[x] for x in X))
            if len({U[1],*(U[x] for x in X)})<j+1:
                bad+=len(W);continue
            x,y=X[:2]
            R=(U[1]-U[x])*iv[(U[1]-U[y])%p]%p
            trans=lambda z:R*(z-U[y])*iv[(z-U[x])%p]%p
            T=(0,1)+tuple(trans(U[z]) for z in X[2:])
            assert len(set(T))==j and R not in T
            C=tuple(pow(R-r,H,p) for r in T)
            D=Counter(trans((t*iv[w]+d*w*iv[t])%p) for w in W)
            assert max(D.values(),default=0)<=2
            assert all(tuple(pow(s-r,H,p) for r in T)==C for s in D)
            classes[T,C].append((d,x,y,D))
            total+=len(W)
    assert bad+total==M and bad<=j*(j+1)*f**(j+1)
    for (T,C),G in classes.items():
        n=Counter();cnt=Counter()
        L=sum(tuple(pow(x-t,H,p) for t in T)==C for x in range(p))
        for d,x,y,D in G:
            n.update(D);cnt[d,x,y]+=1
        m=len(G);V=sum(n.values())
        assert max(cnt.values())<=2**(j-2)
        assert V<=2*m*L
        assert V**2<=L*sum(i*i for i in n.values())
        assert (sum(i*i for i in n.values())-2**(j+3)*V)**3<=64**3*f*f*m**6
        st["active classes"]+=1
        st["positive"]+=V>0
        st["empty"]+=L==0
    st['good']+=total;st['bad']+=bad;st['examples']+=1
    return len(S)
def endpoint():
    # Maximal linear exponents, using exact rationals.
    A=2+F(1,10000);c=F(1,100)
    assert A*F(3,5)<=F(1201,1000)
    assert A*F(3,5)<F(4,3)-c
    assert 2*(A+F(49,100))<5-c
    assert 2*(A+F(80,100))-(1-c)<5-c
    assert A-2*F(51,100)<F(981,1000)
    assert A-3*F(49,100)<F(531,1000)
    assert F(1201,1000)*3+2*(A+F(51,100))<F(8625,1000)
    assert 5*A-3*F(49,100)<F(8531,1000)
    assert F(8625,1000)-3*(1-c)<6-c
    assert 4*(1000*96**3+33*256)<10**10
    assert 128*10**10+100<2*10**12
    assert 6*(29+log(2))<256 and log(10)<lift('2.31')
    assert F(8,9)+A/12-F(1,16)<1-c/30-F(1,1000)
    print('endpoints passed')
if __name__=='__main__':
    assert __debug__
    endpoint()
    for j in (3,4):
        st=Counter()
        for p,f,H in ((29,7,14),(73,8,24),(109,9,54),(101,10,50)):
            assert fk.is_prime(p) and (p-1)%H==0
            B={x for x in range(1,p) if pow(x,f,p)==1}
            for h in (p-1,H):
                for t in (1,2):
                    check(p,B,h,t,1,j,st)
        print('j',j,st)
