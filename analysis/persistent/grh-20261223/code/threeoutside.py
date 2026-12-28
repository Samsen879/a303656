"""Here: python3 -I -B -S code/threeoutside.py
Conditional first-round costs before and after restricting the second round.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linefive import lines,local,fk,up
from oldjoint import tables,D,P,win
def mask(p):
    h,g=fk.periods(p)
    assert 81%h==27%g==0
    M=[0]*(p+1)
    for i in range(81):
        for j in range(27):
            z=(3*pow(9,i,p)+pow(25,j,p))%p
            M[z]|=1<<(27*i+j)
    assert sum(k.bit_count() for k in M)==win
    return M
def test():
    A,R,cases=tables(2)
    assert len(A)==6 and len(cases)==7
    # p as the target is absence. At d=1/81 the third prime must take zero.
    masks=[mask(p) for p in P[:3]]
    triples=[x|y|z for x,y,z in product(*(t[1:] for t in masks))]
    forced=[x|y|masks[2][0] for x,y in product(masks[0][1:],masks[1][1:])]
    sizes=[x.bit_count() for x in triples]
    assert len(triples)==7*19*163
    assert [q[0] for q in A]==list(P)
    assert [z*scale for p,z,w,scale in A]==[1594323,531441,59049,19683,6561,243]
    assert [D*d for _,d in cases]==[1594323,531441,59049,19683,6561,243,0]
    # Histograms for the last primes, retaining the full upper bound at 39367.
    tails={}
    for p,_,_,sc in A[3:5]:
        h,g=fk.periods(p)
        t,n=local(p,h,g,1,[(0,0)])
        assert n*sc==D
        tails[p]=t
    for m in (3,9,27):
        maxs=[0]*10
        for k,C in lines(m):
            points=[pt for c in C for pt in c]
            assert len(set(points))==m
            E=sum(1<<(27*i+j) for x,y in points for i in range(x,81,m) for j in range(y,27,m))
            assert E.bit_count()*m==win
            w=[(x&E).bit_count() for x in triples]
            # (mu(T) - lambda mu(T|line)) * D, lambda = 3/4 or 9/16.
            parts=[F(D//win,16)*max(16*r-u*m*v for r,v in zip(sizes,w)) for u in (12,9)]
            force=[F(D//win,16)*max(16*x.bit_count()-u*m*(x&E).bit_count() for x in forced) for u in (12,9)]
            tail=[0]*5
            for p,z,y,sc in A[3:]:
                if p!=P[-1]:
                    h,g=fk.periods(p)
                    t,n=local(p,h,g,m,points)
                    assert n*m*sc==D
                    counts=[(tails[p][i]-t[i])*sc for i in range(p)]
                    assert min(counts)>=0 and sum(counts)*m==D*(m-1) and counts[0]<=z*sc
                    zz=counts[0];yy=max(counts[1:])
                else:zz=z*sc;yy=y*sc
                for l,(_,d) in enumerate(cases[2:]):
                    tail[l]+=yy if z*sc>d*D else zz if z*sc==d*D else max(zz,yy)
            vals=[((a if j else f)+b)/D for a,f in zip(parts,force) for j,b in enumerate(tail)]
            assert all(-F(3,4)<=r<F(1,5) for r in vals) and all(x<=y for x,y in zip(vals,vals[5:]))
            maxs=list(map(max,vals,maxs))
            print('three',m,k,*map(up,vals))
        print('max',m,*map(up,maxs))
if __name__=='__main__':test()
