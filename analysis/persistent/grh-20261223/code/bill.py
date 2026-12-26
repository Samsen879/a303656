"""Here: python3 -I -B -S code/bill.py 128 code/receipts (after price.sh and profile.sh)"""
from collections import defaultdict
import csv
from fractions import Fraction as F
from math import ceil,lcm
from pathlib import Path
import struct
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import read,total,exact,fk,band
from wide import cuts,prefix

def extra_cells():
    d=defaultdict(lambda:[0,F(),F()])
    t=defaultdict(lambda:[0,F(),F()])
    L=10**30
    def inc(x,price,rep):
        upper=ceil(price*L)
        x[0]+=rep;x[1]+=F(rep*(upper-1),L);x[2]+=F(rep*upper,L)
    with open('.work/full4.bin','rb') as f:
        for p in (5415470351,8705089891):
            q=fk.top_prime(p);z=p,q,*fk.periods(p);k=band(q)
            assert lcm(*z[2:])<=300001
            inc(d[k,8],exact(z,z),1)
            inc(t[k,8,8,0 if z[2]==z[3] else 2],exact(z,z),1)
            l=0;r=94650316
            while l<r:
                j=(l+r)//2;f.seek(j*16)
                if struct.unpack('<4I',f.read(16))[1]<q:l=j+1
                else:r=j
            f.seek(16*l)
            while True:
                row=struct.unpack('<4I',f.read(16))
                if row[1]!=q:break
                a,b=row[2:];c,e=z[2:]
                kind=0 if a==b and c==e else 1 if a==b or c==e else 2 if a*e==b*c else 3
                inc(t[k,prefix(row[0]),8,kind],exact(row,z),2)
    assert total(t)[0]==102372 and total(t)[2]*L==112728800739406906048013
    return t,d

def merge(tab,src):
    for key,v in src.items():
        tab[key]=tuple(x+y for x,y in zip(tab.get(key,(0,)*len(v)),v))

def check(n,folder,stop=None):
    s=0;bands={};cells={};diag={};ordered=0
    profile=list(csv.DictReader(open(folder/f'profile{n}.csv')))
    assert len(profile)==len(cuts)-1
    files=sorted(folder.glob(f'fee{n}_*_*.csv'),key=lambda x:int(x.stem.split('_')[1]))
    if stop is None:stop=len(profile)
    assert stop in (1,2,3,8,14,len(profile))
    bins=set(band(int(r['q_min'])) for r in profile[:stop])
    files=[x for x in files if int(x.stem.split('_')[1])<stop]
    for path in files:
        _,first,last=path.stem.split('_');i=int(first);j=int(last)
        assert i==s and i<j<=len(profile)
        head,b,t,d=read(path)
        assert head==(10**7,n*2**31,23,2)
        for k in range(6):
            a=[row for row in profile[i:j] if band(int(row['q_min']))==k]
            groups,labels,terms=[sum(int(row[c]) for row in a) for c in ('groups','labels','ordered')]
            assert b[k]==(groups,terms) and total(d,lambda key:key[0]==k)[0]==labels
            ordered+=terms
        merge(bands,b);merge(cells,t);merge(diag,d)
        s=j
    assert s==stop
    assert total(cells)[0]==ordered
    _,_,t,d=read('code/receipts/dyad.csv')
    if n>=5:
        x,y=extra_cells()
        merge(t,x);merge(d,y)
    else:assert n==2
    for v,ref in ((cells,t),(diag,d)):
        old={k:a for k,a in v.items() if max(k[1:])<=8}
        assert old.keys()=={k for k in ref if k[0] in bins}
        for key,(m,u,z) in old.items():
            count,a,b=ref[key]
            assert m==count and u<=b and a<=z,(key,m,count)
    print('slices',len(files),'end',stop,'of',len(profile),'F with extras checked by cell and diagonal for these bands')
    print('labels',total(diag)[0],'groups',sum(v[0] for v in bands.values()),'ordered',ordered)
    print('all bounds in units of 1e-18. Cross terms count both orientations.')
    def ends(t):return [int(t[1]*10**18),ceil(t[2]*10**18)]
    print('bin label_count term_count added[L,U] within[L,U] cross[L,U] diagonal[L,U]')
    for j in range(16):
        c=total(cells,lambda x:x[2]==j)
        if not c[0]:continue
        a=total(cells,lambda x:x[1]==x[2]==j)
        b=total(cells,lambda x:x[1]<x[2]==j)
        h=total(diag,lambda x:x[1]==j)
        assert tuple(u+v for u,v in zip(a,b))==c
        print(j,h[0],c[0],*ends(c),*ends(a),*ends(b),*ends(h))
    f=total(cells,lambda x:x[2]<=8)
    cross=total(cells,lambda x:x[1]<=8<x[2])
    inner=total(cells,lambda x:x[1]>8)
    extra=total(cells,lambda x:x[2]>8)
    assert tuple(u+v for u,v in zip(cross,inner))==extra
    print('F',*ends(f),'new',*ends(extra),'cross',*ends(cross),'inner',*ends(inner))
    print('Y',*ends(total(cells)),'diagonal',*ends(total(diag)))
    if stop==len(profile):print('remaining W5 safe',38818519988250877-ends(extra)[1])
    for k in range(6):
        print('band',k,*ends(total(cells,lambda x:x[0]==k)),*ends(total(cells,lambda x:x[0]==k and x[2]>8)))
    print('bin and band increments in units of 1e-9 (rounded)')
    for j in range(9,16):
        if total(diag,lambda x:x[1]==j)[0]:
            print(j,*[round(total(cells,lambda x:x[2]==j and x[0]==k)[1]*10**9) for k in range(6)])
if __name__=='__main__':check(int(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else None)
