"""Here: python3 -I -B -S code/spacing.py sample | cmp - code/receipts/spacing.txt"""
from pathlib import Path
from bisect import bisect_right
from math import isqrt,ceil,prod
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import combinations_with_replacement
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold import root,load,keyG
from cost39 import fk,J,cuts,ray,factor
from divcheck import divisors
from nearhalf import prime_check

# The lower endpoint x_z is inclusive, the upper one is not.
low=[1]+[u<<(j-3) for j in range(32,43) for u in range(8,16)]+[1<<43]
assert len(low)==90 and sorted(set(low))==low
def capacity(a,b,z):
    # A < odd multiplier times x < B
    A,B=a<<30,b<<30
    l,h=low[z:z+2]
    t=A//h+1
    e=(B-1)//l
    return min((B-A+l*2-1)//(l*2),(e+1)//2-t//2)

def normup(d):
    # denominator 2^64 in the raw Gram numerator's square root
    a=isqrt(d<<128)
    return a+(a*a!=d<<128)
def split(d,c):
    # returns descending larger terms and a flat tail
    v=sorted((y for y in d if y),reverse=True)
    if len(v)<=c:return v,0,0
    a=sum(v)
    for i,y in enumerate(v):
        if y*(c-i)<=a:return v[:i],c-i,a
        a-=y
    raise AssertionError
def envelope(d,c):
    if not d:return 0
    assert c>=1
    head,t,w=split(d,c)
    return F((sum(map(normup,head))+normup(w*t))**2,1<<128)

def read(path,first,g):
    side=defaultdict(Counter)
    prev=(-1,-1)
    for line in path.with_suffix('.edge').read_text().splitlines():
        s,z,v=map(int,line.split())
        assert first<=s<35 and 0<=z<89 and v>0 and (s,z)>prev
        prev=s,z;side[s][z]=v
    for s in range(first,35):
        assert sum(side[s].values())==g[s]['Gi']
    return side
def collect(a,b,tab,first):
    totals=[F() for i in range(3)]
    for s in range(first,35):
        groups=defaultdict(list)
        orig=[]
        for d in tab:
            orig.append(sum(d[s].values()))
            for z,y in d[s].items():groups[z].append(y)
        old=envelope(orig,len(tab))
        total=by=F()
        for z,d in groups.items():
            c=capacity(a,b,z)
            assert c>=1
            total+=envelope(d,c)
            by+=envelope(d,len(d))
        for v,u in enumerate((old,by,min(old,total))):totals[v]+=factor(s)*u
        yield s,old*factor(s),by*factor(s),min(old,total)*factor(s)
    yield -1,*totals

def interval(a,b,first):
    t=[];n=0;i=a
    while i<b:
        path,=root.glob(f'fold{i}_[0-9]*.csv')
        tag,g,_,c,_,_=load(path)
        assert tag==('range',i,tag[2],first,1) and i<tag[2]<=b
        i=tag[2]
        n+=sum(c.values())
        t.append(read(path,first,g))
    print('range',a,b,'batches',len(t),'n',n,'unit x1e18')
    for s,x,y,z in collect(a,b,t,first):
        print('price',s,*(ceil(v*10**18) for v in (x,y,z)))
    print('saved floor x1e18',int((x-z)*10**18))

def geometry():
    # Verify the optimum by a finite circular-interval construction.
    n=0
    for u in combinations_with_replacement(range(1,6),6):
        d=sorted(u,reverse=True)
        for c in range(1,7):
            h,k,v=split(d,c)
            n+=1
            r=len(h)
            if r==6:
                assert c==6 and not k and not v
                continue
            assert r+k==c and v==sum(d[r:]) and max(d[r:])*k<=v
            if h:assert min(h)*k>=v
            # Build scaled incidence rows as intervals on a circle of v sites.
            a=[0]*v;pos=0
            for t in d[r:]:
                used=[j%v for j in range(pos,pos+t*k)]
                assert len(used)==len(set(used))
                for j in used:a[j]+=1
                pos+=t*k
            assert min(a)==max(a)==k
    print('capped vectors',n)
    for a,b in [(4096,4608),(4096,8192),(4352,6144),(4608,5120),(7680,8192)]:
        for z in range(89):
            for x in (low[z],(low[z]+low[z+1])//2,low[z+1]-1):
                assert bisect_right(low,x)-1==z
                m=((b<<30)-1)//x;l=(a<<30)//x
                assert 0<=(m+1)//2-(l+1)//2<=capacity(a,b,z)
    print('capacity endpoints',89*3*5)

def sample(a):
    b=a+4;path=root/f'spaced{a}_{b}.csv'
    vals=[];mat=Counter();groups=defaultdict(Counter)
    for i in range(a,b):
        for u in (i<<31,((i+1)<<31)-8192):
            for p in range(u+3,u+8192,4):
                if not fk.is_inert(p):continue
                prime_check(p)
                v=p,fk.top_prime(p),*fk.periods(p)
                vals.append(v)
                q=v[1];s=min(34,bisect_right(cuts,q)-1)
                (r,y)=ray(v)[0][2]
                for e in divisors(r):
                    assert (p//2)%(q*e)==0
                    mat[s,q,e]+=y
    expected=defaultdict(list)
    for r in csv.reader(path.open()):expected[r[0]].append(tuple(map(int,r[1:])))
    assert expected['range']==[(a,b,2,1)] and expected['sample']==vals
    assert expected['done']==[(len(vals),)] and len(expected['gram'])==35
    g={j:dict(zip(keyG,r,strict=True)) for j,r in enumerate(expected['gram'])}
    raw=read(path,0,g)
    for (s,q,e),v in mat.items():
        j=prod((F((l-1)*l**(w-1),1) if w>1 else F(l))*(F(3,4) if l<=31 else F(1,2))
               -(w==1) for l,w in fk.factorize(e).items())
        assert (J*j)%1==0
        z=bisect_right(low,q*e)-1
        groups[s][z]+=int(J*j)*v*v
    for s in range(35):assert dict(groups[s])==dict(raw[s])
    print('sample',a,b,len(vals),'occupied',len(mat),'bins',sum(map(len,raw.values())))
    return raw,mat
def test():
    geometry()
    batches=[];occupied=Counter()
    for a in (4096,4608,8188):
        x,y=sample(a);batches.append(x);occupied.update(y.keys())
    for (s,q,e),cnt in occupied.items():
        assert cnt<=capacity(4096,8192,bisect_right(low,q*e)-1)
    s,x,y,z=list(collect(4096,8192,batches,0))[-1]
    print('toy combined uppers x1e24',*(ceil(v*10**24) for v in (x,y,z)))
    assert s==-1 and 0<z<y<x
if __name__=='__main__':
    if sys.argv[1]=='sample':test()
    else:interval(*map(int,sys.argv[1:]))
