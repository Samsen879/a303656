"""Here: python3 -I -B -S code/signprice.py 3 1000000"""
import sys,contextlib,io,csv
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kernelprice3 import make,first,dec,val,root,up,norms,load,exact
from polarprice import reprice
from signvar import parts
from nonzeroparts import S,A,rows,sq
def setup(stop,cut):
    with contextlib.redirect_stdout(io.StringIO()):
        ctx=make()
        sm,v=reprice(256,[stop],'sign')
        cost=parts(cut,False)
        m=load(255255,251)
        row=[min(x,y) for x,y in zip(m,exact(4)[38])]
    U,small,span,_=ctx[1]
    assert len(U)==len(cost)==31 and len(sm)==len(v)==len(small)==4
    for c in range(4):
        assert sm[c]<=small[c]
        assert all(v[c][s]<=span(c,s,s+1) for s in range(2,30))
    print('prefix stop, small-product cap',stop,cut)
    return ctx,(sm,v),cost,row

def build(ctx,c,J,cost):
    # Only replace the terms before the last band.  Recover M from the ORIGINAL integer table.
    with contextlib.redirect_stdout(io.StringIO()):
        U=norms(ctx,c,J,False)
    a=list(rows(root/'nonzeroparts_mean.csv'))[10:]
    b=list(rows(root/f'rotmean_{c}_{J}.csv'))[2:-1]
    v=list(rows(root/'nonzeroparts_var.csv'))[1][1:-1]
    for s in range(3,30):
        M=F(min(a[s][3],b[s][3]),A*A)
        assert U[s]==sq(M+F(v[s],S))
        new=sq(M+cost[s])
        assert 0<new<=U[s]
        U[s]=new
    return U

def run(setup0,c,J,tag,t0=None,use_kernel=True,calc=build,reprice_half=False):
    ctx,front,cost,top=setup0
    with contextlib.redirect_stdout(io.StringIO()):
        if use_kernel:main,_,cases=first(c)
    U=calc(ctx,c,J,cost)
    W0=F(0)
    op=lambda a:(root/('price'+a+'.txt')).read_text().splitlines()
    if t0 is not None:
        r,=[r for r in op(t0) if r.startswith('no3 ')]
        W0=F(int(r.split()[-1]),10**15)
        assert c==1 and J==38 and t0=='filter3_38_6_44'
    if use_kernel:
        assert (c==1 and W0>0) or (c==2 and not W0)
        kernel=main,cases,W0
    else:kernel=None
    line,=[r for r in op(tag) if r.startswith('pay ') and int(r.split()[3])==c]
    j,k,cc,*v=map(int,line.split()[1:])
    assert cc==c and 38<=k<=j<=J and (c==2)==tag.startswith(('combined','clone','rect'))
    for lift in (0,6):
        cfg=dict(lift=6,highrow=top) if lift else {}
        z,h,y=val(ctx,tag,c,j,F(v[0],10**15),[k]+v[:5],**cfg,override=U,front=front,kernel=kernel,report=False,reprice_half=reprice_half)
        if use_kernel:
            ratios=dec(main,cases,F(max(z,0),10000))
            assert tuple(v0 for v0,l in ratios)==h
            assert all(F(3,4)<=r<=l<=1 for r,l in ratios)
        assert (z<0)==(max(y)>=F(1,25))
        print('paid',c,J,tag,lift,'T',z,'1e15',up(max(y)),*(up(x) for x in y))
if __name__=='__main__':
    inputs=setup(*map(int,sys.argv[1:3]))
    for j in (46,47):run(inputs,2,j,f'combined_{j}_12_50')
    run(inputs,1,38,'manyline_38_15_50','filter3_38_6_44')
    for c in (1,3):run(inputs,c,46,'manyline_46_12_50',use_kernel=False)
