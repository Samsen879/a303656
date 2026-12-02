"""Positive residue-fibre row/column covers for the direct harmonic term."""

from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm

from balanced_fibre import signed_kernel
from finite_arithmetic import axis_clock,integer_availability,powers
from native_tail import type_info,typed_harmonic
from pair_input import valuations
from signed_tail import TYPES
from transfer_input import phase_tag

ROUND=2**32


def cover(left,right,heights,columns=False):
    """Nonnegative integer potentials, weighted by the actual limiting capacities."""
    n,m=len(left),len(right)
    u,v=[0]*n,[0]*m
    if columns:
        v=[max((a[j] for a in heights),default=0) for j in range(m)]
        return u,v
    levels=sorted({x for row in heights for x in row if x})
    previous=0
    for level in levels:
        adjacency=[sum(1<<j for j,w in enumerate(row) if w>=level) for row in heights]
        best=None
        for mask in range(1<<n):
            forced=0
            for i,bits in enumerate(adjacency):
                if mask>>i&1==0:
                    forced|=bits
            cost=sum(k for i,k in enumerate(left) if mask>>i&1) \
                +sum(k for j,k in enumerate(right) if forced>>j&1)
            candidate=cost,mask,forced
            if best is None or candidate<best:
                best=candidate
        _,selected,forced=best
        for i in range(n):
            if selected>>i&1:
                u[i]+=level-previous
        for j in range(m):
            if forced>>j&1:
                v[j]+=level-previous
        previous=level
    assert all(u[i]+v[j]>=w for i,row in enumerate(heights) for j,w in enumerate(row))
    return u,v


def marked_profile(typ,score,columns=False):
    assert all(x<=0 for row in score for x in row)
    f=type_info(typ)[0]
    M=lcm(f,120)
    h,p=axis_clock(3,M)
    j,q=axis_clock(5,M)
    assert h>=1 and j>=1 and p%4==q%2==0
    left={(c%4,pow(3,c,f)) for c in range(1,h+p)}
    c_cycles=Counter((c%4,pow(3,c,f)) for c in range(h,h+p))
    right={(d%2,pow(5,d,f)) for d in range(1,j+q)}
    d_cycles=Counter((d%2,pow(5,d,f)) for d in range(j,j+q))
    bins={}
    for parity,power in right:
        marked=defaultdict(dict)
        for c,a in left:
            marked[(a+power)%f][phase_tag(c,parity)]=c_cycles[c,a]
        bins[parity,power]=marked

    states={x for groups in bins.values() for phase in groups.values() for x in phase}
    loss={(x,y):(ROUND*(-signed_kernel(typ,score,(x,x),(y,y)))).__ceil__()
          for x,y in product(states,repeat=2)}
    assert all(k>=0 for k in loss.values())
    main=0
    head=0
    potentials={}
    for d,e in product(sorted(right),repeat=2):
        source,target=bins[d],bins[e]
        u_by_record,v_by_record={},{}
        for z in source.keys()&target.keys():
            A,B=source[z],target[z]
            x,y=sorted(A),sorted(B)
            matrix=[[loss[a,b] for b in y] for a in x]
            u,v=cover([A[a] for a in x],[B[b] for b in y],matrix,columns)
            u_by_record.update({(a,z):w for a,w in zip(x,u)})
            v_by_record.update({(b,z):w for b,w in zip(y,v)})
            main+=d_cycles[d]*d_cycles[e]*(sum(A[a]*w for a,w in zip(x,u))
                                           +sum(B[b]*w for b,w in zip(y,v)))
        for c,v3 in left:
            ux=phase_tag(c,d[0]),(v3+d[1])%f
            vy=phase_tag(c,e[0]),(v3+e[1])%f
            head=max(head,u_by_record.get(ux,0)+v_by_record.get(vy,0))
        potentials[d,e]=u_by_record,v_by_record
    tv=F(5,3)*(h-1+F(p,4))+5*(j-1+F(q,4))
    return F(main,ROUND*p*q*q),F(head,ROUND)*tv,potentials


