"""Here: bash code/calibrated.sh or python3 -I -B -S code/calibrated.py"""
from fractions import Fraction as F
from math import ceil,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mainterm import check_small,report,fk,Q,prices,norms
from centering import fac,phi,ds
from complement import ehi
from dyadic_check import div

fac0=F('1.846')
def constants():
    S=1<<90;Q0=10000
    tlo=thi=ah=b=S
    for l in fk.primes_upto(Q0)[1:]:
        u=(l-1)**2
        tlo=tlo*(u-1)//u
        thi=div(thi*(u-1),u)
        v=l*(l-1)
        ah=div(ah*(v-1),v)
        v=l*l*(l-2)
        b=b*(v+1)//v
        assert (1-F(1,u))*(1+F(1,v))==1-F(1,l*(l-1))
        r=F(l*(l-1),l*l-l-1)
        assert (1+F(1,l))*r==1+F(1,l-1)+F(1,(l-1)*(l*l-l-1))
        assert r==(1-F(1,u))**-1/(1+F(1,v))
    lo=F(tlo,S)*(1-F(1,Q0-1));hi=F(thi,S)
    assert F('.66')<lo<hi<F('.661')
    assert F(b,S)>F('1.132')
    z=sum(F(1,l*l) for l in range(1,202,2))
    Z=z+F(1,402)
    assert Z<F('1.234') and z>F('1.23')
    assert 3*(Z-1)<F('.702')
    assert F(1,lo)-F(b,S)<1-F('.702')/z
    assert 2*Z*F(ah,S)<fac0
    assert F(2)*hi*F(116,100)*5<10 and 3*F(116,100)**2>4
    assert F('.578')**2*3>1 and ehi(F('.578')*F(8,3))<5
    assert Q*Q-Q-1>=Q*Q//2
    assert (1+F(1,Q)+2*(F(1,64)+F(1,64**2)))*(1+F(2,Q**2))<F('1.032')
    print('odd products, 1.846, 10, corrected large q PASS')
    return lo,hi

def aggregate():
    lo,hi=constants()
    tests=n=c=0
    for j in (8,11,14,16):
        X=2**j
        sums=[F() for m in range(84)]
        counts=[0 for m in range(84)]
        for M in range(X//2+1,X,2):
            z=prod(F(p-1,p-2) for p in fac(M))
            d=F(M,phi(M))
            assert 1<2*lo*z/d<=2*hi*z/d<=2
            for m in ds(M):
                if m<=83:
                    sums[m]+=z;counts[m]+=1
            n+=1
        for m in range(1,84,2):
            t=F(X,2*phi(m))
            assert max(abs(2*a*sums[m]-t)**2 for a in (lo,hi))<100*X
            tests+=1
            if j==16 and m in (1,3,15,81):
                print('X m count lower upper expected',X,m,counts[m],int(2000*lo*sums[m]),ceil(2000*hi*sums[m]),int(1000*t))
        if j<=14:
            checks=0
            for p in fk.inert_primes(X+1,2*X):
                M=p//2
                for m in ds(M):
                    if m>83:continue
                    h,g=fk.periods(p)
                    for u in ds(m):
                        for v in ds(m):
                            assert (M%u==0 and M%v==0)
                            assert (M//h%u==0 and M//g%v==0)==(pow(9,M//u,p)==pow(25,M//v,p)==1)
                            checks+=1
            c+=checks
    print("M, fixed moduli, split tests",n,tests,c)
def certified(path='code/receipts/calibrated.csv'):
    return norms(prices(path,True),fac0)
if __name__=='__main__':
    if len(sys.argv)==2:check_small(sys.argv[1],True)
    else:
        aggregate()
        report('code/receipts/calibrated.csv',True,fac0)
