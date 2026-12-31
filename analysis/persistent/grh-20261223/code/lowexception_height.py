# Replay here: python3 -I -B -S code/lowexception_height.py
# Bounds the log-product of the primitive factors on the shorter axis.
from fractions import Fraction as F
from itertools import accumulate
from math import prod,isqrt
from pathlib import Path
P=[p for p in range(3,242,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
END=(7,13,31,61,97,149,199,241)
U=256
LO,HI=12,159
R=22
K=2000
def multiplier(i,j):
    return (2-int(i>0))*3170+(2-int(j>0))*4644+125
def bands(upper):
    def length(p):
        return (p**U).bit_length()-int(upper)
    bound=(HI+1)*U
    def pairs(p):
        n=0;y=1
        while n<bound:
            yield n,y
            y=(p-1 if not n else y*p)
            n+=length(p)
    T=[0]*bound
    for i,y in pairs(3):
        for j,z in pairs(5):
            if i+j>=bound:break
            T[i+j]+=y*z*multiplier(i,j)
    last=[0]*bound
    result={}
    for p in P[2:]:
        b=length(p)
        V=[0]*bound
        for i in range(b,bound):
            x=i-b
            V[i]=(p-1)*T[x]+p*V[x]
        T=[x+y for x,y in zip(T,V)]
        if p in END:
            S=list(accumulate(x-y for x,y in zip(T,last)))
            for a in range(LO,HI+1):
                result[p,a]=S[(a+1)*U-1 if upper else a*U]
            last=T
    return result
def verify(N):
    length=17
    cut=1<<length
    top=bytearray(cut)
    phi=list(range(cut))
    for p in range(3,cut,2):
        if phi[p]!=p:continue
        for i in range(p,cut,p+p):
            phi[i]-=phi[i]//p
            top[i]=min(p,255)
    rows={key:0 for key in N}
    hits=0
    for u in range((1<<LO)+1,cut,2):
        if top[u]>241:continue
        p=next(q for q in END if top[u]<=q)
        rows[p,u.bit_length()-1]+=multiplier(u%3==0,u%5==0)*phi[u]
        hits+=1
    assert all(0<rows[p,a]<=N[p,a] for p in END for a in range(LO,length))
    print("checks",hits,len(END)*(length-LO))
def knapsack(b):
    return max(F(4,3)**i*(1<<(j-1))
               for i in range(11) for j in range(1,43)
               if prod(P[:i])*prod(P[10:10+j])<1<<b)
def gate():
    d=[];Z=[]
    for line in Path("code/receipts/lowexception_tail.txt").read_text().splitlines():
        tag,*v=line.split()
        if tag!="tier":continue
        q,a,m,*v=map(int,v)
        assert q in P[10:] and len(v)==a-18 and v==sorted(v)
        d.append(a)
        Z.append([-5]*18+v+[999]*(256-a))
    assert len(Z)==42
    V=next(b for b in range(18,256) if min(z[b] for z in Z)>=255-b)
    print("gate",max(d),V,min(z[V] for z in Z))
    return max(d),V
def show():
    assert 3**1000<2**1585 and 5**1000<2**2322
    up=bands(True);down=bands(False)
    N={k:up[k]-down[k] for k in up}
    assert min(N.values())>0
    print("parameter",LO,HI,U,R,K,*END)
    verify(N)
    D,V=gate()
    I=[None]*6+[knapsack(n) for n in range(6,D+1)]
    cost=F(2*(HI+1-LO),1<<R)
    print("height",cost.numerator,cost.denominator)
    for a in range(LO,HI+1):
        ns=[N[p,a] for p in END]
        print("support",a,*ns)
        A=sum(ns)
        def level(x,k=None):
            failures=[b for b in range(a,V)
                       if 5*x*(1<<R)*(I[min(a+b+2,D)] if k is None else k)>K*max(41,b+1)*(1<<b)]
            return max(failures,default=a-1)+1
        print("limit",a,level(A),*(level(min(A,8*x)) for x in ns),
              *(level(A,1<<k) for k in (0,5,10,15)))
if __name__=="__main__":
    assert __debug__
    show()
