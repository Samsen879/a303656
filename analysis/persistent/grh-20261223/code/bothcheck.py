"""Here: python3 -I -B -S code/bothcheck.py"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import gcd,prod,isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bothprice import constants,price
from chargedcheck import divisors
from linesieve import small,P,data,fk
def verify():
    A=data(True)
    Z=data()
    W=2**15
    rows=0
    for key,(a,c,b,h) in A.items():
        a0,c0,b0,h0=Z[key]
        assert h==h0 and a>=a0 and c>=c0 and b>=b0
    for m in range(64):
        d=prod(p for i,p in enumerate(small) if m>>i&1)
        ds=[k for k in range(P//d) if gcd(k,P//d)==1]
        assert len(ds)==A[m,4,0][3]
        # Exact short prefixes in every state.
        sums=[0,0,0];sq=[0,0,0];mx=[0,0,0]
        weights=[]
        for k in range(1,64,2):
            v=isqrt(int(F(718**2*W**2,10**6*k)))
            v+=v*v*k*10**6<718**2*W**2
            assert v<=W and v*v*k*10**6>=718**2*W**2
            weights.append(v)
        for j in ds:
            t=[0,0,0]
            for c,l in enumerate(weights):
                k=2*j*d*(2*c+1)+1
                if gcd(k,P)!=1:continue
                a=k%3==1;b=k%5 in (2,3)
                for i,x in enumerate((a,b,a!=b)):
                    t[i]+=W if x else l
            for i,x in enumerate(t):
                sums[i]+=x;sq[i]+=x*x;mx[i]=max(mx[i],x)
        for i in range(3):
            a,c,b,h=A[m,5,i]
            assert a>=F(mx[i],32*W)
            assert c>=F(sums[i],32*W*h)
            assert b>=F(sq[i],(32*W)**2*h)
            rows+=1
    print('weighted dominance',len(A),'rows; all D x first 32 candidates',rows,'groups PASS')
def labels():
    # Direct check of the nonzero envelope in this range, and the signs.
    from moments import fk
    n=0;matches=0;eligible=0
    for p in fk.primes_upto(2**18):
        if p%4!=3 or p<=17:continue
        M=(p-1)//2
        d=fk.factorize(M)
        h=g=M
        for l,a in d.items():
            while h%l==0 and pow(9,h//l,p)==1:h//=l
            while g%l==0 and pow(25,g//l,p)==1:g//=l
        u,v=M//h,M//g
        C=gcd(u,v);D=M//C
        assert 2*D*C+1==p
        n+=1
        for i,j in ((0,0),(1,0),(0,1),(1,1)):
            r=((p%3==1)*i+(p%5 in (2,3))*j)%2
            assert r==(pow(3**i*5**j,D,p)==p-1)
            matches+=r
        if 10000*(u*v)**2<=M:
            assert F(p*(u*v)**2,M*M)<F(15,1000)**2
            eligible+=1
    print('inert',n,'solvable zeros',matches,'small product',eligible,'PASS')
if __name__=='__main__':
    constants()
    verify()
    labels()
    divisors(True)
    for j in range(224,288):assert price(j,1000)>0
    print('all 64 cutoffs PASS')
