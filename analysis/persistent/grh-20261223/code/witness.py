"""Here: python3 -I -B -S code/witness.py | cmp - code/receipts/witness.txt"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from angular import kernel,T,even
from tdet import fk,fac,logbounds

def endpoints():
    assert 15<logbounds(10**7)[0] and logbounds(3)[1]<F(6,5)
    assert F(27,100)**2*F(4,3)<F(32,100)**2
    assert F(101,100)*F(1,16)*(1+F(9,32*15)+F(27,100))<F(1,12)
    assert F(1,12)+F(10,1000)<F(1,10)
    R=F(32,100)+2*(F(1,32)+F(2,4096))+F(1,10)+F(1,4096)
    assert R<F(484,1000) and 1-R>F(1,2)
    assert 60*(1<<19)<(1<<25)
    for b in range(64,1025):
        y=1<<b
        z=16*y
        r=(1<<25)*y*y*b**4
        n=32*r
        L=16*b*(n-1)+2
        if b==64:assert n==1<<182 and L==(1<<192)-1022
        assert L<=y**3 and (b+1)**5<2*b**5 and 16*r*2==n
        assert 3*(1<<19)*b*b*y+1<10**7*y*y
        assert (404*4096)**2*y**3<(100*15*(z*z-1))**2
        assert 202*1000*y<9*100*15*(z-1)
        assert 202*1000*y*y<100*15*z*(z-1)
        assert 20*y**3*b*L<y**8
    print('constants 64..1024',R)

def positive():
    num=0
    for Z,n,m in product((16,64,1<<68),(3,5,7),(1,2,4)):
        a=kernel(n,m)
        L=len(a)+1
        be=F(Z**2,Z**4+1)
        for u in (-n*n,1-n*n,-2,0,3,n*n-1,n*n):
            c=F(u,n*n)
            t=T(c,L)
            v=[x*y for x,y in zip(a,t)]+[F(0)]*4
            R=[v[j]-be*(v[abs(j-2)]+v[j+2]) for j in range(L+1)]
            assert F(99,100)<R[0]<F(101,100)
            q=[x/R[0] for x in R]
            qplus=[0 if j%2 else x for j,x in enumerate(q)]
            for w,x in product((q,qplus),map(F,(-Z,Z))):
                assert w[0]==1 and max(map(abs,w))==1
                for e in (-1,1):
                    assert sum(w[abs(j)]*x**(e*j) for j in range(-L,L+1))==0
            for x in (F(-1),F(-2,5),F(0),F(3,5),F(1)):
                value=even(q,x)
                alt=even(q,-x)
                mean=even(qplus,x)
                assert 0<=value<=2*mean and 2*mean==value+alt
                assert value*R[0]==(1-2*be*(2*x*x-1))*even(v,x)
                assert abs(value*x)<=2*mean
            num+=1
    print('even projection',num,'weights',5*num,'points')

def residue():
    tests=positive=0
    # Track X^(p^a) in F_p[X]/(X^t-A) as coeff * X^index.
    primes=[p for p in range(353,640) if fk.is_prime(p)]
    for m in range(3,174,2):
        for t in [1]+[l**j for l,k in fac(m).items() for j in range(1,k+1)]:
            for p,A in product(primes,(9,25)):
                coeff,idx=(1,1) if t!=1 else (A%p,0)
                orig=(coeff,idx)
                for a in range(1,9):
                    k,idx=divmod(idx*p,t)
                    coeff=coeff*pow(A,k,p)%p
                    j=pow(p,a,m)==1
                    want=j and (coeff,idx)==orig
                    got=j and pow(A,(p**a-1)//t,p)==1
                    e=(p**a-1)//(p-1)
                    w=t//gcd(e,t)
                    assert not j or (p-1)%w==0
                    assert got==want==(j and pow(A,(p-1)//w,p)==1)
                    tests+=1;positive+=got
    print('power tests',tests,'positive',positive)

def near():
    count=success=failed=0
    for N in range(10**7+3,10**7+10004,4):
        M=N//2
        if not fk.is_inert(N):
            failed+=1
            continue
        success+=1
        for A,H in zip((9,25),fk.periods(N)):
            index=1
            for l,k in fac(M).items():
                for j in range(1,k+1):
                    if pow(A,(N-1)//(l**j),N)==1:
                        index*=l
                    count+=1
            assert M==index*H
    print('near inert',success,'composites',failed,'power layers',count)

if __name__=='__main__':
    endpoints()
    positive()
    residue()
    near()
    print('PASS')
