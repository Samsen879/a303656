"""Here: bash code/twinview.sh 512"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil,isqrt,lcm
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk,floorroot
K=2048
def root(x,k):
    v=floorroot(x,k)
    assert v**k<=x<(v+1)**k
    return v
def cut(j):
    return root(1<<(43*j),250),root((4**290<<(51*j))//5**290,290)
def table():
    for j in range(23,43):print(*cut(j))
    for k in (11,19):
        for r in range(20):
            for b in range(K,2*K+1):
                print(root((b**k)<<(880+r-11*k),20))
def power(x,k,den):
    t=x**k<<1080
    return root(t//(den**20),20)
def direct(row):
    sums=[0]*6;counts=[0]*5;tied={}
    ps=fk.inert_primes(10**7+1,2**24)
    for p in ps:
        h,g=fk.order(9,p),fk.order(25,p)
        M=p//2;D=lcm(h,g);C=M//D;P=M*M//(h*g)
        high=10000*P**2>M;big=C**6>1<<23
        if not (high or big):continue
        sel=C**250>1<<(43*23)
        inside=big and (5*C)**290<=4**290<<(51*23)
        if inside:tied[C]=tied.get(C,F())+F(1,M)
        for i,v in enumerate((True,sel,high,big,inside)):counts[i]+=v
        v=power(C*C,19,p-1);b=power(P,11,p-1)
        a=v*sel;u=b*2//3*high
        m=max(power(C*C,19,1<<23)*sel,power(P,11,1<<23)*2//3*high)
        for i,n in enumerate((a,u,max(a,u),m,max(v,b),power(P,19,p-1))):sums[i]+=n
    assert row[:5]==counts
    assert max(tied.values(),default=0)*(1<<54)<=row[6]
    for i,v in enumerate(sums):
        l,h=row[7+2*i:9+2*i]
        assert l<=v<=h
    print('fibrekit and exact twentieth powers PASS',len(ps),*counts)
def check(b):
    base=f'.work/twinview{b}'
    raw=[list(map(int,r.split())) for r in Path(base+'.raw').read_text().splitlines()]
    assert [r[0] for r in raw]==list(range(23,b.bit_length()+30))
    jtab={}
    a=0
    while a<b:
        e=max(16,2*a)
        f=Path(__file__).parent/f'receipts/crosssum_{a}_{e}.stat'
        for r in f.read_text().splitlines():
            if r.startswith('window'):
                j,n,m,h=map(int,r.split()[1:5]);jtab[j]=(n,m,h)
        a=e
    print('j n sel high C6 T im ratio up 1e9 C P U U/X all product lo hi 1e9 pmax unit_up_x2^44')
    best=(0,0);extreme=(0,0)
    for j,*r in raw:
        n,sel,s,d,v,im,z=r[:7];p,h=r[-2:]
        assert len(r)==21 and (n,d,s)==jtab.pop(j) and 0<=sel<=d
        assert (z==im==0)==(v==0)
        ratio=isqrt(z*z*5**2*10**18//(13**2<<(108-j)))+int(z>0)
        assert not z or 0<im<=cut(j)[1] and im**6>1<<j
        vals=r[7:-2]
        c1,c2,p1,p2,t1,t2,x1,x2,a1,a2,b1,b2=vals
        for l,u in zip(vals[::2],vals[1::2]):assert 0<=l<=u and (u-l)*400<=u
        assert max(c1,p1)<=t1<=t2<=c2+p2 and t2<=x2<=2*t2 and x1<=2*t1+2*n
        assert t2<=a2 and a1<=b2
        assert fk.is_inert(p) and (p>>j)==1
        u,v0=fk.periods(p);M=p//2;C=M//lcm(u,v0);P=M*M//(u*v0)
        assert C**6>1<<j or 10000*P**2>M
        assert max(power(C*C,19,1<<j)*(C>cut(j)[0]),
                   power(P,11,1<<j)*2//3*(10000*P**2>M))<=h<<10
        if j==37:
            assert p==207307865467 and u==v0==880191 and C==117763
            term=power(C*C,19,1<<37)
            assert (term*10**9)>>54==31391133 and term*100>38*x2
        best=max(best,(x2,j));extreme=max(extreme,(ratio,j))
        print(j,*r[:6],ratio,*(ceil(F(x*10**9,1<<54)) if i%2 else (x*10**9>>54)
                               for i,x in enumerate(vals)),p,h)
    assert not jtab
    print('peak U/X up 1e9, j, peak cap ratio up 1e9, j',
          ceil(F(best[0]*10**9,1<<54)),best[1],*extreme)
    print('table bytes hash',len(Path(base+'.tbl').read_bytes()),sha256(Path(base+'.tbl').read_bytes()).hexdigest())
if __name__=='__main__':
    if sys.argv[1]=='table':table()
    elif sys.argv[1]=='direct':
        direct(list(map(int,Path('.work/twinview512.raw').read_text().splitlines()[0].split()))[1:])
    else:check(int(sys.argv[1]))
