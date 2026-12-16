# Replay: python3 -I -B -S code/mahler_contact.py
from fractions import Fraction as F
from math import comb,isqrt,factorial
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from odd_contact import remainder,v2
def valuation(x):
    if not x:return 10**9
    a,b=x.numerator,x.denominator
    return (a&-a).bit_length()-(b&-b).bit_length()
def mul(a,b,N):
    c=[0]*(min(N,len(a)+len(b)-2)+1)
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b[:N+1-i]):
                if v:c[i+j]+=u*v
    return c
def params(W,k):
    def idx(t):return max((w+i*(t-1),i) for i,w in W.items())[1]
    i=idx(k)
    D=[i-idx(k-128*2**((t+1)//2)) for t in range(40)]
    assert D[-1]==i-min(W)
    K=sum(F(d,2**t) for t,d in enumerate(D))+F(D[-1],2**39)+1
    h=[2*d+1+isqrt((K.numerator**2*2**t-1)//K.denominator**2) for t,d in enumerate(D[:k+1])]
    assert all(x<=y for x,y in zip(h,h[1:]))
    return i,K,h
def demo(W,k,c):
    i,K,h=params(W,k)
    B=2**k; A=[1]
    for t,z in enumerate(h):
        b=2**(k-t); f=[2]+[comb(b,j) for j in range(1,b+1)]
        for _ in range(z):A=mul(A,f,len(A)+b)
    delta=len(A)-1
    assert delta<=6*B*K
    N=B-1+delta+i
    L=[F((-1)**j,j+1) for j in range(N+1)]
    T=[F(1)]
    for j in range(1,N+1):T.append(-sum(L[q]*T[j-q] for q in range(1,j+1)))
    p=A
    for _ in range(i):p=mul(p,T,N)
    assert min(map(valuation,p))>=-N
    for q in range(max(W)+1):
        if q==i:
            assert [j for j,x in enumerate(p) if valuation(x)<=0]==[i+delta]
            assert valuation(p[i+delta])==0
        elif q in W:
            assert W[q]-min(map(valuation,p),default=10**9)<W[i]
            c['lower' if q<i else 'higher']+=1
        p=mul(p,[0]+L,N)
    c['Mahler']+=1
    c['sumN']+=N;c['maxN']=max(c['maxN'],N)

def local(m,r,J,c):
    u=1<<r
    A=[0]*(m*u+1)
    for l in range(m+1):A[l*u]=comb(m,l)*(-1)**(m-l)
    g=[1]
    for a in range(J):g=[y-(1+8*a)*z for y,z in zip([0]+g,g+[0])]
    R=remainder(A,g)
    assert not any(a%2 for a in R)
    W={0:-min(v2(z) for z in R)}
    for i in range(m,2*m+1):
        w=sum(comb(m,l)*(-1)**(m-l)*(l*u)**i for l in range(m+1))
        if w:W[i]=v2(factorial(i))-v2(w)
    ranges={}
    for k in range(r-3):
        i,K,h=params(W,k)
        if J>=5*m+16*(1<<k)*K:
            ranges[k]=(i,K)
    k=max(ranges)
    i,K=ranges[k];B=1<<k
    assert i==0 and W[i]>=-J*4
    for j in range(B):
        assert v2(sum(x*comb(n,j) for n,x in enumerate(R)))>-W[i]
        c['root_orders']+=1
    if k<r-4:assert J<=34*B*params(W,k+1)[1]
    else:assert J<=16*m*B
    c['centres']+=J;c['examples']+=1

def main():
    c=Counter()
    for ww in [(0,-1,-4,-8),(-20,-10,-7,-6,-4),(-2000,-300,-100,-8,-3,-9),
               (-100000,-900,-1800,-30,-5,-8),(-50000,-50000,-50000,-50000,-7,-8,-9)]:
        W=dict(enumerate(ww))
        for k in range(3):demo(W,k,c)
        m=len(W)
        S=F(0);last=-1
        for k in range(24):
            i,K,h=params(W,k)
            if last!=i:S+=K
            else:assert K<=prev
            last=i;prev=K
        assert S<=1027*m
    for m,r in ((1,8),(1,9),(2,8),(3,8)):
        for J in (128*m,129*m,m*2**r):
            local(m,r,J,c)
    print(dict(c))
if __name__=='__main__':main()
