"""Here: python3 -I -B -S code/kernel3.py
Upper bounds for the first-round kernel, with no independence between old primes.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from three import old,terms,up,sq,groupfee,a,native

def maxima(H,c):
    out={}
    for p,(h,g) in H.items():
        # Enumerate once in the given periods. The list for the second
        # coordinate is injective and h is the full common period.
        assert h%g==0
        U=[pow(3,2*i+c//2,p) for i in range(h)]
        V=[pow(5,2*i+c%2,p) for i in range(g)]
        assert len(set(U))==h and len(set(V))==g
        tab=[0]*p
        for x in U:
            for y in V:tab[(x+y)%p]+=1
        assert sum(tab)==h*g and max(tab)<=g and tab[0] in (0,g)
        assert (tab[0]==g)==(pow(3**(c//2)*5**(c%2),h,p)==p-1)
        out[p]=tab[0],max(tab[1:]),h*g
    return out

def envelopes(A):
    # One row per largest active old zero density, plus no zero.
    M={}
    for I in product((0,1),repeat=len(A)):
        s=d=F(0)
        for v,(z,n,h) in zip(I,A.values()):
            if v and z==0:break
            t=F(z if v else n,h)
            s+=t
            if v:d=max(d,t)
        else:
            M[d]=max(M.get(d,F(0)),s)
    # Independent closed form: before the first nonempty zero use only
    # nonzero bounds. Afterwards use the larger of the two sizes.
    out=[]
    for d in sorted(M,reverse=True):
        v=F(0)
        for z,n,h in A.values():
            v+=F(n if F(z,h)>d else z if z and F(z,h)==d else max(z,n),h)
        assert v==M[d]
        out.append((v,d))
    return out

def first(c):
    # Independently check (628). Starting from the bound with Z0 removed,
    # pay the admissible C<=127 on q=3 with a geometric sum instead.
    rest,main=terms()
    main-=native()[0]
    assert main==sq(F(20404069047770824390129,15950735949418990474845684723364134912))+a+groupfee[0]
    W=maxima(old(),c)
    return main,W,envelopes(W)
def current(main,t):
    return sq(F(3,4))*(main+t)+F(96*127,2**38)

def dec(main,M,t):
    B=current(main,t)
    nums=[]
    for v,d in M:
        x=v+B
        assert 0<x<1
        h=F(3,4)*(1-d)/(1-x) if x<=F(1,4) else 1-d/(4*x)
        l=F(3,4)/(1-x) if x<=F(1,4) else F(1)
        nums.append((max(F(3,4),h),l))
    return nums
if __name__=='__main__':
    for c in [1,2,3]:
        main,W,M=first(c)
        print('parity, (p, zero, max positive-target size, hg)',c)
        for k,v in W.items():print(k,*v)
        print('branches (A excluding new, d)',*(f'{s},{d}' for s,d in M))
        for k in (0,6,15,60,100,300):
            t=F(k,10000)
            z=dec(main,M,t)
            assert all(F(3,4)<=h<=l<=1 for h,l in z)
            if c in (1,2):
                assert z[-1][1]<1 and max(h for h,l in z)==z[-1][0]
            print('T x1e4, new, h and l up x1e15',k,up(current(main,t)),*(up(x) for pair in z for x in pair))
