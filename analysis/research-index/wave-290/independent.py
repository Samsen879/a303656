"""Exact independent controls for the signed cap, physical guards and two clocks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

here=Path(__file__).resolve().parent
tail=run_path(str(here/"independent_tail.py"))
ln=tail["ln"]
Q=tail["Z"]
GRID=10**20

def h(x):
    return max(min(x/4,F(171573,10**6)),1-1/x)

def prefix(k,L):
    q,r=divmod(L,k)
    return F(r*(k-r),k*L*L)

def bounds():
    T,r=F(13,5),F(137,200)
    assert h(T)==1-1/T and h(T*r)==1-1/(T*r)
    j=r*h(T*r)+h(T)+T*r*h(T*r)*h(T)
    assert j==r*T-1/T<F(7,5)
    assert 1+1/T<F(7,5) and F(9,4)/T<F(7,5)
    cases=set()
    for k1,k2,L1,L2 in product((1,2,3,5,8,14,19),(1,2,4,8,15,24),
                                (1,2,4,6,7,20,110),(1,2,5,8,14,25,100)):
        k=max(k1,k2)
        lam=max(F(1,L2),F(1,L1)/r)
        D1,D2=prefix(k1,L1),prefix(k2,L2)
        assert D1<=r*lam*h(k*r*lam) and D2<=lam*h(k*lam)
        if k*lam<=T:
            bound=D1+D2+k*D1*D2
            cases.add("Jensen")
        else:
            L,D=(L1,D1) if k1==k else (L2,D2)
            bound=D+F(2,k)
            cases.add("Young length < cycle" if L<k else "Young length >= cycle")
        assert bound<=F(7,5)*lam
    assert len(cases)==3
    print("exact normalized lemma",j,"large-cycle checks",1+1/T,F(9,4)/T,
          "coverage",sorted(cases),flush=True)

def check_fixed_point():
    Z=18*2**57
    H3,H5=35000**2,1000**2
    c=F(99,100)*F(693147,10**6)*2**63
    Clow=c/F(99,100)
    l2,u2=ln(F(2))
    lZ,uZ=ln(F(Z))
    K=F(167,500)*H3**2+F(49,100)*H5**2
    a,b=F(91,100)*c,F(621,1000)*c
    assert Z==2594073385365405696 and ln(F(H3))[0]>F(251,12)
    assert 61*l2+sum((F(1,9)**j/j for j in range(1,65)),F())<uZ
    for base,need in ((3,a),(5,b)):
        assert (c-ln(F(4))[1])/ln(F(base))[1]>need+4
    assert b/(a-3)<=F(137,200) and (a-3)/b>F(35,24)
    assert (b/(b-1))**6<F(101,100)
    for M,ratio in ((F(1,5),F(9,20)),(F(141,1700),F(27,40))):
        assert M*b/(b-1)<ratio and M<ratio
    assert 8*F(101,100)*F(141,1700)<F(27,40)
    assert 2**(63-13)>4*60011+400
    assert c>Z/2 and c>2*uZ+140 and c*c>9*Z
    assert lZ>40 and Z>=3**31 and Z<2**76
    assert F(1,420*40)+F(1,Z)<F(1,10000)
    assert F(10001,10000)+F(51,50)*(F(1,2**28)+F(76,2**38))<F(1001,1000)
    assert min(4*5**26,16*17**14)>H3 and 16*17**14>H5
    assert 5**26<=Z<5**27 and 17**14<=Z<17**15
    assert [pow(j,16,17**2) for j in (3,5)]==[171,205]
    assert pow(3,4,25)!=1 and [pow(j,8,17) for j in (3,5)]==[16,16]
    inflated=K/((Z-1)*lZ)
    assert 0<inflated<F(1,100)
    S=F(891,500)*(uZ+1/(2*lZ))/(1-inflated)
    Phi=F(50,9)*(F(3,2)*(S-lZ)+F(8,5))/c+F(325,108)*Z/c**2+F(775,72)*S/c**2
    assert 0<Phi<F(1,16)
    point=Clow/2-F(1001,1000)*Z-K-230*u2
    assert point>98699629864117382
    floor=lambda x:x.numerator//x.denominator
    for X in (F(100),F(301,3),F(201,2),F(302,3)):
        for shift in (0,1,4,12,28):
            assert (2*X-shift)-(X-shift)==X
            assert floor(2*X-shift)-floor(X-shift)==floor(2*X)-floor(X)
    print("fixed logarithmic slack floor",floor(point),"retained depths",26,14,flush=True)

def minor_lower():
    # A right-rectangle lower bound for the coefficient-one *majorant*.
    # Use upper roots and the larger denominator for the decreasing kernels.
    Z=Q
    A3,A5,B3,B5=F(167,500),F(49,100),F(3339,10000),F(4891,10000)
    H3,H5=35000**2,1000**2
    c3,c2=tail["cube_down"],tail["sqrt_down"]
    E=F(9999,10000)*Z
    scale=10**60
    total=0
    for j in range(28,108):
        width=F(2**j,64)
        for i in range(1,65):
            q=2**j+i*width
            u=max(H3,c2((q+B3*H3**2)/A3)+F(1,tail["GRID"]))
            v=max(H5,c2((q+B5*H5**2)/A5)+F(1,tail["GRID"]))
            m=max(u,v)
            joint=max(m,c3((q/F(391,100))**2)+F(1,tail["GRID"]))
            den=c3((m*joint)**2)+F(1,tail["GRID"])
            total+=int(scale*width/(E+q)*(1/(u*v)+F(12,5)/den))
    result=F(total,scale)*F(Z,Z-1)*F(10001,10000)/ln(F(Z))[1]
    ticks=int(result*10**24)
    assert ticks>=954032410 and ticks>243749979
    print("coefficient-one majorant lower ticks",ticks,
          "derived ceiling on uniform coefficient",str(F(243749979,ticks)),flush=True)

if __name__=="__main__":
    bounds()
    check_fixed_point()
    minor_lower()
