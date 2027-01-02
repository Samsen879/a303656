"""Here: python3 -I -B -S code/angular.py | cmp - code/receipts/angular.txt"""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tdet import determinant

def constants():
    for b in range(64,1025):
        y=1<<b
        s=3*b
        t=512*s
        r=(1<<17)*y*y*b**3
        n=16*r*b**4
        m=16*b
        L=m*(n-1)+1
        assert L<=y**4 and 20*t*b<y and 8*s*32<t-2*b
        assert 60*t*b*b*y*y<r and 4*r*4*b**4==n and (18*n)%(b*b)==0
        assert 2**25*b**8<=y*y and (b+1)**8<4*b**8
        assert 2**14*y**5<y**6 and 128*s==384*b
        assert 2+4*L+1+4*L*y**5<y**10
        assert 2+4*L+1+2*L*y**5<y**10 and 8*b<y
        assert 150<y and 150*y**8<=y**b
        assert 2*b*b*4<3*y**10 and 1+68*b*b<=69*b*b
    print('constants checked 64..1024')

def mul(a,b):
    d=[0]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            d[j+k]+=x*y
    return d

def kernel(n,m):
    c=[1]
    for i in range(m):c=mul(c,[1]*n)
    L=len(c)
    norm=sum(x*x for x in c)
    assert norm*L>=n**(2*m)
    a=[F(x,norm) for x in mul(c,c[::-1])[L-1:]]
    assert a[0]==1 and all(0<x<=1 for x in a)
    rem=[0]*n
    for i in range(1-L,L):rem[i%n]+=a[abs(i)]
    # A constant coefficient vector in the cyclic ring vanishes at every
    # nontrivial nth root. The sum at 1 is known independently.
    assert len(set(rem))==1 and sum(rem)==F(n**(2*m),norm)
    return a

def T(x,L):
    z=[F(1),F(x)]
    for _ in range(2,L+1):
        z.append(2*x*z[-1]-z[-2])
    return z

def even(a,c):
    t=T(c,len(a)-1)
    return a[0]+2*sum(x*y for x,y in zip(a[1:],t[1:],strict=True))

def filters(a,Z):
    # q_j as a poly in Chebyshev basis of theta. Test both pole signs
    # coefficient by coefficient before substituting rational cosines.
    L=len(a)
    be=1/(Z+1/Z)
    w=[[F(0)]*L for j in range(L+1)]
    for j in range(L+1):
        for u,v in ((j,1),(j-1,-be),(j+1,-be)):
            if abs(u)<L:w[j][abs(u)]+=v*a[abs(u)]
    for sign in (1,-1):
        powers=[Z**(sign*j) for j in range(-L,L+1)]
        for k in range(L):
            assert not sum(x*w[abs(j)][k] for x,j in zip(powers,range(-L,L+1),strict=True))
    return w

def identity(n,m,Z):
    a=kernel(n,m)
    L=len(a)
    w=filters(a,Z)
    pole=F(7,11)
    c=[F(-1),F(0),F(3,5)]
    hv=[F(3,8),F(-2,9),F(7,15)]
    real=pole-sum(hv)
    atom=[T(x,L) for x in c]
    B=[pole*(Z**j+Z**(-j))/2-sum(z[j]*d for d,z in zip(hv,atom))
        for j in range(L+1)]
    assert B[0]==real
    counts=0
    for co in (-1,F(-3,5),0,F(1,2),F(4,5),1):
        t=T(co,L)
        q=[sum(x*y for x,y in zip(row,t)) for row in w]
        assert abs(1-q[0])<=2/(Z+1/Z) and max(map(abs,q))<=2
        left=-2*sum(x*y for x,y in zip(q[1:],B[1:],strict=True))
        right=q[0]*real+sum(x*even(q,y) for x,y in zip(hv,c))
        assert left==right
        for y in c:
            v=T(y,L)
            assert even(q,y)==(1-2*y/(Z+1/Z))*(1+2*sum(a[h]*v[h]*t[h] for h in range(1,L)))
        counts+=1
    return counts

def cyclic():
    checks=0
    for n,C in [(3,[1,F(-1,2),F(-1,2)]),(4,[1,0,-1,0]),
                (6,[1,F(1,2),F(-1,2),-1,F(-1,2),F(1,2)])]:
        for m in range(1,6):
            for offset in (-2,0,1):
                a=kernel(n,m)
                a[0]+=offset
                b=a[1:][::-1]+a
                sq=mul(b,b)
                rem=[0]*n
                rem[0]=1
                for j,x in enumerate(sq):rem[(j-len(b)+1)%n]+=x
                R=[[rem[(j-k)%n] for k in range(n)] for j in range(n)]
                assert determinant(R)==prod(1+even(a,F(c))**2 for c in C)
                checks+=1
    print('cyclic determinant/product',checks)

def badarcs():
    checks=0
    for n in range(3,51):
        for h in range(5*n):
            sel=[j for j in range(n) if min((h-5*j)%(5*n),(5*j-h)%(5*n))<5]
            assert len(sel)<=2
            checks+=1
    print('open arcs',checks)

if __name__=='__main__':
    constants()
    print('scalar reconstructions',sum(identity(n,m,F(Z)) for n,m,Z in
          product((3,4,5,6,9),(1,2,4),(2,3,128))))
    cyclic()
    badarcs()
    print('PASS')
