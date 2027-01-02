"""Here: python3 -I -B -S code/slackcheck.py
Divisor transitions on actual inert-prime rows, support sums, and full-size toy windows.
"""
from fractions import Fraction as F
from collections import Counter
from random import Random
from math import prod,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slackstep import recursion,factors,S,G,fk,top,indices
from charged import divisor,exp2
def order(p,w,v):
    m=(p-1)//2
    for r in v:
        while m%r==0 and pow(w,m//r,p)==1:m//=r
    return m
def direct():
    # Fixed C and every d, actual order, additive logs replaced by integers.
    n=0;hits=0;twin=0
    for p in fk.primes_upto(1<<18)[2:]:
        if p%4!=3:continue
        M=(p-1)//2
        v=fk.factorize(M)
        D=lcm(order(p,9,v),order(p,25,v))
        C=M//D
        assert C*D==M
        W={1:0}
        for q in v:
            x=q
            while D%x==0:x*=q
            A=W.copy()
            s=q%97+1
            y=q;b=s
            while y<x:
                for d,z in A.items():W[d*y]=z+b
                y*=q;b+=s
        assert D in W
        n+=1
        for d,j in W.items():
            a=D//d;cost=0
            for q in v:
                z=q
                while a%z==0:
                    assert d*z in W
                    r=fk.factorize(q)
                    assert r[q]==1
                    e=gcd(d,z)>1
                    twin+=e
                    assert (d*z)%q==0
                    cost+=q%97+1
                    z*=q
            assert cost==W[D]-j
            hits+=1
    print('real inert rows',n,'divisors',hits,'noncoprime moves',twin,'PASS',flush=True)
def smallgrid():
    # Compare all suffixes for k=ceil(log2(p**a)), first powers separately.
    C=10**14
    q=fk.primes_upto(1<<22)[1:]
    f=[0]*23;l=f[:];x=f[:]
    for p in q:
        z=p
        while z<1<<22:
            i=z.bit_length()
            a=(((p**64).bit_length()-1)*C)//(64*(z//p)*(p-1))
            f[i]+=a
            if z==p:l[i]+=a
            x[i]+=p==3
            z*=p
    tails=0
    for b in range(18,23):
        v=factors(b)
        g=r=0
        for i in range(b,1,-1):
            a,c,e,h,k=v[i-2]
            assert i==k
            g+=a+c;r+=e+h
            assert g*C>=sum(f[i:b+1])*S and r*C>=sum(l[i:b+1])*S
            tails+=2
    print('direct suffixes',tails,'powers of three',sum(x),'PASS',flush=True)
def verify():
    rng=Random(1388)
    trials=0;cells=0;over=0
    for j in (224,226,236,256,288,320,512,767):
        for _ in range(24):
            B=rng.choice((18,22,26,30,36,44,48,64))
            h=rng.randrange(4*G,j*G//6-1815)
            H0=j*G-h
            u,r=divmod(exp2(j)-3*h,G)
            d=rng.randrange(min(9,u-35))
            H,E,t=indices(j,H0,u-d,divisor(r,d))
            assert H*G<=(H0-(t+1)*G) and E*G>=2*h and 1<<(E*G-2*h)>=j**G and t==u
            assert 2**((j-2*t)*G-6*h)*10**(12*G)>=(693148*j)**(2*G)
            H1=F(H0,G)+F(1,2)
            for n in range(0,min(256,t)+1):
                x=F(rng.randrange(t-n+1))
                assert F(602*1623,100000)*(H1-x)*(10+3*F(h,G)+(x+H1)/2+B)<F(25,2)*j*(H1-F(3,2)-x)
                cells+=1
            f,g=recursion(B,H,E)
            assert all(a>=b for w in (f,g) for a,b in zip(w,w[1:]))
            for n in (0,B-1,B,B+1,2*B,256):
                a=F(17,2*2**n)
                c=F(47,25)*2**E
                ratio=c/a
                assert (F('5.62')**2*a*c<=23**2*F(2)**(E-n))
                for p in (3,5,65537,(1<<B)-1):
                    y=1;k=0
                    while y* p<=ratio:y*=p;k+=1
                    assert y<=ratio<y*p
                    over+=1
            trials+=1
    print('full window parameter sets',trials,'integral bounds',cells,'power switches',over,'PASS')
if __name__=='__main__':direct();smallgrid();verify()
