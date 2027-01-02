"""Here: python3 -I -B -S code/conecheck.py"""
from fractions import Fraction as F
from itertools import combinations,product
from math import isqrt,gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import fk

S=10**42
def down(t,scale=S):
    return F(isqrt((t.numerator*scale**2)//t.denominator),scale)
def up(t,scale=S):return down(t,scale)+F(1,scale)
def cut(t):return t.numerator*10**16//t.denominator
def show(key,x,y):
    assert 0<=y-x<10**-30
    print(key,cut(x),-cut(-y))

def example():
    q=5497558180931;low=(1,3,43)
    pp=[2*q*r+1 for r in low]
    for n in [q]+pp:
        assert n%2 and all(n%d for d in range(3,isqrt(n)+1,2))
    for p,r in zip(pp,low):
        D=q*r
        assert 9*(1<<40)<p<(1<<256)
        assert fk.is_inert(p) and fk.periods(p)==(D,D) and fk.top_prime(p)==q
        assert all(pow(a,D,p)==1 and pow(a,r,p)!=1 and (r==1 or pow(a,q,p)!=1)for a in (9,25))
        assert (pow(3,D,p)==p-1)==(r==3)
        print('prime',p,'top',q,'order',D,'sigma10',int(r==3))
    p0,p1,p2=pp
    n=43*q;m0=F(p0+1,4*q);m=F(p2+1,4*n)
    P=F(p2*43**2+n*n,4*n*n)
    assert P==m**2+F((43**2-1)*p2,4*n*n)
    assert m*m<P<2*m*m<1
    # Scale row i by D_i. In this scale K^0 has diagonal m0^2,4,2P.
    aa=F(2,3)
    bb2=F(8,9)*m*m/P
    assert F(94,100)**2<bb2<F(95,100)**2 and bb2<1
    assert (2*m0*m)**2>m0*m0*2*P
    # Exact determinant of the Cauchy-capped correlation matrix = -(a-b)^2.
    blo,bhi=down(bb2),up(bb2)
    glo,ghi=down(1-aa*aa),up(1-aa*aa)
    dlo,dhi=down(1-bb2),up(1-bb2)
    print('interval unit 1e-16')
    show('b',blo,bhi)
    show('det',-(bhi-aa)**2,-(blo-aa)**2)
    show('raw',down(13+6*(aa+blo)),up(13+6*(aa+bhi)))
    show('best-partition',down(14)+1,up(14)+1)
    tl=(glo*(3+blo)-aa*dhi)/(ghi+dhi)
    th=(ghi*(3+bhi)-aa*dlo)/(glo+dlo)
    assert 0<tl<th<3
    show('middle-share',tl,th)
    s0=down((3+aa+blo)**2+(glo+dlo)**2)
    s1=up((3+aa+bhi)**2+(ghi+dhi)**2)
    assert s1<down(14)+1<down(13+6*(aa+blo))
    show('nu',s0,s1)
    show('saving',down(14)+1-s1,up(14)+1-s0)
    assert aa*bhi+ghi*dhi<1
    assert (up((tl+aa)**2+ghi**2)+up((3-th+bhi)**2+dhi**2))<s1+F(1,10**34)

# Compare two-sided rational bounds for H2 and check the uniform Lipschitz allowance.
def allowance():
    n=0
    for q in fk.primes_upto(101):
        if q==2:continue
        J=[l for l in fk.primes_upto(q) if l>2]
        kap=F(4,3) if q<=31 else F(1)
        L=prod(1+(F(4,3)if l<=31 else 2)*F(3*l-1,(l-1)**2) for l in J[:-1])
        Z=1+sum(F(1,l)for l in J)
        for a,k in product((1,2,3,11,20),(1,10,40,80,100)):
            D=q**a
            c=F(D,2**14*a*(a+1))/Z
            square=c*c/(q*kap*L)
            scale=(2**(k+4))*D**2
            H=down(square,scale)
            assert H*H<=square<(H+F(1,scale))**2
            assert 5*kap/D<=F(20,9)
            n+=1
    assert F(20,9*16)<1 and F(5)*F(4,3)/3==F(20,9)
    print('H2',n)
if __name__=='__main__':
    example();allowance()
    print('PASS')
