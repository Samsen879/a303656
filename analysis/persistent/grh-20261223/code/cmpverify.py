"""Here: python3 -I -B -S code/cmpverify.py | cmp - code/receipts/cmpverify.txt"""
from fractions import Fraction as F
from math import gcd,lcm,comb,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import diff,divisors,gamma16,fac
from mainterm import root_up
def constants():
    assert (18**6*25)**2*3<(255255*27*160)**2*2
    assert 49**2*4<3**2*25**2*3
    assert 25**2*3<5**2*9**2*2 and 25**2*3>3**2*9**2*2
    assert 8**3<8*105
    assert (F(3)-F(41,16))**3*300001>1
    assert 3**6<300001 and 160<8*24
    m=F('.026233381')
    assert m>F(1,2**80) and m-8*F(1,2**40)-F(1,2**80)>F('.02623338')
    p=F('.001446490823011')
    assert F(1,25)>m+p and (F(1,25)-m-p)**2>4*m*p
    print('bounds (2290)-(2296) PASS')
def verify():
    total=cases=cnt=skip=large=0
    B=1<<12
    for m in [3**26,5**18,3**5*7**12,2**40+1,3**4*5**6*11**6,3*5*7*11*1000000007]:
        assert m>2**40 and m%2
        ds=divisors(m)
        # The (2295) basis from the common index and one coordinate
        v={};l={};r={};g={}
        for x in ds:
            for y in ds:
                C=gcd(x,y);D=m//C
                a=x//C;b=y//C
                assert a*b<=D and D%(a*b)==0
                # generic deterministic functions of (C,x),(C,y)
                t=((13*C*C+31*x)%19211)+((C+19*y*y)%1093) if D>300001 else 0
                v[x,y]=t
                if D<=300001:continue
                L=root_up(D*B**3,3)
                def psi(c):
                    u=min(c,D//c)
                    M=root_up((u**4*B**3+D-1)//D,3)
                    return M if c*c<=D else 2*L-M+1
                upper=32*B+41*(psi(a)+psi(b))
                label=gamma16(D,m//x,m//y)
                assert label*2*B<=upper
                large+=label>16
                cnt+=1
        dk={};nz=0
        for a in ds:
            for b in ds:
                z=dk[a,b]=sum(v[i,j]*e*f for i,e in diff(a) for j,f in diff(b))
                if a%b and b%a:
                    skip+=1
                    assert z==0
                else:nz+=1
        assert nz==2*prod(comb(k+2,2) for k in fac(m).values())-len(ds)
        for x in ds[::max(1,len(ds)//15)]:
            for y in ds[::max(1,len(ds)//15)]:
                assert sum(dk[i,j] for i in divisors(x) for j in divisors(y))==v[x,y]
                cases+=1
        total+=len(v)
    print('coefficient tests excluded recovered active Gamma>1',total,skip,cases,cnt,large)
    print('PASS')
if __name__=='__main__':
    constants()
    verify()
