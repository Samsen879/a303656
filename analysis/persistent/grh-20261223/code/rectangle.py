"""Here: python3 -I -B -S code/rectangle.py
Enumerate arbitrary survivor subsets in two columns, exact scaled integers.
"""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from combinedparam import w,slope,wt
def test():
    a=b=F(0)
    for p in (101,401,1001,3001,9974):
        z=w(p)/wt(p);h=slope(p)/w(p)
        assert a<=z<=1 and b<=h
        a=z;b=h
        print('from, w/w_old, v/w',p,z,h)
    # One equal mark has mass 1. V(x)=g*(x^2-(x-h)_+^2), h on grid 1/8.
    n=6
    choices=[[i+1 for i in range(n) if mask>>i&1] for mask in range(1<<n)]
    total=strict=eq=0
    prior=[0]*(2*n+1)
    for e in range(0,16*n+2):
        def v(i):return (8*i)**2-max(0,8*i-e)**2
        r=[0,0]+[v(i)-2*v(i-1)+v(i-2) for i in range(2,2*n+1)]
        assert all(r[i]>=prior[i] and r[i]>=0 for i in range(2,2*n+1))
        assert all(r[i]>=r[i+1] for i in range(2,2*n))
        prior=r
        for A,B in product(choices,repeat=2):
            z=sum(v(i)-v(i-1) for i in A+B)+sum(r[i+j] for i in A for j in B)
            actual=v(len(A)+len(B))
            assert z>=actual
            if A==list(range(1,len(A)+1)) and B==list(range(1,len(B)+1)):
                assert z==actual;eq+=1
            strict+=z>actual;total+=1
    print('survivor pairs, strict, prefix equality',total,strict,eq)
    # Independently check the group endpoint and mass monotonicity, including signed cuts.
    count=0
    for p in (101,401,1001,3001,10007):
        t=slope(p)/2;v=2*t
        bd=t*t-w(p)*(1-t)**2
        shift=[F(0)] if p<10007 else [F(0),F(122,1000),-F(11,5)*F(122,1000)]
        for l,r in product(range(5),repeat=2):
            L=F(l,8);R=F(r,8);z=L+R
            for (b1,b2,b3),extra in product(((0,0,0),(0,0,1),(0,1,1),(1,1,1)),shift):
                last=last2=None
                x,y,g=[F(55,100)*s+extra for s in (b1,b2,b3)]
                for a in map(lambda k:F(k,8),range(1,81)):
                    def f(u):return ((a*u)**2-max(0,a*u-t)**2)/a
                    cut=g*f(z)-(g-x)*f(L)-(g-y)*f(R)
                    net=f(z)-cut
                    other=v*z-bd/a-cut
                    assert net>=0 and (last is None or net>=last and other>=last2)
                    last,last2=net,other
                    count+=1
    print('price checks',count)
if __name__=='__main__':test()
