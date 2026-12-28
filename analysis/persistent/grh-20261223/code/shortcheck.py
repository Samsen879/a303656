"""Here: python3 -I -B -S code/shortcheck.py
Independent check of C-strips and scalar constants, reusing certified length tables.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shortedge import G,S,mass,out,scalar,row,price,pw,table
from gapcost import holes
from collections import Counter
limit=F('1.4111')
def constants():
    T=2**32;D=F('2.00005')
    a=F('.499995');b=F('.99998')
    assert (4-2*b)*(a-F(1,T))>b*b
    assert a*(2+F(1,2**16))<=1
    assert 2+a/T<D and (b-F(1,T))*D>2+a/T
    assert (D**9)*8**8<((limit-F(1,10**7))*9)**9
    assert F(1,2**49)+F(20,2**30)<F(1,10**7)
    assert 2**(192*9)<2**(223*8)
    assert pw(1,6)*pw(-121,8)*pw(-223,6)<F(1,2**51)
    assert D*pw(-51,6)<F(1,100)
    assert pw(1,2)*pw(1,120)*pw(-1,9)<limit
    assert (64*15)**10*20**5<2**121
    Q=1+F(1,2**220)
    assert Q*F(2221,1000)<F('6.02')*F('.3691')
    assert Q*(F('.35056')+F(1,2**220))<F('.95')*F('.3691')
    assert F(264,18)>=F(121,8)-F(1,2)
    print('scalar constants PASS',limit)
def budget(J,g=1000):
    assert J in (226,236,246,256)
    G0={226:1692,236:421,246:73,256:5}[J]
    return G0+ceil(10**8*5*limit*pw(10-J,9)*g/(1-pw(-1,10)))
@lru_cache(None)
def whole(j,l,h,u):
    # Enclose 2^(positive or negative rational) from below, with an integer proof.
    def lo(a):
        n=1<<max(a+120*G,0)
        v=0
        for k in reversed(range(220)):
            w=v+(1<<k)
            if w**G<=n:v=w
        assert v**G<=n<(v+1)**G and -120*G<a<100*G
        return F(v,S)
    p=r=F(0)
    w=F(515,1000)/lo(l)
    sc=F('6.02')*(F(121,10)+F(u)+F(3*h,G))*F('.693148')/lo(j*G//2-u*G-3*h)
    for i in range(100):
        raw=F(8*(j*G-l-2*u*G),G)
        h1=min(8*u,ceil(raw/(i-1))) if i>1 else 8*u
        if h1<=46:break
        t=max(0,u-ceil(F(h1,8)))
        A,B,L,R,M=table()[h1]
        x=A[t]-L[u];y=B[t]-R[u];m=M[u]
        if i>=2 and h1*i>ceil(raw)+8:
            for k,z,v in holes(h1,i,ceil(raw),u):
                x-=z;y-=v;m-=(z+v)>>(k+1)
        assert min(x,y,m)>=0
        a=min(F(269,1000),F(m,S))*sc
        f=2 if i==0 else 1<<i
        p+=f*(F(19*(x+y),20*S)+a)
        r+=f*(F(19*(x+2*y),40*S)+a)
    else:raise AssertionError('layer count')
    f,g=mass(l,h)
    return ceil((p*g+(f-g)*(r+(p-r)*w))*F(1845500*out,j*693147*S))
def verify():
    d={}
    used=Counter();cells=0
    for j in range(224,266):
        l=j*20-1815;hmax=j*G//9-60
        v=total=0
        while l<hmax:
            h=min(hmax,l+15)
            a,u=row(j,l,h)
            b=whole(j,l,h,u)
            assert a>=b-1 and abs(a-b)<=4,(j,l,h,u,a,b)
            # lower bound 2^((l-hmax)/120) rounded down independently
            z=1<<(120*G+l-hmax)
            k=0
            for e in reversed(range(121)):
                if (k+(1<<e))**G<=z:k+=1<<e
            assert k**G<=z<(k+1)**G
            v+=ceil(F(S-k,S)*b)
            total+=b
            cells+=1;used[u]+=1;l=h
        d[j]=v
        a,b,_=scalar(j)
        assert abs(total-a)<10**9 and abs(v-b)<10**9
    print('C intervals',cells,'depths',*sorted(used.items()))
    for j in (226,236,246,256):
        g=ceil(F(sum(v for k,v in d.items() if k>=j)*10**8,out))
        h=budget(j)
        assert g=={226:1692,236:421,246:73,256:5}[j]
        assert h<price(j,1000)
        print('J',j,'supplement',g,'budget x1e8 old new gain',price(j,1000),h,price(j,1000)-h,flush=True)
def samples():
    n=0;hit=0
    for r in (1,4,16,31,55,85,111,156,202,232,320):
        for j in (224,226,236,246,256,264,300,320,768):
            # Normalize with safe positive algebraic comparisons at high integer powers.
            M=(1<<(j-1))+(1<<(j-2))+1
            c=(M**r).bit_length()//400
            C=1<<c
            for i in range(401):
                B=1<<(c+((j-1-c)*i)//400)
                if 10000*B**4<=M:continue
                P=min(B*B,M*C)
                w=B+(C*C if C**24>1<<(4*j-363) else 0)
                # Bound min(A, P/M + 2.00005 Z + 2) for P>=sqrt(M)/100
                k=limit*F(w)
                if M*F(P,B)**9>k**9:
                    hit+=1
                    assert M*(F(P,M)+2)**9<=(F(1,10**7)*w)**9
                    assert F('2.00005')**9*P**6<=((limit-F(1,10**7))*w)**9*M*M
                n+=1
    print('tested real-parameter envelope by integer powers',n,hit,'PASS')
if __name__=='__main__':
    constants();samples();verify()
