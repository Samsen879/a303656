"""Here: python3 -I -B -S code/orderfourth.py | cmp - code/receipts/orderfourth.txt"""
from pathlib import Path
from math import gcd,lcm
from fractions import Fraction as F
from collections import defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lowpower import fk,N,up,cr
def prod():
    for b in (1,3):
        t=F(b,8)
        P=N*N
        smooth=F(1)
        for p in fk.primes_upto(4096):
            if p==2:continue
            a=F(4,3)**5 if p<=31 else F(32)
            u=cr(p**b,8)
            # x=p^(-1-b/8)
            x=F(u-1,p*N)
            f=(1+(a-1)*x)*(1-x)**31
            assert 0<f<=1
            P=up(P*f.numerator,f.denominator)
            if p<=31:
                smooth*=1+a/((p-1) if b==1 else (p/F(u,N)-1))
        # This expression controls the odd zeta, also after dilation of b=1.
        z=1+F(cr(2**b,8),N)/(2*t)
        U=F(P,N*N)*z**32/32+smooth
        print('b, product up x2^64, small ceil, odd zeta ceil x1e8, L5 ceil x1e6',
              b,P,up(smooth.numerator,smooth.denominator),up(z.numerator*10**8,z.denominator),
              up(U.numerator*10**6,U.denominator))
        assert U<2**(27 if b==1 else 5)
    assert F(21,10)**15<300001
    assert F('0.501')*(2**42-2)>2**41
    assert 5**5*14*2**59<31200**5
    assert 31200**5*F(1,2**29)**4<F('0.00324')**5
    assert 31200**5*F(1,2**32)**4<F('0.00062')**5
    assert F('.003376')+F('.00062')<F('.0043')
    assert 31200**5*F(1,2**30)**4<F('0.00187')**5
    assert F('.003286315050336707')+F(117,1<<22)<F('.003315')
    assert F('.003315')+F('.00062')+F('16.65')/2**16<F('.0043')
    assert F('.00187')+F('16.65')/2**13<F('.0043')
    assert F('1.708')-1>0 and (F('1.708')-1)**2>F(1,2)
    assert 144**15<11**32 and F('.631')**3>F(1,4) and F('.421')**4>F(1,32)
    assert F(3,2)+1<F('1.26')**4
    assert (F(257,256)**9/F('.93'))**6<2
    assert (F(257,256)**9/F('.89'))**64<2**15
    # One row survives with probability at most .1.
    assert F('3.3')*F('5.2')<F('.1')*256*F('.69')
    hi=F(2601*11,5*2**60)/F('.11')
    cj=F('.1002')*F('.631')/2**42/F('.07')
    U=F('1.26')*(cj*F('1.708')**2+hi)
    zero=(1+F(1,2**41))*cj
    zpair=F('.421')*zero+cj/2**42
    assert hi*2**16+zpair*2**32<F('.000372')
    assert U*2**29<F('.000436')
    print('upper x1e18, full, zero, after allowance, high',
          *(up(z.numerator*10**18,z.denominator) for z in (U,zero,zpair,hi)))
    print('constants PASS')
def crosscheck():
    groups=defaultdict(list)
    n=0
    for p in fk.primes_upto(2000000):
        if p<7 or p%4!=3:continue
        h,g=fk.periods(p);D=lcm(h,g)
        k=D//gcd(h,g)
        assert h*g*k==D*D and gcd((p//2)//h,(p//2)//g)==(p//2)//D
        if D>300001:groups[D].append(k);n+=1
    # Compare rho_p with one using the cube of its second candidate.
    multiple=cnt=0
    for D,ks in groups.items():
        multiple+=len(ks)>1
        for k in ks:
            assert F(21,10)**15*k**4<D**5
            cnt+=k*k*21**3>D*10**3
    print('positions, distinct D, multiple D, second branch',n,len(groups),multiple,cnt)
if __name__=='__main__':
    prod();crosscheck();print('PASS')
