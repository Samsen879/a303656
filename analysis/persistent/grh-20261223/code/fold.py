"""From here: python3 -I -B -S code/fold.py check .work/fold256_272.csv
Receipt only: python3 -I -B -S code/fold.py window 256 512
"""
from pathlib import Path
from math import isqrt
from fractions import Fraction as F
from hashlib import sha256
from struct import unpack
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from blend import sq,up,root
from cost39 import factor
from pi4 import read_folds as read
keyG='slice groups old new cross inner peak unique visits special Li Lc Ui Uc Gi Gc G0'.split()
keyO='slice labels groups divs ordered peak cells items maxitems angles G R P01 F01 L01 P10 F10 L10 P11 F11 L11'.split()
def counted(lo,hi,n):
    d=read()
    if lo<<31 in d and hi<<31 in d:
        assert n==d[hi<<31]-d[lo<<31],(lo,hi,n)
        return True
    return False
def decode(it,s,angle):
    def fields(kind,keys):
        rec=next(it)
        assert rec[0]==kind and len(rec)==1+len(keys)
        t=dict(zip(keys,map(int,rec[1:])))
        assert min(t.values())>=0 and t['slice']==s
        return t
    t=fields('gram',keyG)
    assert not any(t[k] for k in ('old','cross','Lc','Uc','Gc','G0'))
    n=t['new']
    assert t['groups']<=n<=t['visits']<=n*2048 and t['unique']<=t['visits']
    assert t['special']<=n and t['peak']<=n<=t['inner']<=n*t['peak']
    assert t['inner']*t['groups']>=n*n and (t['inner']-n)%2==0
    assert max(t['Li'],t['Gi'])<=t['Ui']
    if not angle:return t,None
    o=fields('orient',keyO)
    for k,m in zip(('groups','new','peak','visits','inner','Gi'),('groups','labels','peak','divs','ordered','G')):
        assert t[k]==o[m]
    assert o['angles']<=o['items']<=o['divs'] and o['maxitems']<=o['items']
    assert o['groups']<=o['cells']<=o['divs']
    for b in ('01','10','11'):
        assert o['R']+o['L'+b]<=o['P'+b]<=o['F'+b]
    return t,o
def block(it,i):
    name,j,x,y,n=next(it)
    assert (name,int(j),int(x),int(y))==('block',i,i<<31,(i+1)<<31)
    assert 0<int(n)<=57000000
    counted(i,i+1,int(n))
    return int(n)
def kept_count(lo,hi):
    assert 256<=lo<hi<=1024 or 1024<=lo<hi<=2048 or 2048<=lo<hi<=4096 or 4096<=lo<hi<=4608 or 4608<=lo<hi<=8192
    return 16 if hi<=1024 else (11 if hi<=2048 else (8 if hi<=4608 else 5))
def saved(it,line,i,n,files):
    key,j,rows,size=next(it)
    assert key=='saved' and int(j)==i and 0<=int(rows)<=n and 600<=int(size)<100<<20
    digest,name=line.split()
    assert name==f'.work/lo{i}.pack' and len(digest)==64 and int(digest,16)>0
    if not files:return int(rows),int(size),None
    data=Path(name).read_bytes()
    assert len(data)==int(size) and sha256(data).hexdigest()==digest
    h=unpack('<75Q',data[:600]);pos=h[3:39];r=h[39:]
    assert h[:3]==(2026122602,i<<31,(i+1)<<31)
    cut=kept_count(i,i+1)
    assert pos[0]==600 and pos[cut]==len(data)<pos[-1]<100<<20
    assert not r[0] and r[cut]==int(rows) and r[-1]==n
    assert sorted(pos)==list(pos) and sorted(r)==list(r)
    return int(rows),int(size),[b-a for a,b in zip(r,r[1:])]
def finish(it,total=None):
    if total is not None:assert next(it)==['done',str(total)]
    assert next(it,None) is None
def load(file,files=False):
    file=Path(file);it=csv.reader(open(file))
    tag,*head=next(it)
    lo,hi,i,j=map(int,head)
    assert 256<=lo<hi<=8192 or tag=='fused' and lo==0 and 256<=hi<=8192
    G,O,R,B={},{},{},{}
    size=0
    if tag in ('low','fused'):
        assert tag!='fused' or lo==0 and 256<=hi<=8192 and (hi<=1024 or j<=2)
        assert 0<=i<j<=(16 if tag=='fused' else kept_count(lo,hi))
        for s in range(i,j):
            G[s],O[s]=decode(it,s,s>=2)
            R[s]=G[s]['new']
        finish(it)
    else:
        assert tag=='range' and hi-lo<=32
        fold=(i,j)!=(20,997)
        if fold:assert (i,j)==(kept_count(lo,hi),1)
        check=[0]*35
        kept=0
        if fold:
            lines=file.with_suffix('.sha256').read_text().splitlines()
            assert len(lines)==hi-lo
        for k in range(lo,hi):
            B[k]=block(it,k)
            if fold:
                a,b,r=saved(it,lines[k-lo],k,B[k],files)
                kept+=a;size+=b
                if files:check=[x+y for x,y in zip(check,r)]
        if fold:
            for s in range(i):
                key,z,n=next(it)
                assert key=='kept' and int(z)==s and int(n)>=0
                R[s]=int(n)
            assert sum(R.values())==kept
        for s in range(i if fold else 0,35):
            G[s],O[s]=decode(it,s,2<=s<i)
            R[s]=G[s]['new']
        if fold and files:assert list(R.values())==check
        assert sum(R.values())==sum(B.values())
        finish(it,sum(B.values()))
        counted(lo,hi,sum(B.values()))
    return (tag,lo,hi,i,j),G,O,R,B,size
