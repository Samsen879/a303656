"""Here: python3 -I -B -S code/liftcheck.py"""
import sys
from math import gcd,prod
from fractions import Fraction as F
from pathlib import Path
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parent))
from liftcredit import allrough,groups,always,L,rebategrid,price,Reduced
from shortlift import penalties,rebate,primes
from charged import G,S,fk,exp2
from liftprice import History
def local():
    # Independent enumeration for the lower table, before truncation.
    grid=allrough()
    div=[]
    n=0;cross=0
    for z in range(3,2**18,2):
        f=fk.factorize(z)
        assert prod(p**a for p,a in f.items())==z
        if min(f)>64 and max(f.values())==1:
            phi=prod(p-1 for p in f)
            div.append((z,min(f),max(f),phi))
        if max(f)<256:
            a=sorted([p for p,k in f.items() for _ in range(k)],reverse=True)
            u=1
            for m in range(8,18):
                if z<=1<<m:continue
                t=1;j=0
                while t*a[j]<=1<<m:
                    t*=a[j];j+=1
                assert j>0 and z%t==0 and t*a[j-1]>1<<m and t<=1<<m
                cross+=1
    for b in (6,7,8,9,10,11):
        for h in (97,104,111,118,125,132,139,144):
            for k in [11,12,14,16,18]:
                for lo in (0,k-4,k-2):
                    # Compare lower table after the support loss to an independently
                    # computed lower approximation of the mass, rounding down each summand.
                    right,left=grid[b-6][h]
                    delta=right[k]-left[lo]
                    den=2**100
                    w=0
                    for v,p,q,t in div:
                        if p>2**b and (1<<lo)<=v<=1<<k and q**8<1<<h:
                            w+=den//t
                    assert w*L>=delta*den
                    n+=1
    print('integer witnesses',cross,'rough intervals',n,'PASS')
def check_penalty():
    samples=0
    for b in range(6,17):
        x,y,z,h,t,nu=penalties(b)
        P=[p for p in primes() if p<2**b]
        assert h<=sum(F(1,p-1) for p in P if p>2**(b-1))
        assert t>=sum(F(1,(p-1)**2) for p in P if p>2**(b-1))
        for s in (0,1):
            for m in range(b,4*b+11):
                j=sum(x for a,x in always(b,s) if a<=m)
                assert j<=sum(x for a,x in rebate(b,s) if a<=m)
                samples+=1
        if b>8:continue
        # Direct recurrence with positive integer powers by merging the minimal
        # prime last. Restrict to a<=2^18 with no rounding of the size itself.
        w=[[0]*19 for i in range(2)]
        for a in range(3,2**18,2):
            f=fk.factorize(a)
            if max(f)>=2**b:continue
            phi=prod(p**(k-1)*(p-1) for p,k in f.items())
            for m in range(b,min(19,(a*min(f)-1).bit_length())):
                w[int(a%3==0)][m]-=(-L)//phi
        for r,l in zip(w,(x,y)):
            for m in range(b,19):
                assert r[m]<=l[m]
    print('group choices',samples,'and three bad-prefix comparisons PASS')
def rows():
    R=History()
    count=0;parts=0
    for j,y,b in ((256,7,36),(256,9,44),(256,11,56),(256,12,0),(300,8,34),(350,9,34)):
        h=y*G;l=h-30
        a=R.bounds(j,l,h,b);r=R.base.bounds(j,l,h,b)
        assert 0<=a[1]<=a[0]<=r[0] and a[1]<=r[1]
        print('example',j,y,b,'x1e6 before, after',*(x*10**6//S for x in (*r,*a)))
        count+=1
    rnd=Random(1328)
    for _ in range(1500):
        j=rnd.randrange(256,768)
        l=rnd.randrange(5*G,j*20-1815-60)
        h=l+30;b=rnd.choice([0,18,22,28,34,48,64])
        p,r=R.base.bounds(j,l,h,b)
        v,w=R.bounds(j,l,h,b)
        assert 0<=v<=p and 0<=w<=min(v,r)
        count+=1
        parts+=int(v<p or w<r)
    print('whole strips',count,'random strict',parts,'PASS')
if __name__=='__main__':local();check_penalty();rows()
