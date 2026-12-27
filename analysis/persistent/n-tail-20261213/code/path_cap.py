#!/usr/bin/env python3
"""Here: python3 -I -B -S code/path_cap.py"""
from fractions import Fraction as F
from math import lcm,prod,isqrt
from collections import Counter,defaultdict
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from rms_window import log

def test(panel,c,z,B,st):
    # Ordinary sets are the true fixed-target fibres. Force one new cell
    # depending on the complete past, including blocks omitted from a projection.
    top=defaultdict(list)
    for p in panel:
        h,g=fk.periods(p);d=lcm(h,g)
        a=set(fk.fibre(p,c,(3**c[0]+5**c[1]+z-1)%p if z else 0))
        top[max(fac(d))].append((h,g,a))
    L=lcm(*(lcm(*fk.periods(p)) for p in panel))
    S=sorted(fac(L))
    assert all(e==1 for e in fac(L).values())
    paths=[(0,0,F(1),F(0),False,(),F(0))]
    N=1
    for q in S:
        out=[]
        for x,y,prob,s,stopped,caps,pr in paths:
            cells=[(x+i*N,y+j*N) for i,j in product(range(q),repeat=2)]
            bad={a for a in cells if any((a[0]%h,a[1]%g) in A for h,g,A in top[q])}
            t=F(len(bad),q*q)
            s+=t*t
            stopped=stopped or s>B
            if stopped:bad.clear()
            C={cells[(x*3+5*y+z)%(q*q)]}
            U=C|bad
            f=F(len(C),q*q);u=F(len(U),q*q);delta=F(1,3)
            cap=1/(1-min(delta,u))
            l=F(0) if u<=delta else (u-delta)/((1-delta)*(u-f))
            nxt=F(0)
            for a,b in cells:
                ratio=0 if (a,b) in C else (l if (a,b) in U else cap)
                nxt+=ratio
                if ratio:
                    out.append((a,b,prob*ratio/(q*q),s,stopped,caps+(cap,),pr+(0 if stopped else t*t)))
            assert nxt==q*q
            st['histories']+=1
            st['off']+=stopped
            st['fractional']+=l>0
        paths=out;N*=q
    assert sum(p for a,b,p,*_ in paths)==1
    stopprob=sum(p for a,b,p,s,f,C,d in paths if f)
    assert stopprob*B<=sum(p*s for a,b,p,s,f,C,d in paths)
    assert all(d<=B for a,b,p,s,f,C,d in paths)
    st['partial stop']+=0<stopprob<1
    for mask in range(1<<len(S)):
        I=[i for i in range(len(S)) if mask>>i&1]
        m=prod(S[i] for i in I)
        dens=Counter();upper=Counter()
        for a,b,p,s,f,C,d in paths:
            k=(a%m,b%m)
            dens[k]+=m*m*p
            upper[k]=max(upper[k],prod(C[i] for i in I))
        assert all(dens[k]<=upper[k] for k in dens)
        st['projections']+=1
        st['fibres']+=len(dens)

def constants():
    assert log(F(3,2))<F(5,12)
    assert F(1,25000)+F(1,5000)+F(1,2**22)<F('.000241')
    assert F(5,4)*F('.000241')+F('.001')<log(F('1.002'))
    assert 20*20==4*F('.001')*100000
    assert F(1,25000000)+F(1,2**22)+F(1,2**26)<F('.00000030')
    assert F(5,4)*F('.00000030')+F('0.0000001')<F(1,2**21)
    assert 20*20==4*F('0.0000001')*10**9
    assert F(1,6)+F(1,20)+F(1,5000)+F(1,25000)+F('.219')/2<F(1,3)
    assert F(1,5000)+F(1,25000)+F('.999')/4<F(1,4)
    assert F(3,2)<4*F(1,2**22)*2048**2
    assert 2*(F('.044')+F('.000015'))<F('.089')
    assert F('.798137')+F('.044')/F('.219')+F('.000015')+F('.089')/256+F(1,4096)<1
if __name__=='__main__':
    assert __debug__
    constants()
    s=Counter()
    for c,z,B in product(fk.CLASSES,(0,1),(F(1,100),F(1,5),F(1))):
        test((7,11,31,43,71,211),c,z,B,s)
    print(s)
