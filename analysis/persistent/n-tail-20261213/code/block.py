#!/usr/bin/env python3
"""Replay here with python3 -I -B code/block.py"""
from fractions import Fraction as F
from math import comb,gcd,isqrt,lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from log_gap import log_int


def constants():
    for a,T in [(1,226),(2,319)]:
        assert F(97,96)*8385<F(T*T,6*a)
        assert F(T,a)<=256
    assert 386*256<2**17
    assert F(2**23)-2**22*F(11,10)**2>2**20
    assert F(9,8)<4
    assert F(7,10)*10 < F(11,10)*7
    assert F(53,63)**4 > F(1,2) # (1-10/63)^4>1/2
    assert F(1017,1000)**2 > F(32,31)
    for n,c in [(320,1080),(227,768)]:
        assert F(33,32)*F(n,128)*64*F(1017,1000)*F(63,10)<c
    for D in [1,2,3,9,24,32,33,100,256,1024,32768]:
        Z=isqrt((9**(D+1)-9)//8-1)+1
        assert Z<=2*3**D
        B=256*Z
        l=log_int(2*B,30)[1]
        assert l<F(11,10)*(D+7)
        A=2**23*(D+7)**2
        assert F(A)-2**22*l*l>log_int(386*B,30)[1]
    for K in [2**34,2**34+1,2**50-1,2**60,10**60]:
        D=isqrt(K)//4096
        assert D>=32 and 2**23*(D+7)**2<=K-1
        assert (4096*32*D)**2>=31**2*K
        assert 32*D*((K+D-1)//D)<=33*K
    print("row count, separation, rounding, dyadic constants PASS")


def kernel(cells):
    # Separate residue boxes, then use Hasse coefficients in the two *quotients*.
    dim=sum(r*s*m*(m+1)//2 for r,s,m,z in cells)
    support=[]
    d=0
    while len(support)<=dim:
        support.extend((d-3*v,v) for v in range(d//3+1))
        d+=1
    pivots={}
    for r,s,m,z in cells:
        for a in range(r):
            for b in range(s):
                inds=[k for k,(u,v) in enumerate(support) if u%r==a and v%s==b]
                for i in range(m):
                    for j in range(m-i):
                        row={k:F(comb(support[k][0]//r,i)*comb(support[k][1]//s,j)) for k in inds}
                        row={k:t for k,t in row.items() if t}
                        while row:
                            p=min(row)
                            c=row[p]
                            if p not in pivots:
                                pivots[p]={k:t/c for k,t in row.items()}
                                break
                            for k,t in pivots[p].items():
                                w=row.get(k,0)-c*t
                                if w: row[k]=w
                                elif k in row: del row[k]
    free=next(i for i in range(len(support)) if i not in pivots)
    sol={free:F(1)}
    for p in sorted(pivots,reverse=True):
        sol[p]=-sum((sol.get(k,0)*t for k,t in pivots[p].items()),F(0))
    den=lcm(*(x.denominator for x in sol.values()))
    return {support[k]:int(t*den) for k,t in sol.items() if t},dim,len(pivots)


def test(x,y,cells):
    P,dim,rk=kernel(cells)
    N=sum(t*pow(x,u)*pow(y,v) for (u,v),t in P.items())
    assert P and N
    prod=1
    for r,s,m,z in cells:
        assert gcd(z,prod)==1 and (x**r-1)%z==0 and (y**s-1)%z==0
        prod*=z**m
        # Independent actual derivative test on both axes before evaluation.
        for i in range(m):
            for j in range(m-i):
                byres={}
                for (u,v),t in P.items():
                    key=(u%r,v%s)
                    byres[key]=byres.get(key,0)+t*comb(u,i)*comb(v,j)
                assert not any(byres.values())
    assert N%prod==0
    print("rows,rank,terms,bits of product, bits of value",dim,rk,len(P),prod.bit_length(),N.bit_length())


def test_native():
    assert pow(-3,27,109)!=1 and pow(9,27,109)==1 and 109%4==1
    for base in [9,-3]:
        test(base**3,25**3,[(1,1,5,7),(3,3,3,19),(9,9,1,109 if base==9 else 1)])
        test(base**81,25**81,[(1,1,4,163),(3,3,2,487),(9,9,1,1459)])
    test(9,25,[(3,3,7,7),(9,9,1,19)])
    test(9**5,25**5,[(3,5,3,gcd(9**15-1,25**25-1)),(5,1,2,1)])
    test(9**9,25**9,[(3,1,7,19),(1,3,6,7),(3,3,1,109)])
    test(9**57,25**57,[(3,3,4,19**2),(1,1,1,7)])
    # Composite, nonsquarefree moduli can sit in both coordinates unequally.
    test(9**171,25**171,[(1,2,4,7*19**2),(3,3,2,109)])
    print("native tests PASS")


if __name__=="__main__":
    assert __debug__
    constants()
    test_native()
