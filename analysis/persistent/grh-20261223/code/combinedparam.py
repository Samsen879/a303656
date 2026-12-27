"""From here: python3 -I -B -S code/combinedparam.py"""
from fractions import Fraction as F
from bisect import bisect_left
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slopeparam import top,wt,schedule,cuts
prices=[0,42,82,130,183,256,330,433,620,830,1150,1400,1800,2500,3500,5000,8000,15000,30000]
def sigma(p):return F(prices[bisect_left(cuts,p)],1000) if p<=top else F(0)
def w(p):
    return F(5,2) if p<101 else F(91,50) if p<401 else F(29,20) if p<1001 else F(4,3) if p<3001 else F(6,5) if p<9974 else F(23,20)
def rate(p):
    m=w(p);z=sigma(p)
    return m,z/(1+m*z)
def weight(p):
    if p<37 or p>top:return F(1)
    x=w(p)
    return x/(x-1)
def slope(p):
    return F(2) if p<101 else F(73,50) if p<401 else F(151,100) if p<1001 else F(29,20) if p<3001 else F(57,40) if p<9974 else F(69,50)
def conditions():
    a=b=g=d=0
    for p in (101,401,1001,3001,9974):
        v=slope(p);t=v/2
        z=w(p)/wt(p)
        y=v/wt(p)
        s=1-w(p)*(1/t-1)**2
        print('first w v ratio v/w_old cap',p,w(p),v,z,y,s)
        cross=v*v/(w(p)*wt(p))
        assert a<=z<=1 and b<=y and 1<v<=2 and s>=(F(672,1000) if p>=9974 else F(65,100)) and g<=cross
        assert d<=v/w(p)
        a=z;b=y;g=cross;d=v/w(p)
    _,beta=schedule()
    assert min(beta.values())>=0 and max(beta.values())==550
    gaps=[beta[i&j]-max(beta[i],beta[j]) for i in range(128) for j in range(128)]
    assert min(gaps)==0
    print('pairs strict max',len(gaps),sum(x>0 for x in gaps),max(gaps))
if __name__=='__main__':conditions()
