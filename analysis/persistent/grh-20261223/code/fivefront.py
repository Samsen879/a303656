"""Here: python3 -I -B -S code/fivefront.py
Haar bounds alone for the q=5 part of (857) and the earlier prefix.
"""
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linefive import root,up,fk
def primefee():
    rows=0
    pre=F(0)
    for s in (root/'sel.csv').read_text().splitlines():
        p,q,h,g=map(int,s.split(','))
        if q==5:
            assert 10**7<p<=2**39 and p%4==3 and fk.periods(p)==(h,g)
            assert max(fk.factorize(lcm(h,g)))==5
            pre+=F(1,max(h,g));rows+=1
    assert rows==27
    print('prefix',rows,up(pre))
    subtotal=F(0)
    starts=tests=fits=0
    for a in range(35):
        x=3**a
        d=5*x
        while d<2**54:
            for c in range(1,128,2):
                p=2*d*c+1
                if p<=2**39:continue
                tests+=1
                if pow(9,d,p)!=1 or pow(25,d,p)!=1:continue
                fits+=1
                def ord0(v):
                    m=d
                    for l in (3,5):
                        while m%l==0 and pow(v,m//l,p)==1:m//=l
                    return m
                h,g=ord0(9),ord0(25)
                if lcm(h,g)!=d:continue
                starts+=1
                subtotal+=F(1,max(h,g))
                if starts<=4:print('candidate',p,c,d,h,g)
            d*=5
    assert 3**34<2**54<3**35
    # For a<35 use the first eligible d in the geometric tail.
    tail=64*(35*F(5,4*2**54)+F(3,8*3**35))
    print('C127','p,D trials',tests,'powers',fits,'lcm',starts,'finite',up(subtotal),'later',up(tail))
    print('total x1e15',up(pre+subtotal+tail))
if __name__=='__main__':primefee()
