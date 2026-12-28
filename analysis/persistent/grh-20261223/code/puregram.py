"""From here: python3 -I -B -S code/puregram.py 2048"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold import load,kept_count,root,sq,factor,counted
from gram import items

def union(files,s0,s1,tag,lo,hi):
    out={}
    for path in files:
        head,G,O,R,B,size=load(path)
        assert head[:3]==(tag,lo,hi) and not (out.keys()&G.keys())
        out.update(G)
    assert set(out)==set(range(s0,s1))
    return out

def partial(prev,last,old256):
    cut=kept_count(prev,last)
    cursor=prev
    count=[0]*35
    table=[F(0)]*35
    for f in sorted(root.glob('fold*_*.csv'),key=lambda x:int(x.stem[4:].split('_')[0])):
        l,r=map(int,f.stem[4:].split('_'))
        if l<prev or r>last:continue
        h,G,_,R,_,_=load(f)
        assert h==('range',l,r,cut,1) and cursor==l
        cursor=r
        for k in range(35):
            count[k]+=R[k]
            if k>=cut:
                table[k]+=sq(G[k]['Gi']*factor(k))
    assert cursor==last and counted(prev,last,sum(count))
    direct=8 if prev==256 else 2
    low=union(root.glob(f'low{prev}_{last}_*_*.csv'),direct,cut,'low',prev,last)
    for k in range(direct,cut):
        assert low[k]['new']==count[k]
        table[k]=sq(low[k]['Gi']*factor(k))
    cur=load(root/f'tiny0_{last}_0_2.csv')[1]
    if prev==256:
        base=load(root/'fused0_256_0_3.csv')[1]
        for k in range(3):
            assert base[k]['Gi']==sum(old256[k][z] for z in ('G0','Gi','Gc'))
        cur.update(union(root.glob('fused0_512_*.csv'),2,8,'fused',0,512))
        old={k:(row['old']+row['new'],sum(row[z] for z in ('G0','Gi','Gc'))) for k,row in old256.items()}
    else:
        old={k:(row['new'],row['Gi']) for k,row in load(root/f'tiny0_{prev}_0_2.csv')[1].items()}
    for k in range(direct):
        n,g=old[k]
        assert cur[k]['new']==n+count[k] and cur[k]['Gi']>=g
        table[k]=sq((cur[k]['Gi']-g)*factor(k))
    return table,count

def show(l,r,table,count):
    z=sum(x*x for x in table)
    print(l,r,sum(count),ceil(z*10**18),ceil(sq(z)*10**15))

def main(n):
    s=items(256,35)
    print('first last labels square1e18 norm1e15')
    show(128,256,[sq(s[k]['Gi']*factor(k)) for k in s],[s[k]['new'] for k in s])
    stages=[(256,512)]+[(l,l+512) for l in range(512,n,512)]
    data={}
    assert stages[-1][1]==n
    for l,r in stages:
        data[l]=partial(l,r,s)
        show(l,r,*data[l])
    for a,b in stages[:-1]:
        cum=[F(0)]*35;cnt=[0]*35
        for l,r in stages:
            if l<a:continue
            v,c=data[l]
            for k in range(35):
                cum[k]+=v[k];cnt[k]+=c[k]
            if l>a:
                assert counted(a,r,sum(cnt))
                show(a,r,cum,cnt)
if __name__=='__main__':main(int(sys.argv[1]))
