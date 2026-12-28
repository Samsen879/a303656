"""Here: python3 -I -B -S code/schurcheck.py"""
import sys
from pathlib import Path
from functools import cache
from collections import Counter,defaultdict
from math import lcm,prod,gcd
from fractions import Fraction as F
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowkernel import fk,U,S,I,H,weight,excess,tables,pen,top,overflow,harmonic,rankin,factor32,sigmas
from schurprice import odd,corr
from rowcheck import make
from complement import loglo,loghi
@cache
def fact(n):
    return tuple(fk.factorize(n).items())
@cache
def G(n):
    return prod((weight(p,a) for p,a in fact(n)),start=F(1))
@cache
def Phi(n):
    return prod(p**(a-1)*(p-1) for p,a in fact(n))
@cache
def infl(n):
    return prod((I(p) for p,a in fact(n)),start=F(1))
@cache
def Hp(n):
    return prod((H(p,a) for p,a in fact(n)),start=F(1))
def divisors(n):
    d=[1]
    for p,a in fact(n):
        d=[z*p**l for l in range(a+1) for z in d]
    return d

def local():
    pairs=0
    for p in fk.primes_upto(2048)[1:]:
        for a in range(11):
            assert excess(p,a)<=4**a
            A=weight(p,a)
            if a:assert A==(2*I(p)-1 if a==1 else I(p))/(1+F(I(p),p-1))
            for b in range(9):
                delta=excess(p,b)-excess(p,b-1) if b else 1
                assert weight(p,a+b)<=A*delta
                pairs+=1
        for t in sigmas:
            y=factor32(p,t)
            assert (y-1)**32*p**t<U**32<=y**32*p**t
    print('local factors',pairs,'PASS')
    for a in list(range(7))+[16,17]:
        h,v=odd(a)
        lo,hi=2**a,2**(a+1)
        x=y=0
        for c in range(lo+(a!=0),hi,2):
            x+=top(U,c)
            y+=top(U,Phi(c))
        assert h>=x and v>=y
    assert loghi(960)<F('6.9') and F('.693147')<loglo(2)<loghi(2)<F('.693148')
    assert F('2.221')*(1+F(1,2**39))<F('2.222')
    assert (F('.35056')+F(1,2**40))*(1+F(1,2**39))<F('.351')
    assert loghi(F(767,32))<F('3.2')
    extra=2*(F('3.2')/2**32+F(225,100*256*32)/loglo(2))/(1-F(1,2**32))
    assert extra<loglo(F('1.001'))
    print('odd masses and coefficients; high top allowance PASS')
def panel():
    d=defaultdict(list)
    for p in fk.primes_upto(65536):
        if p%4!=3 or p<=5:continue
        M=(p-1)//2
        h,g=fk.order(9,p),fk.order(25,p)
        D=lcm(h,g)
        C=M//D
        assert D*C==M and C%2 and D%2
        q=max(fact(D))[0]
        if 31<q<257:
            r=D
            while r%q==0:r//=q
            d[(q,C.bit_length()-1)].append((r,C,D,D//max(h,g)))
    count=pairs=0
    for (q,a),L in sorted(d.items()):
        h=F(odd(a)[0],U)
        row=F(0);true=F(0);weighted=F(0);bound=F(0)
        for r,c,D,w in L:
            row+=c*h*make(q)*Hp(r)/D
            bound+=w*w*c*h*make(q)*Hp(r)/D
            count+=1
            for s,e,D1,w1 in L:
                z=lcm(r,s)
                true+=infl(z)*F(gcd(r,s),D*D1)
                pairs+=1
                weighted+=w*w1*infl(z)*F(gcd(r,s),D*D1)
        assert true<=row and true<=weighted<=bound
    print('inert panel',len(d),'groups',count,'labels',pairs,'ordered pairs PASS')
def once(r,u,B):
    k=r.bit_length()
    if k<=u:return
    L=k-u;F0=pen(L)
    div=divisors(r)
    prices={}
    agg=Counter()
    for d in div:
        w=1
        for p,a in sorted(fact(d)):
            for _ in range(a):
                if w*p>2**u:break
                w*=p
        if w not in prices:
            i=max((max(fact(w),default=(1,0))[0]**8-1).bit_length(),
                  8*u-(w**8).bit_length()+1)
            rate=U if i>8*B else F0[min(641,i)]
            prices[w]=G(w)*rate
        agg[w]+=G(d)
    assert sum(agg.values())==Hp(r)
    for w,z in agg.items():
        assert U*z<=prices[w]
    assert harmonic(L,u,B)>=S*sum(z/Phi(w) for w,z in prices.items())/U
def main():
    E,Q=tables()
    a=Counter()
    for w in range(1,2**16,2):
        f=fact(w);p=max(f,default=(1,0))[0]
        i=(p**8-1).bit_length()
        k=(w**8).bit_length()-1
        t=S*G(w)/Phi(w)
        a[i,k]+=top(t.numerator*2**32,t.denominator)
    T=[0]*129
    y=0
    for i in range(129):
        w=0
        for k in reversed(range(129)):
            w+=a[i,k];T[k]+=w
            assert T[k]<=E[i][k]*2**32
            y+=1
    l=1<<108;z=l
    from itertools import groupby
    n=0
    for i,primes in groupby(fk.primes_upto(2**21)[1:],lambda p:(p**8).bit_length()):
        for p in primes:
            v=1+F(I(p),p-1)
            z=top(z*v.numerator,v.denominator)
        assert Q[i]*l>=z*U
        n+=1
    print('truncated divisor masses',y,'prime products',n,'PASS')
    rng=Random(1340)
    shots=[]
    for r in range(1,4096,2):
        shots.append((r,rng.randrange(r.bit_length()),12))
    for _ in range(500):
        b=rng.randrange(2,12)
        p=fk.primes_upto(2**b)[1:]
        r=prod(rng.choice(p) for _ in range(rng.randrange(1,9)))
        shots.append((r,rng.randrange(r.bit_length()),b))
    for z in range(0,75,2):
        shots.append((3**49*5**3,z,2+1))
    for s in shots:once(*s)
    print('greedy / overlap comparisons',len(shots),'PASS')
    print('overflow x1e6',*(top(overflow(u)*10**6,S) for u in (80,81,120,256,360)))
if __name__=='__main__':
    local();panel();main()
