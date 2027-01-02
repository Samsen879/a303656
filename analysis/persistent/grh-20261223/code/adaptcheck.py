"""Here: python3 -I -B -S code/adaptcheck.py | cmp - code/receipts/adaptcheck.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,isqrt
from collections import Counter
from random import Random
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from adapt import initial,Q,W,Evaluator,N,up,report,negexp,upper_exp
from native import fk,fee16,ds,tag
from moments import logbounds,expbounds
from blend import root,sq,a,b,groupfee

def test_caps():
    def phi(x):
        return x if 2*x<=1 else 1-1/(4*x)
    for i in range(120):
        x=F(i,60)
        assert 2*phi(x+F(1,60))>=phi(x)+phi(x+F(2,60))
        for j in range(81):
            r=1+F(j,80)
            assert (r-1)*x-(1-1/r)**2<=x*phi(x)
    grid=[F(j,32) for j in range(32,160)]+[F(1,4096),F(3,65536),F(32),F(16)]
    for x in grid:
        l,h=expbounds(x,256 if x>=16 else 136)
        assert l<=h<=upper_exp(x)
        assert F(negexp(int(x*W)),W)>=1/l
    print('cap, concavity, signed exponentials',120*81,120,len(grid))
def test_products():
    for p,j in product([3,5,7,31,37,97,991,8191,8209],[0,1,2,4,8]):
        i=F(4,3) if p<=31 else 2
        a=F(3*p-1,(p-1)**2)
        def term(u,v):
            k=max(u,v)
            return F(i if k and not j else 1,p**max(0,k-j))
        test=sum(term(u,v) for u,v in product(range(18),repeat=2))
        ref=1+i*a if j==0 else (j+1)**2+F(2*j+1,p-1)+F(2*p,(p-1)**2)
        v=F(p**j,p**18)*(i if not j else 1)
        assert test+v*(37*F(p,p-1)+F(2*p,(p-1)**2))==ref
        assert ref<=(1+i*a)*4**j
    # Integer and arbitrary-precision comparison of every piece in a small model.
    v=initial([3,5,7,11,13,17,37,47])
    ev=Evaluator(v)
    rng=Random(20261227)
    for _ in range(60):
        x=rng.randrange(1,W)>>rng.randrange(240)
        val=0
        for t,g in zip(v,ev.G):
            w=x*g
            if 2*w<=W*Q:val+=t*w//(W*Q)
            else:val+=t-up(t*W*Q,4*w)
        assert val+v[N]<=ev.calc(x)<=val+v[N]+2*N+2+(W*N//x)
    print('local joint factors, capped sums',45,60)
def test_targets():
    tests=nontriv=large=0
    for p in (606131,608659,615343,1084103,1164811,2161279,2161927):
        h,g=fk.periods(p)
        n=gcd(h,g);D=lcm(h,g);t=D//max(h,g);s=D//min(h,g);C=(p-1)//(2*D)
        assert D>300001 and fk.is_prime(p)
        k=D//n;q,r=tag(D)
        Q0=n//gcd(r,n)
        gamma=F(fee16(D,k,t),16)
        assert s*t==k and ((max(gamma-1,F(0))*16/41)**3<=F(k,Q0))
        assert F(k,Q0)<=F(s**3,q)
        x=3;f={}
        for i in range(h):f[x]=i;x=x*9%p
        y=1;pairs=[]
        for j in range(g):
            m=(4-y)%p
            if m in f:pairs.append((f[m],j))
            y=y*25%p
        assert pairs and F(len(pairs),n)<=gamma
        for d in ds(r):
            e,u=gcd(d,h),gcd(d,g)
            vals=Counter((i%e,j%u) for i,j in pairs)
            nd=n//gcd(n,d)
            mx=F(max(vals.values()),nd)
            assert mx<=t
            excess=mx-F(1,Q0)
            assert excess<=F(2,C) or (excess/F('2.08'))**3<=F(k,Q0)
            if d>1:
                assert excess<=F(2,3) or (excess/F('2.08'))**3<=F(k,Q0)
            else:assert mx<=gamma
            tests+=1
            nontriv+=int(mx>1)
            large+=int(F(1,Q0)+F(2,3)<t and F('2.08')**3*k/Q0<(F(t)-F(1,Q0))**3 and gamma<t)
    print('actual conditional maxima, above one, sharper than long axis',tests,nontriv,large)
def application():
    # Fixed release of the 17-slice prefix, even if later releases become available.
    log2_low,log2_hi=logbounds(2,32)
    v=F(2772,100)
    assert v*upper_exp(F(45,100)*(5+F(4,27))/(1024*27))<40*log2_low
    cost=F(2376,10**6)
    assert F(290,7168**2)*(1+F(1,2**40))<cost**2
    print('log2 q and floor of order allowance')
    for h in (40,41,42,44,46,48,50,56,64,72,80,96,100,128):
        q=1<<h
        lo,hi=h*log2_low,h*log2_hi
        # Upper and lower compare to adjacent integers, no real radicals.
        num=F((q-1)**2,7168**2*q)
        d=lo**3*(1+logbounds(lo/v,28)[0])**2
        D=hi**3*(1+logbounds(hi/v,28)[1])**2
        k=isqrt(int(num/D))
        assert k*k<=num/D<=num/d<(k+1)**2
        print(h,k)
        if h==96:assert F('4.162')*2**16<k
    data=(root/'blend256_17.txt').read_text().splitlines()
    p=[F(int(x),10**12) for x in data[7].split()[-6:]]
    m=groupfee.copy();m[-1]+=cost
    h=sq(sum((x+y)**2 for x,y in zip(p[2:],m[2:])))
    print('parity base up x1e15 residual down x1e4')
    for i in range(4):
        Y=F(int(data[3+i].split()[3]),10**18)
        pp=[sq(Y)]+p[1:]
        fee=a+sq(Y+sum(x*x+2*x*y for x,y in zip(m,pp))+2*b*h+b*b)
        t=int((F(1,5)-fee)*10**4)
        assert fee+F(t,10**4)+F(1,10**8)<F(1,5)
        print(format(i,'02b'),report(fee,15),t)
if __name__=='__main__':
    test_caps();test_products();test_targets();application()
