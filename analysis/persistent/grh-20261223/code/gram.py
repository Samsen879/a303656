"""Here: python3 -I -B -S code/gram.py 128 35 35
Then: python3 -I -B -S code/gram.py 256 35 35
Arguments: blocks, projection slices available, raw slices available.
"""
from pathlib import Path
from math import ceil,isqrt
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import readcost,root,charges,profile
from windows import read,total,band
from bill import merge

def high(x):
    a=isqrt(int(x*10**30))
    return F(a+(F(a,10**15)**2<x),10**15)
def items(n,stop,folder=root):
    assert 0<=stop<=35 and n in (128,256)
    files=[*folder.glob(f'mixed{n}_{n//2}_*_*.csv'),*folder.glob(f'cost{n}_{n//2}_*_*.csv')]
    a={}
    # Use mixed columns on all slices <20 and direct projection for the rest.
    p=profile(n,root)
    if n==256:old=profile(128,root)
    for file in sorted(files,key=lambda f:int(f.stem.split('_')[2])):
        lo,hi=map(int,file.stem.split('_')[2:])
        if lo>=stop:continue
        if file.stem.startswith("mixed"):
            assert hi<=20
        elif hi<=20:continue
        else:assert lo>=20
        part=readcost(file)
        assert lo==len(a) and list(part)==list(range(lo,hi)) and hi<=stop
        for s,row in part.items():
            assert row['groups']==p[s]['groups'] and row['peak']==p[s]['peak']
            assert row['old']+row['new']==p[s]['labels'] and row['visits']==p[s]['divs']
            assert row['inner']+row['cross']<=p[s]['ordered'] and row['special']<=row['new']
            if n==256:
                assert row['old']==old[s]['labels']
                assert row['inner']+row['cross']==p[s]['ordered']-old[s]['ordered']
        a.update(part)
    assert len(a)==stop
    if n==256:
        old=items(128,35)
        for s,r in a.items():assert r['G0']==sum(old[s][c] for c in ('G0','Gi','Gc'))
    return a

def raw(n,stop):
    tag='fee128' if n==128 else 'add256'
    t={};d={};pos=0
    for f in sorted(root.glob(tag+'_*.csv'),key=lambda f:int(f.stem.split('_')[1])):
        if pos==stop:break
        i,j=map(int,f.stem.split('_')[1:])
        assert i==pos and j<=stop
        h,g,r,l=read(f)
        assert h==(10**7,n<<31,*((23,2) if n==128 else (38,3)))
        merge(t,r);merge(d,l);pos=j
    assert pos==stop
    return t,d

def value(n,stop,known):
    assert known<=stop
    a=items(n,stop)
    z=charges(a)
    p=profile(n,root)
    t,d=raw(n,known);cut=15 if n==128 else 1
    def grp(s):return band(p[s]['q_min'])
    print('blocks',n,'projection slices',stop,'raw slices',known,'q_end',p[stop-1]['q_end'])
    print(*(f'{k} {sum(v[k] for v in a.values())}' for k in ('old','new','cross','inner','special','visits')))
    def summary(ix):
        return [sum((z[s][k] for s in ix),F()) for k in ('G0','Gi','Gc','Li','Lc','Ui','Uc')]
    print('band; G0 Gi Gc Li Lc Ui Uc; 1e-18 lower for L upper for others')
    def out(b,x):
        print(b,*[int(w*10**18) if i in (3,4) else ceil(w*10**18) for i,w in enumerate(x)])
    count=0
    for b in range(6):
        ix=[s for s in range(stop) if grp(s)==b]
        out(b,summary(ix))
        idx=[s for s in ix if s<known]
        h=summary(idx)
        for fresh in (False,True):
            num=total(d,lambda k:k[0]==b and (k[1]==cut)==fresh)[0]
            assert num==sum(a[s]['new' if fresh else 'old'] for s in idx)
        for j,f in enumerate(('inner','cross')):
            num,lo,hi=total(t,lambda k:k[0]==b and k[2]==cut and (k[1]<cut)==j)
            assert num==sum(a[s][f] for s in idx)
            assert h[3+j]<=hi and lo<=h[5+j]
            count+=num
    tot=summary(range(stop))
    out('all',tot)
    g,inner,cross=tot[:3]
    print('all added raw bounds',int(sum(tot[3:5])*10**18),ceil(sum(tot[5:])*10**18))
    print('raw matched terms',count,'PASS')
    print('G all, added, norms(all,old,inner) upper',ceil((g+inner+cross)*10**18),
          ceil((inner+cross)*10**18),*(int(high(u)*10**15) for u in (g+inner+cross,g,inner)))
    # w=I(r)*gamma/D>2/(2^31*n), since gamma>=1. Each product uses two ceilings.
    l=1+F(n<<30,2**64)
    print('G lower in 1e-18 (all,added,inner,cross)',*(int(x*10**18/(l*l)) for x in (g+inner+cross,inner+cross,inner,cross)))
    if cross:
        print('cross/all added, bounds in 1e-9',int(cross*10**9/(cross+l*l*inner)),ceil(cross*10**9/(cross+inner/(l*l))))
    if n==256:
        base=raw(128,35)[0]
        y=total(base)[2]
        print('Y38 + added G up x1e18',ceil((y+inner+cross)*10**18))
        print('up x1e15 mixed, triangle both with a*=.001642',
              *(int((w+F('.001642'))*10**15) for w in (high(y+inner+cross),high(y)+high(inner))))
        if stop==35:
            assert inner < F('.1021')**2 and high(y)+high(inner)+F('.001642')<F(1,5)
            print('test (297) for n=39, all parities PASS')

if __name__=='__main__':value(*map(int,sys.argv[1:]))
