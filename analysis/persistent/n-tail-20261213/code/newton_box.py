#!/usr/bin/env python3
"""Here: python3 -I -B -S code/newton_box.py"""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unit_determinant import det
from rms_window import log

def dot(a,b):return sum(i*j for i,j in zip(a,b))
def sub(a,b):return tuple(i-j for i,j in zip(a,b))
def width(v,P):
    vals=[dot(v,a) for a in P]
    return max(vals)-min(vals)
def test(P):
    dif={sub(a,b) for a,b in product(P,repeat=2)}
    D,m,n=max((abs(det(a,b)),a,b) for a,b in product(dif,repeat=2))
    if not D:return 0
    # Search short primitive normals, including both axes. Minimality is
    # only needed to get k>=h, which is also tested separately.
    h,v=min((width((a,b),P),(a,b)) for a,b in product(range(-7,8),repeat=2)
            if gcd(a,b)==1)
    w=next(t for t in product(range(-7,8),repeat=2) if det(v,t)==1)
    x=next(a for a in dif if dot(v,a)==h)
    w=sub(w,tuple((2*dot(w,x)+h)//(2*h)*a for a in v))
    k=width(w,P)
    assert h<=k and h*k<=4*D and 2*abs(dot(w,x))<=h
    assert all(abs(dot(w,a)*h-dot(v,a)*dot(w,x))<=D for a in dif
               if any(sub(b,a) in P and dot(v,sub(b,a))==min(dot(v,c) for c in P) for b in P))
    M=(2*h+1)*(2*k+1)
    assert M<=36*D and 4*(M-(h+1)*(k+1))<=3*M
    for e in product(range(-4,5,2),repeat=2):
        W=max(abs(dot(m,e)),abs(dot(n,e)))
        A,B=det(e,w),det(v,e)
        assert h*abs(A)<=8*W and k*abs(B)<=8*W
        assert all(abs(dot(a,e))<=2*W for a in dif)
    return D

def rank(A):
    A=[row[:] for row in A]
    r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][j]),None)
        if i is None:continue
        A[r],A[i]=A[i],A[r]
        for i in range(r+1,len(A)):
            z=A[i][j]/A[r][j]
            A[i]=[a-z*b for a,b in zip(A[i],A[r])]
        r+=1
    return r

def line():
    U={F(3)**i*F(5)**j for i,j in product(range(-4,5),repeat=2)}
    pts=[(a,2-a) for a in U if 2-a in U]
    assert len(pts)==5
    for a,b in pts:
        mat=[[(x/a)**i*(y/b)**j for i,j in product(range(3),repeat=2)]
             for x,y in pts]
        assert rank(mat)==5
        assert all(a*r[3]+b*r[1]==2 for r in mat)
    # X+Y^2-2 and X-1 meet twice above X=1; the determinant has a double root.
    assert all(1+y*y==2 for y in [-1,1])
    # Test the exposed vertex rule for shifted product.
    for a,b in pts:
        c={(0,0):F(-2),(0,1):b,(1,0):a}
        for i,j in [(-2,-3),(0,-1),(-1,0),(1,1),(2,1)]:
            k=max(c,key=lambda t:dot(t,(i,j)))
            if sum(dot(t,(i,j))==dot(k,(i,j)) for t in c)>1:continue
            assert sum(sub((2*k[0],2*k[1]),t) in c for t in c)==1
    return len(pts)
def constants():
    X=10**6
    assert 3*(128+log(108)/log(4))<500
    # max of (1+2ln(4D)/ln3)^4 / D
    assert 4*log(8/log(3)) + log(4) -4+log(3)/2<log(2000)
    assert log(8*X)/log(2)+1<3*log(X)
    assert (16+2006**4)*(256*3+2000)<10**18
    assert 8*10**24*(2*10**18*120000+5100)*F(512,511)<10**49
    assert 10*F(2,5)==4 and 12*F(5,12)==5 and 12*F(1,12)==1
    assert 10*F(1,20)==F(1,2) and 10*F('.22')-F('1.15')>1
    assert 80*log(10)+40*log(10000)<10000/log(10000)
    assert 3*2**380<29*10000**29

if __name__=='__main__':
    assert __debug__
    data=[test(P) for n in (3,4) for P in combinations(product(range(3),range(4)),n)]
    data += [test([(x+t*y,y) for x,y in P]) for t in (-5,4)
             for P in combinations(product(range(3),repeat=2),3)]
    constants()
    print(len(data),data.count(0),max(data),'positive solutions',line())
