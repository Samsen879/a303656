"""Here: python3 -I -B -S code/zeroforms.py"""
from fractions import Fraction as F
from math import ceil,gcd,prod
from pathlib import Path
from itertools import combinations
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from allowance import rational_mask
from moments import fk,divisors
def constants():
    b=F(27,100)
    assert F(1,2)-F(3,2)*b>F(8,100)
    assert 2*(F(1,2)-F(3,2)*b)>b/2
    assert F(3,2)*(F(1,2)-b)>b
    assert min(3*(F(1,2)-F(3,2)*b),F(1,2)-F(3,4)*b)-F(4,2**15)>b
    print('L beta for quarter up, subcritical paid down, 1e12')
    for L in (28,29,30,32,40,48,64):
        s,e=rational_mask(L)
        beta=(F(1,4)+e)/(1-s)
        gamma=F(1,4)-F(65536*(L+1),2**L)
        assert beta<b and gamma>F(1,5)
        print(L,ceil(beta*10**12),int(gamma*10**12))
    # u<=X^.135 and d<=X^(1/11)
    assert 3*b/2+F(1,11)+F(6+28,2**28)<F(1,2)
    assert 10*2**(11+1)<2**16
    assert 16+F(8193*11-2*65536,12)<-100
    assert F(1,2**27)**99<F(1,2**210)
    L=10**6
    # Rigorous monotone relaxation at L, with log^+ T <= log T + T*1e-12.
    T=F(693*L-367,1000)
    assert T<2**20 and 20*F(694,1000)+T*F(1,10**12)<14
    s=F(694,1000)/(T-42)
    e=F(42+12*F(694*L+1000,1000),F(693,1000)*2**64)+2*s*(5+T)/T**3
    cap=F(1,4)+F(1,2**64)
    beta=(cap+e)/(1-s)
    assert beta<F(251,1000)
    assert 65536*(L+1)**3<=2**(L-983700)
    assert (L+2)**3<=2*(L+1)**3
    du=F(126,1000);v=F(2,15)+F(1,225)
    assert 3*du+v*(1-du)+F(2*64,2**64)<F(1,2)
    assert F(1,8)-F(1,2**65)-F(2,2000)>F(12,100)
    assert F(64,10)/F(12,100)<54 and 54/F(693,1000)<80
    assert F(40,3)*80*4/F(693,1000)<2**14
    K=2*15**2+30*2**15
    assert K==983490
    upper=F(2**(K+14-983000),1)*(F(1,L*2**700)+F(6,2**(L-983000)))
    assert upper<1/F(2**210)
    assert F(14,10*2**20)+F(7,10**8)+F(1,2**209)<F(141,10**8)
    print('L>=1e6 beta upper 1e12, strip bound up x2^224',ceil(beta*10**12),ceil(upper*2**224))
def grid(N):
    # Reject if any possible subproduct among the common factors crosses
    # the full split test. Only sorted lists are counted.
    visit=one=two=rest=0
    for b in range(N//4+1,27*N//100+1):
        half=N//2
        gap2=N-3*b
        def rec(seq,c,mask,lo):
            nonlocal visit,one,two,rest
            visit+=1
            if c>half-b:
                big=[i for i in seq if 2*i>gap2]
                small=c-sum(big)
                if len(big)==1:
                    assert big[0]>half-b
                    assert small<c+b-half
                    one+=1
                else:
                    assert len(big)==2
                    s,t=big
                    assert 2*(t+small)<b and s+t>half-b
                    assert small+t-s<b-c
                    upper=min(2*b-2*(t+small),2*b-half+s+t)
                    assert upper<=2*b-N//4
                    two+=1
                    # Test all possible small exponents of a divisor of k
                    # against the split with both sides using its larger prime.
                    r=t+small
                    for a in range(1,N//2+1):
                        if min(2*r+a,half-r-a)>=b:continue
                        if a<=half-2*b+r:assert a<b-2*r
                        rest+=1
            for t in range(lo,b-c):
                m=mask|(mask<<t)
                start=(b+1)//2
                if ((m>>start)&((1<<(1+half-b-start))-1)):continue
                rec(seq+(t,),c+t,m,t)
        rec((),0,1,1)
    assert min(one,two)>0
    print('grid N, states, giant, balanced, extra splits',N,visit,one,two,rest)
def actual():
    n=test=0
    for row in csv.reader((Path(__file__).resolve().parent/'receipts/sel.csv').open()):
        p,q,h,g=map(int,row)
        m=p//2;C=gcd(m//h,m//g);D=m//C
        L=sorted(fk.factorize(D))
        t=prod(L[:len(L)//11])
        assert t**11<=D and 12*len(L)<=132*(1+len(fk.factorize(t)))
        for u in divisors(C):
            assert m%(u*t)==0
            if u*u<C:continue
            pr=fk.factorize(u)
            for l in pr:
                v=u//l
                if C//u>l:continue
                assert C*v<=u*u
                test+=1
        n+=1
    print('real selectors, balanced witnesses',n,test)
if __name__=='__main__':
    constants()
    grid(100);grid(160)
    actual()
