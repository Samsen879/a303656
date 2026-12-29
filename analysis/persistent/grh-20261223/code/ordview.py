"""Here: python3 -I -B -S code/ordview.py 128 256"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import groupby
from math import ceil,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import inflate,fk,S
from needle import gamma16

def audit(a,b,mode):
    assert mode in ('run','sample') and 128<=a<b<=8192
    stem=f'.work/ordview_{a}_{b}_{mode}.'
    def records(ext):
        with open(stem+ext) as f:
            for s in f:
                yield tuple(map(int,s.split()))
    def parts(h):return (h&1!=0,h&2!=0,h==3,True)
    def bucket(q):return sum(q>=k for k in (101,1001,10001,100001,1000001))
    expect=Counter()
    detail=set()
    i=a;nb=0
    while i<b:
        k=min(1<<i.bit_length(),b)
        f=f'.work/view_{i}_{k}_{mode}.'
        tab={}
        for s in Path(f+'stat').read_text().splitlines():
            row=s.split()
            if row[0]=='hist':tab[row[2]]=list(map(int,row[3:]))
        assert set(tab)=={'C6','high','union'}
        for h,key in enumerate(['C6','high',None,'union']):
            if key:expect[h]+=tab[key][0]
            else:expect[h]+=tab['C6'][0]+tab['high'][0]-tab['union'][0]
        detail.update(tuple(map(int,s.split())) for s in Path(f+'pairs').read_text().splitlines())
        nb+=1;i=k

    print('blocks',a,b,mode,'windows',nb)
    counts=defaultdict(Counter)
    best=defaultdict(lambda:(0,0,0))
    rows=n=0
    last=0
    for d,group in groupby(records('support'),key=lambda t:t[0]):
        g=list(group);q=g[0][1]
        assert last<d;last=d
        K=inflate(d)
        base=int(5*S*K/(d*(1+(q>31))))
        included=[[] for _ in range(4)]
        for z,(_,t,p,u,v,h,w,N) in enumerate(g):
            j=p.bit_length()-1
            assert q==t and a<<31<p<b<<31 and 38<=j<=43
            assert not z or p>g[z-1][2]
            assert fk.is_inert(p) and fk.top_prime(p)==q
            x,y=fk.periods(p)
            assert (p//2//x,p//2//y,lcm(x,y))==(u,v,d)
            assert N==59049*K and w==gamma16(d,x,y)
            assert h==int(gcd(u,v)**6>1<<j)+2*((u*v)**25>1<<(16*j))
            assert h>0 and (h>=2 or w>16 or len(g)>1)
            detail.discard((d,p,q,u,v))
            for i,chosen in enumerate(parts(h)):
                if chosen:included[i].append((j,w))
            n+=1
        for h,taken in enumerate(included):
            m=len(taken)
            if not m:continue
            s=sum(w for _,w in taken)
            for cell in ((h,bucket(q)),(h,6)):
                c=counts[cell]
                c.update(n=m,D=1,r=m>1,wins=len(set(j for j,w in taken))>1,
                         g=sum(w>16 for j,w in taken),mass=s-16*m,
                         delta=base*(s-16*m),repeat=base*(m-1),paid=base*m)
                if (s-16)*base>best[cell][0]:best[cell]=((s-16)*base,d,q)
        rows+=1
    assert not detail
    print('fibrekit positions',n,'groups',rows)
    print('type qband n orders repeated mixed gamma_gt_one mass16 excess16',
          'unit[lo,hi] repeat[lo,hi] inflation[lo,hi] residual[lo,hi] x1e15 Dmax qmax')
    check=defaultdict(Counter)
    for l,t in enumerate(records('raw')):
        h,k,N,D,r,wins,g,mass,allfee,over,delta,big,peak,q=t
        assert (h,k)==divmod(l,7)
        z=counts[h,k];e=mass-16*N
        assert (r,wins,g,e,over,delta)==tuple(z[t] for t in ('r','wins','g','mass','repeat','delta'))
        assert (big,peak,q)==best[h,k] and D-z['D']==N-z['n']>=0 and 0<=wins<=r<=N-D
        if h in (1,2):assert N==z['n'] and allfee==z['paid']
        assert allfee>=z['paid'] and 0<=N-D<=N and e>=g>=0
        if nb==1 and k==6 and h!=2:
            key=['C6','high',None,'union'][h]
            assert (D,r,wins)==(tab[key][1],tab[key][1]-tab[key][2],0)
        if k<6:
            check[h].update(dict(enumerate(t[2:11])))
        else:
            assert N==expect[h] and all(check[h][i]==v for i,v in enumerate(t[2:11]))
        def scaled(v,eps,den):
            return v*10**15//den,ceil(F((v+eps)*10**15,den))
        print(*t[:8],e,*scaled(allfee,N,S),*scaled(over,N-D,S),*scaled(delta,e,16*S),
              *scaled(16*over+delta,mass-16*D,16*S),peak,q)
    assert l==27
    print('PASS')
if __name__=='__main__':audit(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else 'run')
