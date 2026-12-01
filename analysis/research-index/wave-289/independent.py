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

def check_lengths_and_box():
    Z=20*2**58
    c=F(99,100)*F(693147,10**6)*2**64
    Clow=c/F(99,100)
    l2,u2=ln(F(2))
    upperZ=5800000000000000000
    lowerZ=5700000000000000000
    assert lowerZ<Z<upperZ
    def K(h3,h5):
        return F(167,500)*h3**2+F(49,100)*h5**2
    a,b=F(91,100)*c,F(621,1000)*c
    for base,need in ((3,a),(5,b)):
        assert (c-ln(F(4))[1])/ln(F(base))[1]>need
    assert b/(a-3)<=F(137,200) and (a-3)/b>F(35,24)
    assert (b/(b-1))**6<F(101,100)
    for M,ratio in ((F(1,5),F(9,20)),(F(141,1700),F(27,40))):
        assert M*b/(b-1)<ratio and M<ratio
    assert 2**(64-13)>4*60011+400
    assert c>upperZ/2 and c>2*ln(F(upperZ))[1]+140 and c*c>9*upperZ
    assert ln(F(lowerZ))[0]>40 and lowerZ>=3**31 and upperZ<2**76
    assert ln(F(35000**2))[0]>F(251,12)
    assert F(1,420*40)+F(1,lowerZ)<F(1,10000)
    assert F(10001,10000)+F(51,50)*(F(1,2**28)+F(76,2**38))<F(1001,1000)
    assert min(4*5**26,16*17**15)>36000**2 and 16*17**15>2000**2
    assert 5**26<=lowerZ<upperZ<5**27 and 17**15<=lowerZ<upperZ<17**16
    assert [pow(j,16,17**2) for j in (3,5)]==[171,205]
    assert pow(3,4,25)!=1 and [pow(j,8,17) for j in (3,5)]==[16,16]
    inflated=K(36000**2,2000**2)/((lowerZ-1)*ln(F(lowerZ))[0])
    assert 0<inflated<F(1,100)
    S=F(891,500)*(ln(F(upperZ))[1]+1/(2*ln(F(lowerZ))[0]))/(1-inflated)
    Phi=F(50,9)*(F(3,2)*(S-ln(F(lowerZ))[0])+F(8,5))/c+F(325,108)*upperZ/c**2+F(775,72)*S/c**2
    assert 0<Phi<F(1,16)
    box=Clow/2-F(1001,1000)*upperZ-K(36000**2,2000**2)-230*u2
    point=Clow/2-F(1001,1000)*Z-K(36000**2,1000**2)-230*u2
    assert box>26353073229777127 and point>61788292672508012
    assert u2*2**63/F(9999,10000)<6394000000000000000
    print("fixed and box logarithmic slack (floors)",point.numerator//point.denominator,
          box.numerator//box.denominator,"retained depths",26,15,flush=True)

def order(a,m):
    u,k=a%m,1
    while u!=1:
        u=u*a%m
        k+=1
    return k

def two_clock():
    p=5786578514136268801
    factors=(2,3,5,7,41,163)
    assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in factors)
    assert p-1==2**39*3**2*5**2*7*41*163
    assert pow(11,p-1,p)==1 and all(gcd(pow(11,(p-1)//q,p)-1,p)==1 for q in factors)
    # Complete order of 11 gives p-1 distinct units, hence p is prime.
    for a,k in ((3,(p-1)//2),(5,(p-1)//16)):
        assert pow(a,k,p)==1 and all(pow(a,k//q,p)!=1 for q in factors)
        assert k%50400==0
    assert p>Q and (p-1)//2>36000**2 and (p-1)//16>1000**2
    x=F(31,25)
    for j in (13,17,29,37,41,61,73,97,113):
        for b,anchor in ((3,(p-1)//2),(5,(p-1)//16)):
            assert anchor%order(b,j)==0
        x*=1+F(1,j)
    assert all(((p-1)//2)%order(3,5**i)==0 for i in (1,2))
    assert x==F(103633218049536,64127898115385)>F(202,125)
    p,n=19,13
    k3,k5,R=(order(3,n)//gcd(order(3,n),order(3,p)),
              order(5,n)//gcd(order(5,n),order(5,p)),
              order(3,5)//gcd(order(3,5),order(3,p)))
    assert (k3,k5,R)==(1,4,2)
    print("two-clock exact example",k3,k5,R,"large-prime lower coefficient",x,flush=True)

def minor_lower():
    # A right-rectangle lower bound for the coefficient-one *majorant*.
    # Use upper roots and the larger denominator for the decreasing kernels.
    Z=Q
    A3,A5,B3,B5=F(167,500),F(49,100),F(3339,10000),F(4891,10000)
    H3,H5=36000**2,1000**2
    c3,c2=tail["cube_down"],tail["sqrt_down"]
    E=F(9999,10000)*Z
    scale=10**60
    total=0
    for j in range(28,108):
        width=F(2**j,160)
        for i in range(1,161):
            q=2**j+i*width
            u=max(H3,c2((q+B3*H3**2)/A3)+F(1,tail["GRID"]))
            v=max(H5,c2((q+B5*H5**2)/A5)+F(1,tail["GRID"]))
            m=max(u,v)
            joint=max(m,c3((q/F(391,100))**2)+F(1,tail["GRID"]))
            den=c3((m*joint)**2)+F(1,tail["GRID"])
            total+=int(scale*width/(E+q)*(1/(u*v)+F(12,5)/den))
    result=F(total,scale)*F(Z,Z-1)*F(10001,10000)/ln(F(Z))[1]
    ticks=int(result*10**24)
    assert ticks>549000000
    assert F(743408440,ticks)<F(1354,1000)
    print("coefficient-one majorant lower ticks",ticks,
          "derived ceiling on uniform coefficient",str(F(743408440,ticks)),flush=True)

if __name__=="__main__":
    bounds()
    check_lengths_and_box()
    two_clock()
    minor_lower()
