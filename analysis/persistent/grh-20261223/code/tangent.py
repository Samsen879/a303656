"""From here: python3 -I -B -S code/tangent.py"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from markscheck import tangent_slope,root
from slopeparam import rate,weight,sigma
from sign10 import fk
def pos(x):return max(x,F(0))
def base(t,z):return z*z-pos(z-t)**2
def test():
    tested=scalar=segments=tight=dual=0
    last=0
    for p in (101,151,199,251,397,401,499,601,997,1009,1999,2999,3001,9973,10007,16777213):
        m=weight(p);w,lam=rate(p);sig=sigma(p)
        assert w==m/(m-1) and lam==sig/(1+w*sig)
        v=tangent_slope(0,p);t=v/2;b=t*t-w*(1-t)**2
        assert t*t*F(550,1000)<=b and v/w>=last
        last=v/w
        rs=[F(j,16) for j in range(9)]
        xs=sorted(set([F(j,16) for j in range(33)]+[t/w,F(1,w),1-t/m]))
        prev=None
        for h in rs:
            row=[]
            for x in xs:
                z=w*x
                C=(base(t,z)-w*lam*pos(h-z)**2)/w
                L=v*x-b/w
                A=max(C,L)
                assert C<=A and (z<t or L==A)
                dual+=C<L
                # Direct test of the whole left side of (420), including its knots.
                s=sig/(1+sig)
                opts=[F(j,8) for j in range(9)]+[x,h,min(z,F(1)),min(F(1),(m*x+s*h)/(m-1+s))]
                for y in opts:
                    if not 0<=y<=1:continue
                    value=y*y-s*pos(h-y)**2-m*pos(y-x)**2
                    assert value<=A
                    scalar+=1
                    tight+=value==A
                if x==1-t/m:assert A==1-m*(1-x)**2
                row.append(A)
                tested+=1
            d=[(r-l)/(y-x) for l,r,x,y in zip(row,row[1:],xs,xs[1:])]
            assert min(d)>=0 and max(d)<=v and d==sorted(d)
            if prev is not None:assert all(u<=z for u,z in zip(prev,d))
            prev=d
        # Test (571) with x unchanged as the weight variable a increases.
        for h,marks,extra in product([F(0),F(1,4),F(1,2)],((),(0,),(550,),(0,0),(0,550),(550,550)),(0,F(1,100),F(2,3))):
            y=F(len(marks),2)+extra
            prev=None
            for a in [F(j,32) for j in range(1,65)]+[F(4),F(32),F(2**30)]:
                deducted=sum(F(c,1000)*(base(t,a*F(i+1,2))-base(t,a*F(i,2)))/a for i,c in enumerate(marks))
                x=max((base(t,a*y)-w*lam*pos(h-a*y)**2)/a,v*y-b/a)-deducted
                assert (prev is None or prev<=x) and x<=v*(y-F(sum(marks),2000))
                prev=x;segments+=1
    print('rewards scalar tight strict_line scaled_rates',tested,scalar,tight,dual,segments,'PASS')
def compare():
    for i in ('tangent0','tangent2000','steep'):
        path=root/(i+'_45_3_38.txt')
        if not path.exists():return
        a=path.read_text().splitlines()
        val=int(a[-2].split()[-1])
        print(i,'W up x1e15',-(-val*10**15//2**128))
        if i=='tangent2000':previous=a[1:]
        if i=='steep':assert a[1:]==previous;print('old table reproduced PASS')
if __name__=='__main__':
    test()
    compare()