def between(u,v,w):
    assert w>=u+v and (w-u-v)**2<=4*u*v,(u,v,w)
def check(file):
    tag,G,O,R,B,z=load(file,True)
    print(*tag,'labels',sum(R.values()),'kept',sum(R.get(s,0) for s in range(tag[3] if tag[-1]==1 else 16)),
          'bytes',z,'special',sum(t['special'] for t in G.values()),'PASS')
def ram(file):
    tag,G,O,R,B,z=load(file)
    assert tag in (('range',256,257,20,997),('range',257,272,20,997))
    return G,O,R,B
def compare(folder=root):
    u,v,x,X=ram(folder/'ram256_257_20_997.csv')
    w,t,y,Y=ram(folder/'ram257_272_20_997.csv')
    tag,G,O,R,B,z=load(folder/'fold256_272.csv')
    assert tag==('range',256,272,16,1) and B=={**X,**Y}
    assert R=={s:x[s]+y[s] for s in range(35)}
    for s in range(16,35):
        for k in ('visits','special'):assert G[s][k]==u[s][k]+w[s][k]
        for k in ('groups','peak'):assert max(u[s][k],w[s][k])<=G[s][k]<=u[s][k]+w[s][k]
        for k in ('inner','Gi','Ui','Li'):between(u[s][k],w[s][k],G[s][k])
    print('16 blocks',sum(R.values()),'including',sum(R[s] for s in range(16)),
          'early labels; 19 merged inner+3 projections PASS')
def part(file):
    tag,G,O,R,B,z=load(file)
    assert tag[0]=='low'
    return tag,G,O,R
def window(lo,hi,folder=root,start=0):
    cut=kept_count(lo,hi)
    assert 0<=start<=cut
    assert 256<=lo<hi<=8192 and hi-lo<=512
    counts=[0]*35
    agg=[F(0)]*35
    size=0;cursor=lo;files=0;fresh=0
    for f in sorted(folder.glob('fold*_*.csv'),key=lambda p:int(p.stem[4:].split('_')[0])):
        a,b=map(int,f.stem[4:].split('_'))
        if a<lo or b>hi:continue
        tag,G,O,R,B,z=load(f)
        assert a==cursor and tag==('range',a,b,cut,1)
        cursor=b;size+=z;files+=1
        counts=[n+R[s] for s,n in enumerate(counts)]
        for s,t in G.items():
            fresh+=t['special']
            agg[s]+=sq(t['Gi']*factor(s))
    assert cursor==hi and counted(lo,hi,sum(counts))
    print('blocks',lo,hi,'batches',files,'stored bytes',size,'labels',sum(counts),'kept',sum(counts[:cut]))
    out=[agg.copy() for _ in range(4)];H={};A={};cost=0;visits=0;terms=0
    for f in sorted(folder.glob(f'low{lo}_{hi}_*_*.csv'),key=lambda p:int(p.stem.split('_')[2])):
        tag,G,O,R=part(f)
        assert tag[1:4]==(lo,hi,start+len(H)) and list(G)==list(range(start+len(H),tag[-1]))
        for s,t in G.items():
            assert R[s]==counts[s]
            fresh+=t['special'];visits+=t['visits'];terms+=t['inner']
            agg[s]=sq(t['Gi']*factor(s))
            for c in range(4):
                k='P'+format(c,'02b') if c else 'R'
                out[c][s]=agg[s] if s<2 else min(agg[s],sq(O[s][k]*factor(s)))
            if O[s]:cost+=O[s]['items']
        H.update(G);A.update(O)
    assert list(H)==list(range(start,cut))
    if start:print('partial starting at slice',start)
    print('special',fresh,'low visits',visits,'low ordered',terms,'low items',cost)
    print('norms x1e15 high G, low G, full G, four parities')
    print(*(up(sq(sum(z*z for z in v)),15) for v in [agg[cut:],agg[:cut],agg,*out]))
    return out
if __name__=='__main__':
    mode,*args=sys.argv[1:]
    if mode=='check':
        for f in args:check(f)
    elif mode=='compare':compare()
    else:
        assert mode=='window'
        window(*map(int,args))
