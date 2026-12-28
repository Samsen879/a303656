"""Here: python3 -I -B -S code/roundmass.py 4 1000000 16"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys,io,contextlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kernel3 import dec,current,a,first,sq
from signprice import setup,build,up,root,val
def bound(pay,main,choices,T,W0,W,Of,row,split,gate=None,outer_bill=None):
    base_bill=a if outer_bill is None else outer_bill
    assert 0<base_bill<=a
    A=base_bill+T
    assert 0<=T<=F(3,100) and 0<A<F(1,5)
    B=current(main-a,0)
    b=sq(F(4,3))*B
    v=F(1,5)/A-1
    H=[];Y=[]
    assert 1<=split<=512
    for i in range(split):
        lo=A*i/split;hi=A*(i+1)/split
        u=min(hi,max(lo,b/v))
        add=F(2,5)*A+2*b*u-v*u*u
        ratios=dec(main-a,choices,hi)
        assert all(F(3,4)<=h<=l<=1 for h,l in ratios)
        for r,(h,l) in enumerate(ratios):
            z0,z1,z2,z3,z4=pay(h,l,Of,row)
            assert 0<=W0<=W and z0==h*W
            if gate is not None:
                assert not W0 and len(ratios)==7
                z0=gate(W,r,h,T,current(main-a,hi))
            H.append(h)
            Y.append(add+z0+z1+z2+z3+z4+(1-h)*W0)
    return H,Y

def scheme(inputs,c,J,tag,split=16,cases0=None,seed=None,calc=build,reprice_half=False,native_cap=None,gate=None,outer_bill=None):
    ctx,front,cost,top=inputs
    with contextlib.redirect_stdout(io.StringIO()):
        main,_,cases=first(c)
    if cases0 is not None:
        assert all(u<=v and d==e for (u,d),(v,e) in zip(cases0,cases,strict=True))
        cases=cases0
    U=calc(ctx,c,J,cost)
    W0=F(0)
    op=lambda a:(root/('price'+a+'.txt')).read_text().splitlines()
    if c==1:
        r,=[r for r in op('filter3_38_6_44') if r.startswith('no3 ')]
        W0=F(int(r.split()[-1]),10**15)
        assert J==38 and tag.startswith('manyline_38_')
    else:assert c==2 and (tag.startswith('combined_') or tag in ('tangent0_48_12_50','bonus_49_12_50'))
    line,=[r for r in op(tag) if r.startswith('pay ') and int(r.split()[3])==c]
    j,k,cc,*v=map(int,line.split()[1:])
    assert cc==c and 38<=k<=j<=J
    W=F(v[0],10**15)
    for lift in (0,6):
        cfg=dict(lift=6,highrow=top) if lift else {}
        def trial(goal):
            H,Y=val(ctx,tag,c,j,W,[k]+v[:5],**cfg,override=U,front=front,kernel=(main,cases,W0),report=False,split=split,goal=goal,reprice_half=reprice_half,native_cap=native_cap,gate=gate,outer_bill=outer_bill)
            assert len(H)==len(Y)==split*len(cases)
            bound=max(Y)
            return bound,Y.index(bound),[max(Y[i::len(cases)]) for i in range(len(cases))]
        if seed is None:
            lo=-1;hi=301
            while hi-lo>1:
                m=(hi+lo)//2
                if trial(m)[0]<F(1,25):lo=m
                else:hi=m
        else:lo=seed[lift]
        B,I,Y=trial(max(0,lo))
        assert (lo>=0)==(B<F(1,25)), (c,J,lift,lo,up(B))
        print('price',c,J,lift,'T',lo,'1e15',up(B),'bin,branch',I//len(cases),I%len(cases),'all',*(up(y) for y in Y))
def main(stop,cut,split):
    inputs=setup(stop,cut)
    print('split',split,'initial old')
    for J in (46,47):scheme(inputs,2,J,f'combined_{J}_12_50',split)
    scheme(inputs,1,38,'manyline_38_15_50',split)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