def harmonic_charge(B,cutoff,typ,profile,transient):
    _,_,scalar=type_info(typ)
    mean,drift=profile[:2]
    assert 3**5<2**8 and 64*B<=15*(5*B-8)
    inv_C=F(8,5*B)+F(3,B**2)
    return scalar*typed_harmonic(typ,12,cutoff)*(inv_C*(mean+drift/B)+F(10,B**2)*transient)


def order_dominance(lo,hi,profile,Q):
    """Keep the predecessor's limiting and finite positive order envelope."""
    mean,drift=profile[:2]
    return all((Q/16-mean)*B+11*Q>=drift for B in (lo,hi))


def native_checks(score,profiles):
    X=F(723,4)
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        W=U-L
        C,D=len(powers(3,U))-1,len(powers(5,U))-1
        labels=[(c,d,3**c+5**d,phase_tag(c,d)) for c,d in product(range(C+1),range(D+1))
                if 3**c+5**d<=U]
        assert sorted(x for c,d,s,x in labels if s==28)==[28,52]
        assert any(s==6 and x==86 for c,d,s,x in labels)
        assert integer_availability(L,U,U)==1 and integer_availability(L,U,U+1)==0
        good=[(c,d,s,x) for c,d,s,x in labels if c and d]
        for r in (7,9,13,16,25,81,400):
            b,i,k=valuations(r)
            typ=min(b,4),min(i,2),min(k,2)
            f=type_info(typ)[0]
            order=axis_clock(3,r)[1]
            duals=profiles[typ][2]
            for d,e in product(range(1,D+1),repeat=2):
                source=[(s,x) for _,dd,s,x in good if dd==d]
                target=[(s,x) for _,dd,s,x in good if dd==e]
                u,v=duals[((d%2,pow(5,d,f)),(e%2,pow(5,e,f)))]
                physical=F(0)
                for (s,x),(t,y) in product(source,target):
                    if s==t or (s-t)%r:
                        continue
                    loss=-signed_kernel(typ,score,(x,x),(y,y))
                    assert 0<=loss<=F(u.get((x,s%f),0)+v.get((y,t%f),0),ROUND)
                    physical+=loss*F(integer_availability(L,U,max(s,t)),W)
                charge=F(sum(u.get((x,s%f),0) for s,x in source)
                         +sum(v.get((y,t%f),0) for t,y in target),ROUND)
                assert physical<=(F(C,order)+1)*charge

    # A positive graph with capacities 1 per vertex: shared rows matter.
    w=[[7,7],[0,0]]
    u,v=cover([1,1],[1,1],w)
    a,b=cover([1,1],[1,1],w,columns=True)
    assert sum(u)+sum(v)==7 and sum(a)+sum(b)==14
    u,v=cover([2,1],[1,1],w)
    assert 2*u[0]+u[1]+sum(v)==14
    # Same tag with incompatible compulsory residue, and a distinct active pair.
    t=3+25
    s=3**5+25
    other=3+625
    assert (t,s,other)==(28,268,628)
    assert phase_tag(1,2)==phase_tag(5,2)==phase_tag(1,4)==28
    assert (s-t)%16==0 and (other-t)%16!=0
    h=-signed_kernel((4,0,0),score,(28,28),(28,28))
    assert h>0
    x=F(other)+F(3,4)
    left,right=x//1,(2*x)//1
    assert integer_availability(0,left,s)==361
    assert integer_availability(left,right,s)==right-left
    # A real divisor beyond the prefix has positive weight in both physical cuts.
    r=(3**12-1)//80
    large=3**13+25
    assert r==6643 and (large-t)%r==0
    u,v=profiles[(0,0,0)][2][((0,0),(0,0))]
    assert 0<-signed_kernel((0,0,0),score,(28,28),(28,28))<=F(u[28,0]+v[28,0],ROUND)
    x=F(large)+F(3,4)
    assert integer_availability(0,x//1,large)==1
    assert integer_availability(x//1,(2*x)//1,large)==large+1
    print("Exact weighted cover duals, physical cuts, repeated labels and asymmetric capacity controls PASS.")
