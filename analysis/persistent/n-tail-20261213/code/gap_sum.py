#!/usr/bin/env python3
"""After code/gap_cert.cpp: python3 -I -B code/gap_sum.py .work/gap32.txt"""
from fractions import Fraction as F
from math import gcd,isqrt,ceil
from pathlib import Path
import sys

S=2**25
K=2**23*(S+7)**2
start=287
unit=10**15
c=F(227,128)
factor=F(491,250)


def root(f):
    v=F(isqrt(int(f*unit**2))+1,unit)
    assert (v-1/F(unit))**2<=f<v**2
    return v


def verify_small():
    # Direct rational series, using smaller scales than the final GMP certification.
    def A(b,n):
        return sum(F(2,(2*j+1)*b**(2*j+1)) for j in range(n))
    x,y,z=[A(t,192) for t in [17,31,161]]
    for b in [17,31,161]:
        for p in [1,2,7,21,63,127,300]:
            d=(b*b).bit_length()-1
            n=(p+d+1)//d
            v=A(b,n)
            assert n<=192 and b**(2*n)>2**p
            assert (A(b,192)-v)*2**p<1
            # Independent recurrence for the scaled numerator and denominator.
            P,Q=0,1
            for j in range(n):
                P,Q=P*b*b*(2*j+1)+Q,Q*(2*j+1)
            assert v==F(2*b*P,Q*b**(2*n))
    tol=F(1,2**400)
    assert abs(8*x+3*y-3*z-A(2,224))<tol
    # log 5 = log(5/4) + 2 log 2
    assert abs(12*x+4*y-5*z-A(9,224)-2*A(3,224))<tol
    # Gap transfer at the bottom of an explicit small test (D=1..3).
    L3,L5=8*x+3*y-3*z,12*x+4*y-5*z
    l3,l5=[F(int(u*2**180),2**180) for u in (L3,L5)]
    for D in [1,2,3]:
        u,v,r,s=0,1,1,0
        q=l5/l3
        target=3**(D+6)
        while r<=target:
            z=int(q)
            u,v,r,s=r,s,u+z*r,v+z*s
            q=1/(q-z)
        a,b=r,s
        assert gcd(a,b)==1
        while abs(a*l3-b*l5)>=F(1,3**(D+10)):
            z=int(q)
            u,v,r,s=r,s,u+z*r,v+z*s
            q=1/(q-z)
            a,b=r,s
        assert 3**(D+6)<a<3**(D+30)
        for j in range(1,512*3**D+1):
            i=round(j*l5/l3)
            if i>512*3**D: continue
            assert abs(i*l3-j*l5)>F(1,2*a)+F(i+j,2**179)
    print("integer series and small determinant transfer PASS")


def verify(path):
    A=start
    sections=[]
    assert 2*386*512<3**20 and 512<3**6 and 512*2<3**10
    assert 288**500<3**(9*288) and 9*288>500 and K>2**34
    assert 3**start>=2**17
    if path:
        lines=Path(path).read_text().splitlines()
        assert lines[0]=="D bits_a bits_b guaranteed_gap_bits a_mod b_mod"
        rows=[tuple(map(int,s.split())) for s in lines[1:]]
        # File summarizes the independent exact checks in gap_cert.cpp.
        # The small residues alone are not certificates of the log inequalities.
    while True:
        D=min((A-50)//2,S)
        assert A>=2*D+50
        if path:
            d,m,n,z,r,s=rows[len(sections)]
            assert d==D and m>=n>0 and z>0 and 0<=r<1000000007 and 0<=s<1000000007
        sections.append((A,D,root(F(D,A*(A+D)))))
        A+=D
        if D==S:break
    if path: assert len(rows)==len(sections)
    assert A==101521867 and K<2**47*A
    assert 47*F(7,10)<33
    first=c*sum(t for a,d,t in sections)
    middle=c*(33+F(S,A))*root(F(1,S))
    last=768*root(root(F(1,K)))
    t=F(1,2*start**2)
    total=(first+middle+last+t)/factor
    print("blocks",len(sections),"A",A,"S",S,"K",K,"input",path or "symbolic")
    print("upward x10^12",*[ceil(x*10**12) for x in (first,middle,last,t,total,F(4,3)*total**2)])
    assert total<F(1795,10000)<F(18,100)
    rest=middle+last
    tabs=[]
    for a,d,w in reversed(sections):
        rest+=c*w
        bd=(rest+F(1,2*a*a))/factor
        tabs.append((a+1,ceil(10**9*bd),ceil(10**9*F(4,3)*bd**2)))
    print("suffixes k>=, mass and (11) upward x10^9")
    for line in reversed(tabs): print(*line)
    assert min(m for a,m,e in tabs if a<=10**6)<10**7
    assert F(4,3)*(total+F(4,129140163))**2 < F(43,1000)
    return total

if __name__=="__main__":
    assert __debug__
    verify_small()
    verify(sys.argv[1] if len(sys.argv)>1 else None)
