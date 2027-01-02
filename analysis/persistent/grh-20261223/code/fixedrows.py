"""Here: python3 -I -B -S code/fixedrows.py | cmp - code/receipts/fixedrows.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac

def audit():
    e=F
    assert 1-e('.445')-e('.388')==e('.167')
    assert e('.445')+e('.168')<e('.614')
    assert e('-.388')+e('.5')-2*e('.445')<e('-.389')-e('.1')
    assert e('.43')-e('.389')>e('.04')>e('.039')
    assert e('-.5')+e('.1101')<e('-.389')-e('.0005')
    assert e('.43')-e('.445')<e('-.001')
    assert e('.25')-e('.001')-e(8,10**5)>e(44,7*40)
    assert 7*(4+100)*1000<10**6 and 7*1000<10**6
    assert e('.445')-e('.388')>e('.05')
    assert 10*40*3*2<2**12
    pts=events=lines=multiples=0
    for p in range(7,10000,4):
        if not fk.is_inert(p):continue
        n=p-1
        ls=[l for l,h in fac(n).items() if l in (3,5,7,11,13,17,19,23) and h==1]
        if not ls:continue
        r=next(x for x in range(2,p) if all(pow(x,n//k,p)!=1 for k in fac(n)))
        h,g=fk.periods(p)
        # g^{x_p}=3, g^{y_p}=5 with g a chosen primitive root r.
        xx,yy=[next(x for x in range(n) if pow(r,x,p)==a) for a in (3,5)]
        assert (n//gcd(2*xx,n),n//gcd(2*yy,n))==(h,g)
        right=[h,g]
        pts+=1
        multiples+=int(len(ls)>1)
        x,y=xx,yy
        for l in ls:
            u=n//l
            if xx%l==0:right[0]*=l
            if yy%l==0:right[1]*=l
            assert pow(3,u,p)==pow(r,(xx%l)*u,p)
            for a,b in [(0,1)]+[(1,k)for k in range(l)]:
                assert (pow(9,a*u,p)*pow(25,b*u,p)%p==1)==((a*xx+b*yy)%l==0)
                r0=0
                for t in range(1,l):
                    xp=x+u*((1-x)*pow(u,-1,l)%l)
                    yp=y+u*((t-y)*pow(u,-1,l)%l)
                    val=pow(r,(2*a*xp+2*b*yp)*u,p)==1
                    assert val==((a+t*b)%l==0)
                    r0+=val
                    events+=1
                assert r0==(a*b!=0)
                lines+=1
            x,y=xp,yp
        assert [n//gcd(2*x,n),n//gcd(2*y,n)]==right
    print('positions, several factors, line tests, all nonzero slopes',pts,multiples,lines,events)
    assert multiples and lines>1000

if __name__=='__main__':audit()
