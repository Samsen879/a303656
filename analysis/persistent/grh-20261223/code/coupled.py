"""Here: python3 -I -B -S code/coupled.py >.work/coupled.txt"""
from pathlib import Path
from collections import Counter
from math import prod,comb,isqrt,gcd,lcm
from fractions import Fraction as F
from functools import lru_cache
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from indexscale import pi,tau,divisors,fac,I,fk
def smooth(L,d):return (1-F(5,L))/d if d else F()
def beta(L,i,k,e):
    a=smooth(L,i);b=smooth(L,k)
    t=1-F(13,10*L)
    y=t*b-e
    return (y-F(105,100*L))/(1-t*a+y) if y>0 else F()
def table():
    assert F(20,38*2**20)+F(2,38*2**18)<F(703,10**9)
    for L in range(64,4097):
        r=L-2*(L-1).bit_length()
        for R,h,j in ((r,F('1.3'),F('.04')),(r//2,F('2.65'),F('.06'))):
            assert 1<R and F(L,R)<h
            assert F(L+1,R*L)+F((65+8*L)*L,2**L)<j
        assert (L**2+5*L)*100<2**L
    print('down x1e4 for smooth C,D; d=0 means no restriction on C')
    print('L dc dd zero or b<=5, arbitrary nonzero')
    for L in (64,128,224,1024):
        for i,k in ((0,1),(0,2),(1,1),(1,2),(2,1),(2,2),(4,1),(4,2)):
            ans=[]
            for e in (F(),F(1,3)):
                g=beta(L,i,k,e)
                z=int(10000*g)
                assert z>0
                c=F(z,10**4);w=1-F(13,10*L)
                assert c+e*(1-c)<=w*(smooth(L,i)*c+smooth(L,k)*(1-c))-F('1.05')/L
                assert beta(L+1,i,k,e)>=g
                ans.append(z)
            print(L,i,k,*ans)
    L=224;extra=(1-F(13,10*L))*(F('.118')+F('.32')*smooth(L,1))-F('1.05')/L
    assert extra>=F('.422')
    print('extra example down x1e6',int(extra*10**6))
def weights(j,p,h,g,counter=None):
    M=p//2
    D=lcm(h,g);C=M//D;U=M//h;V=M//g
    assert C==gcd(U,V) and U*V==lcm(U,V)*C
    top=isqrt((1<<j)-1)+1
    # Round up the single square root even in small non-square test windows.
    def atom(u,v,w,diag=False):
        l=lcm(u,v);m=l*w
        assert M%m==0 and pow(9,M//u,p)==pow(25,M//v,p)==1
        z=F(min(m*u*v,top),16)
        if counter is not None and not diag:counter[m,u,v]+=1
        return z*pi(j,l)/(1 if diag else tau(l*l))
    E1=E2=B1=B2=F()
    for u in divisors(C):
        B1+=atom(u,u,1,True)
        E1+=sum(pi(j,w)*atom(u,u,w,True) for w in divisors(M//u))
    for u in divisors(U):
        for v in divisors(V):
            B2+=atom(u,v,1)
            E2+=sum(pi(j,w)*atom(u,v,w) for w in divisors(M//lcm(u,v)))
    H=lambda n:n*pi(j,n)
    W=max(H(C),(B1+B2)/2)
    H0=(H(C)*H(D)+H(M))/2
    W0=max(H0,(E1+E2)/2)
    assert W0>=E1/2 and W0>=H(C)*H(D)/2
    return E1,E2,H0,W,W0
def check():
    sums=Counter()
    for j in range(6,16):
        X=1<<j
        probes=Counter();a=[F()]*5
        for p in fk.inert_primes(X+1,2*X):
            h,g=fk.periods(p)
            z=weights(j,p,h,g,probes)
            a=[u+v for u,v in zip(a,z)]
            sums['p']+=1
            sums['win']+=z[-1]>z[-2]
            D=lcm(h,g);q=fk.top_prime(p);r=D
            while r%q==0:r//=q
            k=F(4,3) if q<=31 else F(1)
            assert k*I(r)<=tau(p//2) and k*I(r)*tau(r)<=prod(comb(e+3,e) for e in fac(p//2).values())
        assert max(a[:3])<=X and max(a[3:])<=2*X
        for (m,u,v),size in probes.items():
            # B2 may revisit the w=1 term, count each prime only once.
            n=size//2 if m==lcm(u,v) else size
            if m==lcm(u,v):assert 2*n==size
            assert n*min(m*u*v,isqrt(X-1)+1)<=16*X
            sums['triples']+=1
            sums['repeated']+=gcd(m//lcm(u,v),lcm(u,v))>1
            sums['cases']+=n
    print('dyadic sample p, new larger, split triples, shared factor, cases',
          *(sums[k] for k in ('p','win','triples','repeated','cases')))
    # Independent count of allocations to a prescribed extra modulus w.
    a=Counter()
    for u in range(1,501,2):
        for v in range(1,501,2):
            d=lcm(u,v)
            if d<=500:a[d]+=1
    assert all(a[d]==tau(d*d) for d in range(1,501,2))
    print('lcm multiplicities',len(a),'PASS')
if __name__=='__main__':table();check()
