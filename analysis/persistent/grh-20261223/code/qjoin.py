"""Here: bash code/qjoin.sh 4608 11. Quick replay: python3 -I -B -S code/qjoin.py 4608 11 check"""
from collections import defaultdict
from math import ceil,isqrt
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from random import Random
import sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from qgrant import read,prime,W
from fold import load,root,kept_count,counted
from bare import sqrtup
from cost39 import factor,cuts
from spacing import collect,read as edges
work=Path('.work')
Z=10**18
S=1<<148
K=1<<72
def ceilroot(n):
    assert n>=0
    return isqrt(n-1)+1 if n else 0
def join(x,y):
    return x+y+2*sqrtup(x*y) if x*y else x+y
def ranges(N):
    assert N in (4096,4608)
    spans=defaultdict(list);tab=[]
    i=1024
    while i<N:
        b=i+512;k=kept_count(i,b)
        j=i;cnt=[0]*35
        while j<b:
            name,=root.glob(f'fold{j}_*.csv')
            tag,g,_,c,v,_=load(name)
            r=tag[2]
            assert tag==('range',j,r,k,1) and j<r<=b and sum(c.values())==sum(v.values())
            if j>=4096:tab.append(edges(name,k,g))
            for s in range(35):cnt[s]+=c[s]
            for s in range(k,35):
                assert g[s]['new']==c[s]
                spans[s].append((j,r,c[s],g[s]['Gi']))
            j=r
        assert counted(i,b,sum(cnt))
        for s in range(2,k):
            tag,g,_,c,_,_=load(root/f'low{i}_{b}_{s}_{s+1}.csv')
            assert tag==('low',i,b,s,s+1) and cnt[s]==c[s]
            spans[s].append((i,b,c[s],g[s]['Gi']))
        for s in range(2):spans[s].append((i,b,cnt[s],0))
        i=b
    edge={s:z for s,_,_,z in collect(4096,N,tab,8)} if N>4096 else {}
    return spans,edge

def check_low(tab):
    one=[l.split() for l in (root/'weightbands4096_8.txt').read_text().splitlines()]
    nums=[int(r[2]) for r in one if r[0]=='slice']
    assert len(nums)==8 and sum(nums)==319363696
    ref,=[r for r in one if r[:2]==['over','full']]
    lo,hi=map(int,ref[8:10])
    assert (lo,hi)==(33274220497640,33274220888966)
    assert all(sum(x[2] for x in tab[s] if x[1]<=4096)==t for s,t in enumerate(nums))
    assert (root/'axiscoupon4096_8.txt').read_text().count('saving 338478844715 338479006177')==1
    assert (root/'peakdiag4096.txt').read_text().count('full saving incl low pairs lower 534526641936')==1
    assert 338478844715+202667307703-6619510482==534526641936
    return F(lo,Z),F(hi,Z),F(534526641936,Z)

