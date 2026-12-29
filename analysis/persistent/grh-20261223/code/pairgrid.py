"""HEURISTIC. Here: python3 -I -B -S code/pairgrid.py code/receipts/pairgrid_3094132_45000_32_*.csv"""
import csv,sys
from collections import Counter
from math import isclose,sqrt,fsum,isfinite
from statistics import stdev
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rangeprobe import cuts,sizes,top
from hashlib import sha256
def fmt(x):
    return '%.12g'%x
def pairs(path):
    file=Path(path)
    tag,seed,scale,n,b0,b1=file.stem.split('_')
    assert (tag,seed,scale,n)==('pairgrid','3094132','45000','32')
    old=Path('code/receipts')/file.name.replace('pairgrid','rangeprobe')
    prefix=Path('.work')/file.with_suffix('.samples').name
    if prefix.exists():assert prefix.read_bytes()==old.with_suffix('.samples').read_bytes()
    print('source',b0,b1,sha256(old.with_suffix('.samples').read_bytes()).hexdigest())
    ref={}
    with old.open()as f:
        for r in csv.reader(f):
            if r[0]!='sum' or int(r[6])not in (7,10):continue
            k,o,i,h,c,q,count=map(int,r[1:8])
            ref[k,o,i,int(q==10),c]=(count,float(r[8]),r[8])
    stats=Counter()
    with file.open()as f:
        for r in csv.reader(f):
            k,o,i,h=map(int,r[1:5]);assert 0<=i<32 and h==45000*sizes[o][k]
            assert int(b0)<=k<=int(b1)
            if r[0]=='count':
                x,y,z=map(int,r[5:])
                stats.update({'profile':x,'short':y,'truncated':z,'batch':1})
                continue
            assert r[0]=='grid'
            j,c,n=map(int,r[5:8]);v=tuple(map(float,r[8:]))
            assert len(v)==18 and all(isfinite(x)and x>=0 for x in v)
            if j<2:
                a,b,t=ref.pop((k,o,i,j,c))
                assert n==a and isclose(v[0],b,rel_tol=2e-14)
                stats['raw']+=1;stats['identical']+=t==r[8]
            for l in range(4):
                assert v[0]>=v[1]>=v[2+l]>=v[6+l]>=v[10+l]
                assert v[1]>=v[14+l]>=v[10+l]
            yield (k,o,i,j,c),(n,v)
    assert not ref
    assert stats['batch']==2*32*(int(b1)-int(b0)+1)
    print('check',' '.join(k+' '+str(stats[k])for k in ('profile','short','truncated','batch','raw','identical')))
def main(paths):
    data={}
    for f in sorted(paths):
        for key,z in pairs(f):
            assert key not in data;data[key]=z
    b=sorted(set(k[0]for k in data))
    assert len(data)==len(b)*2*32*3*4
    print('bands',*b)
    print('draws',*(sum(32*sizes[o][k]*45000 for k in b) for o in range(2)))
    names=['raw','ax']+[k+c for k in ('par','ord','loc','cont')for c in ('00','01','10','11')]
    def block(kset,j,c,labels):
        vals=[[[fsum(data[k,o,i,j,c][1][l]for k in kset)for o in range(2)]for i in range(32)]for l in range(len(names))]
        total=[[fsum(t)for t in u]for u in vals]
        def av(x):return fsum(x)/32
        n=sum(data[k,o,i,j,c][0]for k in kset for o in range(2)for i in range(32))
        for l in labels:
            s=total[l];d=[x-y for x,y in zip(total[1],s)]
            print('row',top[kset[0]],top[kset[-1]+1],j,c,n,names[l],*map(fmt,(av(s),stdev(s)/sqrt(32),sqrt(av(s)),av([t[0]for t in vals[l]]),av(d),stdev(d)/sqrt(32),max(s))))
    print('row qlo_open qhi j Ccut hits fee mean SE sqrt diagonal ax-minus SE_diff max_batch')
    for j in range(3):
        for c in cuts:
            block(b,j,c,range(18)if c==4095 else (0,1,8,12))
    for kset in ((0,1,2),(3,),(4,),(5,),(6,7,8)):
        q=[k for k in kset if k in b]
        if q:
            for j in (0,2):block(q,j,4095,(0,1,6,7,8,9,10,11,12,13))
    for j in (0,1,2):
        for c in (0,1,2,3):
            ct=Counter()
            for k in b:
                for o in range(2):
                    for i in range(32):
                        _,v=data[k,o,i,j,4095]
                        for l in range(3):
                            ct[l]+=v[2+c+4*l]-v[6+c+4*l]
            print('gain',j,c,*map(fmt,(ct[0]/32,ct[1]/32,-ct[2]/32)))
    print('PASS')
if __name__=='__main__':main(sys.argv[1:])
