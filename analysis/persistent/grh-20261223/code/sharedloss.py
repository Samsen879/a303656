"""Here: python3 -I -B -S code/sharedloss.py"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,logbounds

def params(L):
    b=L-8-2*L.bit_length()
    e=F(1,4*(L+1))+F(1,L*L)
    return b,e

def edges(b,e):
    return F(3,10)-(F(1,10)+e)/b,(b-4*e)/(3*b+2),F(1,3)-(F(1,6)+e)/b

def check():
    lo,hi=logbounds(2)
    assert 2*hi+F(3,4)/lo<F('2.5')
    assert F(1,8)+F(20,256)/lo<F(1,4)
    assert 1+5/lo<10
    base=(0,0,0)
    for L in range(262,8193):
        b,e=params(L);t=edges(b,e)
        assert b>=236 and 2**b*256*(L+1)**2<=2**L
        assert F(1,24)+e/4<F('.042')
        assert (F(1,6)+e)/(b-2)<F('.001')
        assert 100*(L+1)*16*L**6<2**L and 4*(30*(L+1)+11)*L**3<2**L
        assert all(i<=j for i,j in zip(base,t))
        if L in (262,512,1024,4096):
            base=t
            print('L,b,ends x1e6 down',L,b,*[int(y*10**6) for y in t])
        s,o,v=t
        assert s<o<v and o>F('.332388')
        assert b*s-F(1,2)+e==F(3,10)*(b-2)
        assert 4*(b*o-F(1,2)+e)==(b-2)*(1+o)
        assert b*v-F(1,2)+e==F(1,3)*(b-2)
    print('endpoints',8192-261)

def euler():
    X=9000
    for b in (1,2,4,9):
        raw=F(0)
        by=F(0)
        for M in range(1,X+1):
            v=fac(M)
            d=prod(v)
            raw+=F((1<<(b*len(v)))*(M//d),M*M)
        f=F(1)
        for i in range(2,X+1):
            if fac(i)=={i:1}:
                f*=1+F(1<<b,i*(i-1))
            by+=F(1<<(b*len(fac(i))),i)
        assert raw<=f and by+1<=11**(2**b)
        print('Euler t',b,'finite ratio upper ppm',int(raw*10**6/f)+1)

def score(unit,x1,x2,ys):
    # Full maximum in (1983) for squarefree C and exactly the first two shared.
    xs=(x1,x2,*ys)
    c=sum(xs)
    W=0
    for i,j in product(range(3),repeat=2):
        a=(i==2)*x1+(j==2)*x2
        b0=(i==1)*x1+(j==1)*x2
        for bits in product(range(2),repeat=len(ys)):
            b=b0+sum(k*z for k,z in zip(ys,bits))
            W=max(W,min(3*a+2*b,unit//2-a-b))
    return W

def testpieces():
    b,e=params(262)
    cases=[(102000,100000,108000),(111000,55800,82885,82865)]
    for x1,x2,*ys in cases:
        M=10**6
        c=x1+x2+sum(ys)
        W=score(M,x1,x2,ys)
        rho=x1+x2;f=x1
        z=F(b*c-rho+M*e,b-1)
        z0=F(b*c+M*e,b-F(2,3))
        z2=F(b*c-M//2+M*e,b-2)
        assert F(c,M)<=edges(b,e)[2] and z0<=3*rho
        assert W<z and f+rho+W<c+z
        assert z<z2 and all(y>M//2-z-x1 for y in ys)
        assert not(len(ys)==2 and 4*z<=M+c)
        print('model ppm c x1 x2 other W z down',c,x1,x2,ys,W,int(z))
    # Test the exclusion inequalities of 6.4 and 6.5 near their changeover.
    n=0;kept=0
    for Z in range(33240,33334):
        M=100000
        for gap in range(10,101,10):
            C=Z-gap
            for x1 in range(10980,11113,4):
                for x2 in range(5555,5655,3):
                    n+=1
                    if 3*x1>=Z or x1+x2<=M//2-Z or 2*x2-x1>=gap:continue
                    kept+=1
                    assert 4*Z-C>M
                    assert F(x1,M)>F('.1101') and F(x2,M)<F('.056056')
                    assert (Z-3*x1)*1000<3*M and (Z-3*x2)*6<M
    print('two extra grid',n,kept)
    assert kept
if __name__=='__main__':check();euler();testpieces()