def make(N,s,v,precise=False):
    n=(N-1024)//2
    cols=[[0]*(W//2+1) for _ in range(n)]
    hits=[0]*n
    fbase=f'qmatrix_{N}_{s}'
    log=[]
    l=cuts[s];r=cuts[s+1]
    while l<r:
        path,=work.glob(f'qgrant_1024_4608_{l}_*.txt')
        t=int(path.stem.split('_')[-1])
        assert l<t<=r
        raw=read(path)
        assert len(raw)>=n
        for i,(cnt,k,h,vals) in enumerate(raw[:n]):
            hits[i]+=cnt
            cols[i]=list(map(int.__add__,cols[i],vals))
        log.append(f'{sha256(path.read_bytes()).hexdigest()}  {path}')
        l=t
    (work/f'{fbase}.sha256').write_text('\n'.join(log)+'\n')
    extra=[[0]*(len(v)+1) for _ in v]
    if precise:
        from qmask import combine
        extra=combine(N,s,v,log,cols)
    idx=[j for j,(a,b,_,_) in enumerate(v) for i in range(a,b,2)]
    header='\n'.join([f'{n} {len(v)} {W}']+[f'{a} {b}' for a,b,_,_ in v])+'\n'
    rows=[]
    for i,c in enumerate(cols):
        assert all(0<=x<1<<62 for x in c)
        rows.append(' '.join(map(str,[1024+i*2,idx[i],*c])))
    txt=subprocess.check_output([work/'qmatrix'],input=(header+'\n'.join(rows)+'\n').encode())
    mat=[list(map(int,l.split())) for l in txt.splitlines()]
    # Independent odd-endpoint test on a reproducible subset of pairs.
    rng=Random(20261229)
    for _ in range(200):
        i,j=rng.sample(range(len(v)),2)
        a,b,_,_=v[i];c,d,_,_=v[j]
        def exclude(x,w):
            l=(c*w//(x+2)+1)|1
            return l*x>=d*w
        y=sum(u for x in range(a,b,2) for w,u in enumerate(cols[(x-1024)//2])
              if exclude(x,2*w+1))
        assert mat[i][j]==y
    with (work/f'{fbase}.txt').open('w') as f:
        for i,(a,b,t,g) in enumerate(v):
            m=sum(hits[(a-1024)//2:(b-1024)//2])
            p=sum(sum(z)for z in cols[(a-1024)//2:(b-1024)//2])
            new=[x+y for x,y in zip([p,*mat[i]],extra[i],strict=True)]
            print(a,b,t,m,*new,file=f)
    return work/f'{fbase}.txt'
def get(N,s,v,active,check,precise=False):
    if not active:return 0,[0]*len(v),[[0]*len(v) for _ in v]
    name=root/f'qmatrix_{N}_{s}.txt' if check else make(N,s,v,precise)
    rows=[list(map(int,r.split())) for r in name.read_text().splitlines()]
    assert len(rows)==len(v)
    mass=[];M=[];cnt=0
    for i,(a,b,t,g) in enumerate(v):
        x,y,z,m,p,*L=rows[i]
        assert (a,b,t)==(x,y,z)and 0<=m<=t
        assert len(L)==len(v) and L[i]==0 and min(L)>=0
        assert max(L)<=p and p*(S//K)<=g
        cnt+=m;mass.append(p);M.append([y*(S//K) for y in L])
    return cnt,mass,M
def pair(v,M,a,b):
    # Serial integer upper bound. Work at scale 2^148, no square root until after projection.
    ans=0
    for i in range(a,b):
        g=v[i][3];ans+=g
        for j in range(a,i):
            h=v[j][3]
            ans+=2*ceilroot((g-M[i][j])*(h-M[j][i]))
    return F(ans,S)
def main(N,active,check,precise=False):
    assert len(active)==len(set(active)) and all(8<=s<=22 for s in active)
    spans,edge=ranges(N)
    lo,hi,save=check_low(spans)
    # At s=0,1 the subtraction keeps cross terms with the old range.
    if N>4096:
        tiny=[load(root/f'tiny0_{t}_0_2.csv')[1] for t in (4096,N)]
        y=sum((tiny[1][s]['Gi']-tiny[0][s]['Gi'])*factor(s)for s in range(2))
        y+=sum(v[3]*factor(s) for s in range(2,8) for v in spans[s] if v[0]>=4096)
        hi=join(hi,y)
        lo+=sum(v[3]*factor(s) for s in range(2,8) for v in spans[s] if v[0]>=4096)/(1+F(1,2**21))**2
    print('low x1e18',int(lo*Z),ceil(hi*Z))
    old=hi;total=sum(v[2]for s in range(8)for v in spans[s])
    print('s n labels selected x1e18 batch, grant, old, pairs, final')
    for s in range(8,35):
        v=spans[s]
        assert factor(s)==F(1,S) and v[0][0]==1024 and v[-1][1]==N
        assert all(b%2==0 and v[i-1][1]==b for i,(b,*_) in enumerate(v) if i)
        m=sum(1 for a,b,_,_ in v if b<=4096)
        assert v[m-1][1]==4096
        t=sum(a[2] for a in v);total+=t
        cnt,mass,M=get(N,s,v,s in active,check,precise)
        orig=F(sum(ceilroot(g) for a,b,n,g in v)**2,S)
        val=pair(v,M,0,len(v))
        assert val<=orig
        bound=val
        if N>4096:
            b=pair(v,M,0,m);r=pair(v,M,m,len(v))
            e=min(edge[s],r)
            bound=min(val,val-r+e,join(b,e))
        d=sum(g for *_,g in v)
        lo+=sum(F(g,S)/(1+F(1,2**(22 if b<=4096 else 21)))**2 for a,b,n,g in v)
        print(s,len(v),t,cnt,ceil(F(Z*d,S)),sum(mass)*Z//K,
             *(ceil(x*Z) for x in [orig,val,bound]))
        hi+=bound;old+=orig
    assert counted(1024,N,total)
    print('total',N,total,'active',*active)
    print('G x1e18',int(lo*Z),ceil(hi*Z),'before',ceil(old*Z),
          'drop',int((old-hi)*Z),'sqrt',ceil(sqrtup(hi)*Z))
    print('Gax upper x1e18',ceil((hi-save)*Z),'sqrt',ceil(sqrtup(hi-save)*Z))
    print('PASS')
if __name__=='__main__':
    args=sys.argv[1:]
    if args==['test']:
        from qtest import test
        test()
        raise SystemExit
    check=args[-1]=='check'
    if check:args.pop()
    precise=args[-1]=='sieve'
    if precise:
        assert len(args)==3 and not check
        args.pop()
    main(int(args[0]),list(map(int,args[1:])),check,precise)
