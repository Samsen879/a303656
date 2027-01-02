"""Here: bash code/inverseview.sh 512"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil,isqrt,lcm
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk
K=4096
def root(z):
    t=isqrt(isqrt(isqrt(isqrt(z))))
    assert t**16<=z<(t+1)**16
    return t
def table():
    for k in (7,8):
        for r in range(16):
            for i in range(K,2*K+1):
                print(root((1<<(960+12*k-r))//i**k))
def exact(w,k,u=1):
    return root((1<<1216)//(w**k*u**16))
def direct(row):
    counts=[0]*4
    sums=[0]*6
    ps=fk.inert_primes(10**7+1,2**24)
    for p in ps:
        h,g=fk.order(9,p),fk.order(25,p)
        M=p//2;D=lcm(h,g);W=h*g
        lo=D**6<M**5;hi=W**2<10000*M**3
        if not (lo or hi):continue
        for i,r in enumerate((True,lo,hi,(M//D)**6>1<<23)):counts[i]+=r
        a=lo*exact(D*D,7);b=hi*exact(W,8,11)
        for i,r in enumerate((exact(W,7),max(a,b),a,b,b*(not lo),0)):sums[i]+=r
    assert row[:4]==counts and row[4:6]==[0,0]
    for i,r in enumerate(sums):
        l,u=row[6+2*i:8+2*i]
        assert l<=r<=u
    print('fibrekit and exact sixteenth powers PASS',len(ps),*counts,*sums)
def manifest(b):
    assert b>=16 and b<=4096 and not b&(b-1)
    a=0
    base=Path(__file__).parent/'receipts'
    while a<b:
        z=max(16,2*a)
        allx=(base/f'crosssum_{a}_{z}.sha256').read_text().splitlines()
        xs=[s for s in allx if s.endswith('.x')]
        if a>=512:
            other=(base/f'view_{a}_{z}_run.sha256').read_text().splitlines()
            for u,v in zip(xs,other,strict=True):
                assert v.endswith('.bin')
                print(u);print(v)
        else:print(*xs,sep='\n')
        a=z
def down(x):return x*10**12>>76
def up(x):return ceil(F(x*10**12,1<<76))
def check(b):
    base=f'.work/inverseview{b}'
    data=[r.split() for r in Path(base+'.raw').read_text().splitlines()]
    tab={};ex={};inc={}
    for label,*m in data:
        j,*r=map(int,m)
        if label=='window':
            assert j not in tab and len(r)==20;tab[j]=r;continue
        assert label=='extra'
        lo,hi,c,n,u,v,d0,d1=r
        assert lo+64==hi and 101<=c<=127 and c%2 and n==u+v and 0<v
        assert (lo<<31)>>j==1 and 0<d0<=d1
        assert d0==(max(10000*c**4,lo<<30)+c-1)//c
        assert d1==min(hi<<30,c**6-1)//c
        ex[j]=ex.get(j,0)+v
        assert (lo,c) not in inc;inc[lo,c]=(v,d0,d1)
    assert sorted(tab)==list(range(23,b.bit_length()+30))
    known={};a=0
    while a<b:
        z=max(16,2*a)
        f=Path(__file__).parent/f'receipts/crosssum_{a}_{z}.stat'
        for s in f.read_text().splitlines():
            if s.startswith('window'):
                j,n,c,h=map(int,s.split()[1:5]);known[j]=(n,c,h)
        a=z
    print('j n D W C6 added removed S S* D W Wonly missing lo hi 1e12 largest x position and upper')
    for j,r in tab.items():
        n,d,w,c,k,m,*v=r[:-2];p,top=r[-2:]
        assert known.pop(j)==(n-k,c,w) and ex.get(j,0)==k and n>=d>=c+k and d+w>=n>=w
        assert k==m==0 or j>=40
        for i,(l,h) in enumerate(zip(v[::2],v[1::2],strict=True)):
            assert 0<=l<=h and (h-l)*10<=h
            if j<=39 or i in (3,4):assert (h-l)*1000<=h
        s,t,a1,a2,u1,u2,w1,w2,b1,b2,m1,m2=v
        assert a2<=t and a1<=s and u1+b1<=a1<=u1+w1 and u2+b2<=a2<=u2+w2
        assert b2<=w2 and m1<=m2<=u2
        assert (m1==m2==0)==(k==0)
        assert fk.is_inert(p) and (p>>j)==1
        h,g=fk.periods(p);D=lcm(h,g);M=p//2;W=h*g
        z=max(exact(D*D,7)*(D**6<M**5),exact(W,8,11)*(W*W<10000*M**3))
        assert 0<z<=top and (top-z)*1000<=top
        print(j,*r[:6],*(up(x) if i%2 else down(x) for i,x in enumerate(v)),p,up(top))
    assert not known
    if b>=512:
        assert sum(tab[j][1] for j in range(23,40))==1171246
        assert sum(tab[j][3] for j in range(23,40))==1061895
        assert tab[39][7]*1000<499*tab[31][6] and tab[39][9]*1000<523*tab[31][8]
        assert tab[39][10]*10000>9056*tab[39][9]
        assert tab[37][-2]==207307865467 and tab[37][-1]*100000<189*tab[37][8]
    print('added cells',len(inc),'added positions',sum(ex.values()))
    print('table bytes hash',len(Path(base+'.tbl').read_bytes()),sha256(Path(base+'.tbl').read_bytes()).hexdigest())
if __name__=='__main__':
    if sys.argv[1]=='table':table()
    elif sys.argv[1]=='manifest':manifest(int(sys.argv[2]))
    elif sys.argv[1]=='direct':
        direct(list(map(int,Path('.work/inverseview512.raw').read_text().splitlines()[0].split()[2:])))
    else:check(int(sys.argv[1]))
