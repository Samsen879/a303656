"""Here: python3 -I -B -S code/polarprice.py 512 3"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys,io,contextlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from front import fused,root,load,price,prefix,window,sq,factor
from frontbands import batch
from topsel import improved

def baseline(n):
    if n==256:
        _,span=prefix()
        return [[F(0),F(0)]+[span(c,i,i+1) for i in range(2,35)] for c in range(4)]
    return price(n,8)[1]
def one(blocks,s,mode='polar'):
    assert mode in ('polar','sign')
    path=root/f'{mode}0_{blocks}_{s}_{s+1}.csv'
    tag,G,O,R,_,_=load(path)
    assert tag==('fused',0,blocks,s,s+1)
    if blocks==256 and s==2 or blocks==512 and s<8:
        b,t=(0,3) if blocks==256 else (3,5) if s in (3,4) else (s,s+1)
        old=root/f'fused0_{blocks}_{b}_{t}.csv'
        _,g,o,_,_,_=load(old)
        assert g[s]==G[s]
        if mode=='sign':
            assert O[s]['R']<=o[s]['R']
        for k,u in o[s].items() if mode=='polar' else ():
            v=O[s][k]
            if k.startswith('P'):assert v<=u
            else:assert v==u
    if mode=='sign':
        original=root/f'polar0_{blocks}_{s}_{s+1}.csv'
        if original.exists():
            _,g,o,_,_,_=load(original)
            assert g[s]==G[s] and O[s]['R']<=o[s]['R']
    z=fused(path)
    assert all(list(v)==[s] for v in z)
    return [v[s] for v in z]

def reprice(n,limits,mode='polar'):
    assert n==256 or n in range(512,4097,512)
    if n<1024:assert len(limits)==1
    else:assert len(limits)==2
    bases=(n,) if n<1024 else (512,1024)
    with contextlib.redirect_stdout(io.StringIO()):
        sm=improved(n)
        d=baseline(n)
    for k,stop in zip(bases,limits,strict=True):
        assert 2<=stop<=16
        with contextlib.redirect_stdout(io.StringIO()):
            primary=baseline(k)
            costs=[window(j,j+512,start=2) for j in range(k,n,512)]
        for s in range(2,stop):
            z=one(k,s,mode)
            if mode=='sign' and (root/f'polar0_{k}_{s}_{s+1}.csv').exists():
                z=list(map(min,z,one(k,s)))
            out=[]
            for c,val in enumerate(z):
                left=primary[c][s]
                above=sum(row[c][s] for row in costs)
                if k==bases[0]:assert d[c][s]==left+above
                d[c][s]=min(d[c][s],val+above)
                out.extend((ceil(10**18*left**2),ceil(10**18*val**2)))
            print('blocks, slice, 1e18 old vs new',k,s,*out)
    batch(n,35 if n==256 else 8,smaller=sm,values=d)
    return sm,d

if __name__=='__main__':
    args=sys.argv[1:];mode='sign' if args[-1]=='sign' else 'polar'
    if mode=='sign':args.pop()
    reprice(int(args[0]),list(map(int,args[1:])),mode)
