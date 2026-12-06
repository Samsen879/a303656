#!/usr/bin/env python3
"""Check the frozen literal marker as input, using a Walsh energy basis.

No proposal repair or previous verifier is imported.  The exact table is a
definition of the chosen physical function.  All 7,200 actual shared-clock
profile boxes, means, eight energy prices and the NEW endpoint length guard
are independently recomputed.
"""
from fractions import Fraction as F
MEAN=F(6504068,6868085)
ALLOC=[475707386584965978,60652662145780972,211761121222817181,23158172197315668,
       139068057116048156,14409152168025949,68729533274827529,6513915290218567]
RHO=[F(8,17)*d/5**e for d in (F(1),F(1,10),F(1,20),F(1,40)) for e in (0,1)]


def gaussian_counts(q):
    squares=[0]*q
    for n in range(q):
        squares[n*n%q]+=1
    return [sum(squares[x]*squares[(r-x)%q] for x in range(q)) for r in range(q)]


def walsh_energies(table):
    # Orthogonal Walsh masks on the low three bits of the lift k.  Masks with
    # 2^(j-1)<=mask<2^j span exactly the dyadic j-detail space.
    values=[F() for _ in range(8)]
    for mask in range(8):
        detail=mask.bit_length()
        coeff=[[sum(((-1 if (mask&k).bit_count()%2 else 1)*table[k][x][y]
                     for k in range(8)),F())/8 for y in range(17)] for x in range(5)]
        average=[sum((coeff[x][y] for x in range(5)),F())/5 for y in range(17)]
        zero=sum((v*v for v in average),F())/17
        allx=sum((v*v for row in coeff for v in row),F())/85
        assert allx>=zero
        values[2*detail]+=zero
        values[2*detail+1]+=allx-zero
    literal=sum((v*v for a in table for row in a for v in row),F())/680
    assert sum(values,F())==literal
    return values


def run(defined, c_lower):
    assert F(defined['mean'])==MEAN
    assert sum(ALLOC)==10**18
    lookup={tuple(h['history']):h['marks'] for h in defined['histories']}
    assert len(lookup)==180
    n64=gaussian_counts(64)
    n8=[F(n,8) for n in gaussian_counts(8)]
    C2=Sigma=F()
    rows=[]
    actual_fibers=0
    for c0 in (0,1):
        for d0 in range(18):
            axis3=[(pow(3,c0+2*u,64),pow(3,c0+2*u,5),pow(3,c0+2*u,17)) for u in range(8)]
            axis5=[(pow(5,d0+18*v,64),pow(5,d0+18*v,17)) for v in range(8)]
            clock=[((r3+r5)%64,x3,(y3+y5)%17) for r3,x3,y3 in axis3 for r5,y5 in axis5]
            marked={pow(3,c0,5),(-pow(3,c0,5))%5}
            for r8 in range(8):
                kap=n8[(r8-pow(3,c0,8)-pow(5,d0,8))%8]
                if not kap:
                    continue
                marks=lookup.pop((c0,d0,r8))
                assert len(marks)==40 and all(len(row)==17 for row in marks)
                centered=[[[F() for _ in range(17)] for _ in range(5)] for _ in range(8)]
                for k in range(8):
                    for x in range(5):
                        frequencies=[0]*17
                        for shift,x3,y in clock:
                            frequencies[y]+=n64[(r8+8*k-shift)%64]*(1+(x==x3))
                        total=sum(frequencies)
                        assert total==4096*kap*(1+F(x in marked,2))
                        tau=[F(n,total) for n in frequencies]
                        assert sum(tau)==1 and max(tau)<=F(1,4)
                        b=list(map(F,marks[5*k+x]))
                        assert sum(b)==17*MEAN
                        assert all(1/(1+t)<=v<=1-F(4,5)*t for v,t in zip(b,tau))
                        b5=F(2,3) if x in marked else F(1)
                        centered[k][x]=[b5*(v-MEAN) for v in b]
                        assert sum(centered[k][x])==0
                        actual_fibers+=1
                energies=walsh_energies(centered)
                coupled=sum((rho*en/F(a,10**18) for rho,en,a in zip(RHO,energies,ALLOC)),F())
                C2=max(C2,coupled)
                Sigma=max(Sigma,sum(energies,F()))
                rows.append({'history':[c0,d0,r8],'energies':list(map(str,energies)),'coupled':str(coupled)})
    assert not lookup and actual_fibers==7200 and len(rows)==180
    factor=F(81565607,5000000000)
    c=F(99,100)*F(c_lower)
    b=F(3,5)*c
    shortening=(b/(b-1))**6
    assert shortening>1+F(1,10**18)  # the old convenient guard is false here
    assert C2*shortening<factor*factor
    assert Sigma<F(816553554993,10**15)
    out={'status':'exact literal marker independently validated at frozen new endpoint',
          'histories':180,'fibers':7200,'C2':str(C2),'Sigma':str(Sigma),
         'factor':str(factor),'length_inflation':str(shortening),
         'new_length_factor_margin':str(factor*factor-C2*shortening),
         'C_lower':c_lower,'rows':rows}
    return out
