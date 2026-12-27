"""Here: python3 -I -B -S code/offsetaudit.py code/receipts/combined_shift_45_3_38.txt
Independent rational comparison of (826) and (827) with the actual primes in small groups.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import prod,ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from offset import parse,val,root
from combinedparam import rate,slope
from markscheck import T,fk
def run(path):
    coeff,beta=parse(root/'offset.txt')
    assert beta[0]==550
    bonus=dict(tuple(map(int,x.split())) for x in (root/'bonus.txt').read_text().splitlines()[1:])
    header,*more=path.read_text().splitlines()
    assert header.startswith('combined_shift ')
    groups=[tuple(map(int,x.split()[1:])) for x in more if x.startswith('group ')]
    ps=fk.primes_upto(2**24)
    from bisect import bisect_left,bisect_right
    taken=0;trials=0;strict=0;branches=0
    for l,h,b,count,sm in groups:
        if l<101 or count<2:continue
        z=ps[bisect_left(ps,l):bisect_right(ps,h)]
        assert len(z)==count and sm==sum(-(-T//p) for p in z)
        if count>12:continue
        taken+=1
        up=0
        for p in z:up=min(sm,ceil((up*(p-1)+T)/F(p)))
        surv=F(up,T)
        assert 1-prod(F(p-1,p) for p in z)<=surv<=F(sm,T)
        assert val(coeff,l)==val(coeff,h) and rate(l)==rate(h)
        w,la=rate(l);t=slope(l)/2;B=t*t-w*(1-t)**2
        A,V=val(coeff,l);f0=F(A,10**6);s=F(550*V,10**6)
        gc=val(bonus,l) if l>=10007 else 0
        for c0,c1,c2 in ((0,0,0),(0,1,1),(1,1,1),(0,0,1)):
          for tail in (0,16):
            c,d,e=[f0+s*u+F((5-tail)*gc,5000) for u in (c0,c1,c2)]
            for m,active in product((1,max(1,l.bit_length()-2),l.bit_length(),22),(0,1,2,3)):
                W=w*2**m
                cnt=active.bit_count()
                y=F(cnt,2)+F(1,l-1)
                def R(x,p):return min(t*t,(W*x/p)**2)
                u0=F(1,2)
                def dx(c,x):return max(c*R(x,l),c*R(x,h))
                dc=(0,dx(c,u0),dx(d,u0),dx(e,1)+(c+d-2*e)*R(u0,h))[active]
                gradient=max(0,min(R(y,h),B)-dc)/W
                eps=max(0,F(T*count,sm)-l)*gradient*F(T-sm,T)
                assert eps>=0
                def raw(p,H):
                    a=W/p
                    def f(x):return ((x*a)**2-max(0,x*a-t)**2)/a
                    C=(0,c*f(u0),d*f(u0),e*f(1)+(c+d-2*e)*f(u0))[active]
                    Y=F(cnt,2)+F(1,p-1)
                    return max(f(Y)-w*la/a*max(0,H-a*Y)**2,2*t*Y-B/a)-C
                for H in (0,F(3,8),F(1,2)):
                    top=raw(l,H)
                    for p in (z[1],h):
                        assert raw(p,H)+(p-l)*gradient<=top
                        branches+=1
                # Compare the first term with a probability-normalized average.
                exact=sum((raw(p,0)*prod(F(q-1,q) for q in z if q<p)/p for p in z),F(0))
                assert exact<=surv*(raw(l,0)-eps)
                trials+=1;strict+=int(eps>0)
    assert taken>=1 and strict>0
    print('groups endpoint-branches normalized tests positive',taken,branches,trials,strict,'PASS')
if __name__=='__main__':run(Path(sys.argv[1]))
