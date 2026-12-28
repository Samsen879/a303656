"""Here: python3 -I -B -S code/unittrace.py | cmp - code/receipts/unittrace.txt"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import ceil,prod,lcm
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from singletrace import weights,costs,tr,fk
def constants():
    s=64;j=1000<<s;v=j//2
    assert 10000*(s+10)<F(1,1000)*j
    assert F(501,395)<sum((F(238,1000)**i/prod(range(1,i+1)) for i in range(7)),F())
    assert F(501,395)<sum((F(2379,10000)**i/prod(range(1,i+1)) for i in range(7)),F())
    assert F(10000,4999)/(1-F(2*1000,395*v))<F(2001,1000)
    assert F(2379,10000)*(1+F(1,j**5))+F(10,v)<F(238,1000)
    assert F(1,2)*(1-F(1,v))*(F(1,2)-F(80,j**8))>F(24999,100000)
    assert (F(499,1000)+F(300, v)+F(2002,1000)*F(238,1000)*(1+F(1,v)))/4<F(2449,10000)
    assert F(24999-24490,100000)/(1+F(1,v))**2>F(1,300)
    assert F(1,300)-F(100, v)*(1+16*(s+10))-F(1,10**5)>F(1,500)
    assert 1000*(s+10)<j
    assert F(1000,605)+F(1,100000)<F(827,500)
    assert F(827,500)*F(1001,1000)<F(166,100)
    assert 2*603-3*395==21 and 603+395-2*605==-212
    assert 2*603>3*395
    print('constants s=64 PASS')
def sample(j,used):
    X=1<<j
    q0=1
    while q0**200<=X**121:q0+=1
    first={}
    for p in fk.inert_primes(X+1,2*X):
        if p%12!=7:continue
        M=p//2
        r=max(fk.factorize(M))
        if r<q0 or r in used or r in first:continue
        h,g=fk.periods(p)
        if h%r or g%r or lcm(h,g)//r<=7:continue
        first[r]=(p,h,g)
        if len(first)>=120:break
    assert len(first)>15
    old=[];new=[]
    for r,(p,h,g) in first.items():
        n=(p-1)//r;a=1+n*(-pow(n,-1,r)%r)
        x=pow(9,a,p);y=pow(25,a,p)
        i=fk.order(x,p);k=fk.order(y,p)
        assert (i*r,k*r)==(h,g) and pow(pow(3,a,p),lcm(i,k),p)==p-1
        assert pow(x,r,p)==pow(9,r,p) and pow(y,r,p)==pow(25,r,p)
        assert fk.top_prime(p)==r
        old.append(weights(h,g));new.append(weights(i,k))
        used[r]=(p,a)
    a=costs(old);b=costs(new);n=len(old)
    z=max(lcm(i,k) for i,k,*_ in new)
    tops=len(set(ell for _,_,ell,*_ in new))
    assert a<=sum(F(4,3)*t[-1]/t[2]**2 for t in old)
    assert b>=F(n*n,z*z*tops)
    print('sample',j,'cut',q0,'used',n,'D max',z,'tops',tops,'T x1e12 up',ceil(a*10**12),ceil(b*10**12))
def trace(data):
    # All subsets: a contributing set must be a subset of the support
    # of p^t-1 at the smallest selected prime in it.
    tests=checks=0;peak=F();exact=0
    for t in range(1,17):
        todo=set()
        for r,(p,a) in data.items():
            rs=sorted(l for l in data if l>r and pow(p,t,l)==1)
            assert ((1+len(rs))*500<827*t)
            for j in range(len(rs)+1):
                todo.update((r,)+b for b in combinations(rs,j))
        for u,v in ((1,0),(0,1),(1,1),(1,-1),(2,3)):
            delta={}
            for r,(p,a) in data.items():
                x=pow(9,u,p)*pow(25,v,p)%p
                z=abs(tr(p,x,r,t)-tr(p,pow(x,a,p),r,t))
                assert z in (F(),F(r,r-1))
                if (u,v,t)==(1,0,1):assert z==F(r,r-1);exact+=1
                delta[r]=z
                tests+=1
            for A in todo:
                y=sum((delta[r] for r in A if all(pow(data[r][0],t,l)==1 for l in A)),F())
                if t==1:assert len(A)==1 and y<=F(min(data),min(data)-1)
                assert y<F(827,500)*t*F(min(data),min(data)-1)
                peak=max(peak,y/t)
                checks+=1
    print('primes',len(data),'least',min(data),'local',tests,'sets',checks,'sharp',exact,'peak/t',peak)
if __name__=='__main__':
    constants()
    data={}
    for j in (14,16,18,20,22):sample(j,data)
    trace(data)
