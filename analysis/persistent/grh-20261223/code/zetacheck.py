"""Here: python3 -I -B -S code/zetacheck.py after code/zetar.py"""
import sys
from pathlib import Path
from math import gcd,lcm,floor,ceil,factorial
from collections import Counter
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from zetar import fk,root,fac,phi,q,read
def mu(k):
    a=fac(k)
    return 0 if max(a.values(),default=0)>1 else (-1)**len(a)
def mobius():
    cnt=0
    for n in range(1,403):
        v=sum(mu(k) for k in range(1,n+1,2) if n%k==0)
        assert v==(n&(n-1)==0)
        cnt+=1
    print('odd inversion',cnt)
def group(m,u,v):
    # L, z on the last coordinate. Recursion on cyclic subgroups.
    G=[(a,b,j,t) for a in range(u) for b in range(v)
                 for j in range(1,m) if gcd(j,m)==1 for t in (0,1)]
    e=(0,0,1,0);z=(0,0,1,1)
    def mul(x,y):
        a,b,j,t=x;c,d,k,s=y
        return ((a+c*j)%u,(b+d*j)%v,j*k%m,t^s)
    assert len(G)==2*phi(m)*u*v
    cyc={}
    for x in G:
        R=[e]
        while (t:=mul(R[-1],x))!=e:
            assert t not in R
            R.append(t)
        cyc[x]=R
    def f(x,k):
        R=cyc[x]
        return int(R[k%len(R)]==z)
    H=sorted({frozenset(r) for r in cyc.values()},key=len,reverse=True)
    gen={frozenset(r):x for x,r in cyc.items()}
    inv={x:r[-1] for x,r in cyc.items()}
    for x in G:
        assert mul(z,x)==mul(x,z)
        assert not f(x,2)
    # Verify the conjugation permutation on generators, then average over G.
    C=[{h:frozenset(mul(mul(x,g),inv[x]) for g in h) for h in H} for x in G]
    for c in C:assert set(c.values())==set(H)
    count=0
    for k in range(1,21):
        A={}
        for h in H:A[h]=f(gen[h],k)-sum(a for t,a in A.items() if t>h)
        for c in C:
            assert all(A[h]==A[t] for h,t in c.items())
        for g in G:
            assert sum(A[h] for h in H if g in h)==f(g,k)
            count+=1
    print('group,cyclic,checks',m,u,v,len(G),len(H),count)
def powers():
    U=read(31)[2]
    T={}
    for row in (root/'zetar.txt').read_text().splitlines():
        a=row.split()
        if a[0]=='interval':T[tuple(map(int,a[2:5]))]=tuple(map(int,a[5:7]))
    assert U.keys()==T.keys()
    # Unremoved powers contributing R-eta, truncated at 2^30.
    d=Counter();a=Counter()
    for p in fk.primes_upto(1024):
        if p%4!=3 or p<=5:continue
        for r in range(3,31,2):
            B=p**r
            if B>1<<30:break
            for i in T:
                m,u,v=i
                if (B-1)%m or pow(9,(B-1)//u,p)!=1 or pow(25,(B-1)//v,p)!=1:continue
                if p**5<=m**3 and 2**(r-1)<m**10:continue
                d[i]+=q//(r*B);a[i]+=1
    C=Counter()
    for i,(l,h) in sorted(T.items()):
        L=F(l,10**9)+F(d[i],q)
        H=F(h,10**9)+F(d[i]+a[i],q)+F(4,2**20)
        C['pos' if L>0 else 'neg' if H<0 else 'mix']+=1
        print('finite x1e9',*i,floor(L*10**9),ceil(H*10**9),a[i])
    print('finite',*sorted(C.items()),'powers added',sum(a.values()))
def samples():
    # Cubes missed by p<=sqrt(m), with m=(p^2+p+1)/3.
    P=[p for p in fk.primes_upto(10**6) if p%12==7]
    S=0
    for p in P:
        m=(p*p+p+1)//3
        assert m%2==1 and m<p*p and (p**5<=m**3)==(p>=31)
        assert (p**3-1)%m==0 and p**3%4==3
        k=(p**3-1)//m
        assert pow(9,k,p)==pow(25,k,p)==1 and m*3>p*p
        S+=q*m//(3*p**3)
    print('missed cubes',len(P),'lower x1e9',S*10**9//q)
    assert F(1,42)+F(60,2**17)<F(1,40)
    assert F(11,6)-F(19,20)*3==-1-F(1,60)
    assert F(3,5)*(F(1,60))==F(1,100)
    for t in range(1,100001):
        k=0
        while factorial(k+1)<=t**5:k+=1
        assert len(fac(t))<=k
    assert F(2**59,10)>2**55 and 120<2**7
    assert 2**59//100>500 and F(183,2**500)<F(1,2**200)
    assert 4*2*F('3.141')<26 and 30*(1+1/F('.35'))<=120
    assert 1+1/F(11,40)<5 and 1+1/F(6,40)<8 and 1+1/F(7,8)<3
    assert F(1,3*7**3)>F('.00097')>F(449514,10**9)
    assert 2*F(1,2**200)+F(120+2000,2**500)<F(1,2**100)
    print('constant and factorial checks',100000)
if __name__=='__main__':
    mobius()
    for g in [(3,3,3),(5,5,5),(9,9,3),(15,3,5)]:group(*g)
    powers()
    samples()
