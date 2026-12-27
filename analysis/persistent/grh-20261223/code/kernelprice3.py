"""Here: python3 -I -B -S code/kernelprice3.py 15015 1 38 filter3_38_6_44 manyline_38_15_50
Or: python3 -I -B -S code/kernelprice3.py 15015 2 46 none combined_46_12_50
"""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from switch3 import make,val,up,root
from kernel3 import first,dec
from rotprice import norms
from conserve import load,exact

def check(R,c,J,t0,tags):
    ctx=make()
    main,_,cases=first(c)
    B=norms(ctx,c,J,False)
    if t0=='none':
        assert c==2
        W0=F(0)
    else:
        assert c==1
        tag,j,u,b=t0.split('_')
        assert tag=='filter3'
        init,=[r for r in (root/('price'+t0+'.txt')).read_text().splitlines() if r.startswith('no3 ')]
        W0=F(int(init.split()[-1]),10**15)
    if R:
        top=[min(x,y) for x,y in zip(load(R,251),exact(4)[38])]
    print('W0 x1e15',up(W0))
    for tag in tags:
        r=(root/('price'+tag+'.txt')).read_text().splitlines()
        rec,=[y for y in r if y.startswith('pay ') and int(y.split()[3])==c]
        j,k,cc,*v=map(int,rec.split()[1:])
        assert cc==c and k<=j<=J and j>=38
        assert (c==2)==tag.startswith(('combined','clone','rect'))
        if c==1:
            assert int(t0.split('_')[1])==j and tag.startswith(('filter3_','manyline_'))
        route=dict(override=B)
        if R:route.update(lift=6,highrow=top)
        else:assert c in (1,2)
        for change in (False,True):
            ky=(main,cases,W0) if change else None
            z,h,y=val(ctx,tag,c,j,F(v[0],10**15),[k]+v[:5],**route,kernel=ky)
            if change:
                ratios=dec(main,cases,F(max(0,z),10000))
                assert tuple(v for v,k in ratios)==h
                print('l up x1e15',*(up(k) for v,k in ratios))
                assert all(F(3,4)<=v<=k<=1 for v,k in ratios)
            print('slack x1e15 floor',(F(1,25)-max(y))*10**15//1)
if __name__=='__main__':
    check(*map(int,sys.argv[1:4]),sys.argv[4],sys.argv[5:])
