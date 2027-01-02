"""Here: bash code/orderpool.sh 0 16 && python3 -I -B -S code/orderpool.py 0 16"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil,comb,isqrt,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk
R=Path(__file__).parent/'receipts'
def root32(z):
    a=z
    for _ in range(5):a=isqrt(a)
    assert a**32<=z<(a+1)**32
    return a
def zero(d,m):
    return root32((m**40<<(88*32))//d**29)
def inside(l,h,a,n):
    assert 0<=l<=a<=a+n<=h
def parse(lines):
    vals=[]
    for r,key,n in zip(lines,['union','largeC','Z102','S62'],[9,6,8,2],strict=True):
        name,*row=r.split()
        assert key==name and len(row)==n
        vals.append(list(map(int,row)))
    return vals
def direct(t):
    u,c,z,s=parse(t)
    ps=fk.inert_primes(10**7+1,2**24)
    rows=defaultdict(list)
    large=Counter()
    ss=k=0
    for p in ps:
        h,g=fk.order(9,p),fk.order(25,p)
        d=lcm(h,g);M=p//2;P=M*M//(h*g)
        C=M//d
        a=C**6>1<<23;b=10000*P**2>M
        if a:large[d]+=1
        if b:
            ss+=isqrt((1<<124)//(h*g))
            k+=1
        if a or b:rows[d].append(h*g)
    def summary(ns):
        return [len(ns),sum(m>1 for m in ns),sum(comb(m,2) for m in ns),max(ns),0]
    N=list(map(len,rows.values()))
    assert u==[sum(N),sum(large.values()),k,sum(large.values())+k-sum(N),*summary(N)]
    assert c==summary(large.values())+[0]
    inside(*s,ss,k)
    for i in (0,1):
        price=sum(root32(((d**3*(1 if i else len(r))**8)<<(88*32))//v**16)
                  for d,r in rows.items() for v in r)
        inside(z[i*2],z[i*2+1],price,u[0])
        no=sum(zero(d,m-i) for d,m in large.items() if m>i)
        inside(z[i*2+4],z[i*2+5],no,sum(m>i for m in large.values()))
    print('fibrekit direct, all at 10^7 < p < 2^24, integer powers',len(ps),*u[:4],'PASS')
def check(a,b):
    name=f'.work/orderpool_{a}_{b}'
    def data(s):return Path(name+'.'+s).read_text().splitlines()
    lines=data('stat')
    if (a,b)==(0,16):
        assert lines[-5]=='test24'
        direct(lines[-4:]);lines=lines[:-5]
    u,c,z,s=parse(lines[-4:])
    n,m,h,ov,ds,nrep,npairs,maxn,ncross=u
    cm,cmr,mpairs,maxm,mcross,crosspairs=c
    expected=[];nums=[0]*4;e=a;labels=0;within=0
    while e<b:
        f=max(16,2*e)
        assert f<=b
        g=f'crosssum_{e}_{f}.stat'
        src=R/g if (R/g).is_file() else Path('.work')/g
        for line in src.read_text().splitlines():
            k,*r=line.split()
            if k=='part':
                expected.append(line);labels+=int(r[2])
            else:
                assert k=='window'
                vals=list(map(int,r))
                within+=vals[1]-vals[7]
                for i in range(4):nums[i]+=vals[i+1]
        e=f
    assert lines[:-4]==expected and nums==u[:4] and n+ov==m+h
    assert 0<cm<=ds<=n and 0<=mcross<=ncross<=nrep<=min(ds,n-ds)
    assert 0<=cmr<=min(nrep,m-cm) and 1<=maxm<=maxn
    assert n-ds>=within+ncross and n-ds<=npairs<=maxn*(n-ds)//2
    if maxn<=3:assert npairs==2*(n-ds)-nrep
    assert s[1]-s[0]==h and 0<s[0]
    assert all(0<=l<=r and (r-l)*10**4<=l for l,r in zip(z[::2],z[1::2]))
    assert z[0]<=z[2]*maxn and z[1]>=z[3]>=z[5]>=z[7]
    prev=extra=pcnt=wc=xc=gc=ac=cc=tcost=pcost=diff=0;mx=int(bool(cm))
    for line in data('pairs'):
        d,y,first,last,same,*other=map(int,line.split())
        pr=[first,*other,last]
        assert d>prev and y==len(pr)>=2 and sorted(set(pr))==pr
        prev=d;mx=max(mx,y)
        js=Counter()
        for p in pr:
            assert max(10**7,a<<31)<p<b<<31 and fk.is_inert(p)
            j=p.bit_length()-1;js[j]+=1
            assert lcm(*fk.periods(p))==d and (p//2//d)**6>1<<j
        assert same==sum(comb(t,2) for t in js.values())
        gc+=1;extra+=y-1;pcnt+=comb(y,2);wc+=same;xc+=int(len(js)>1)
        t=zero(d,y-1);w=zero(d,1)
        assert y==2 or t<=(w+1)*comb(y,2)
        assert zero(d,y)<=(w+1)*(y+comb(y,2))
        tcost+=t;pcost+=w*comb(y,2);diff+=zero(d,y)-y*w
        if len(js)>1:ac+=t
        if p.bit_length()!=first.bit_length():cc+=w*(comb(y,2)-same)
    assert [gc,pcnt,mx,xc,pcnt-wc]==c[1:] and cm+extra==m
    inside(z[6],z[7],tcost,gc)
    assert tcost<=pcost+pcnt and 0<=diff<=pcost+pcnt+extra+gc
    print('a b labels n m high both d repeated pairs maxN cross')
    print(a,b,labels,*u)
    print('largeC d repeated pairs maxM cross crosspairs')
    print(*c)
    print('Z Z_base Z0 fictive_m-1 S lo hi x1e15')
    for l,r,t in [*(zip(z[::2],z[1::2],[102]*4)),(*s,62)]:
        print((l*10**15)>>t,ceil(F(r*10**15,1<<t)))
    print('fictive_m-1 cross-group lo x1e18, pairs hi x1e18, cross-pairs lo x1e18')
    print(ac*10**18>>102,ceil(F((pcost+pcnt)*10**18,1<<102)),cc*10**18>>102)
    print('Z / Z_base - 1 up x1e9, fictive_m-1 / Z0 up x1e9')
    print(ceil(F((z[1]-z[2])*10**9,z[2])),ceil(F(z[7]*10**9,z[4])))
    print('PASS')
if __name__=='__main__':check(int(sys.argv[1]),int(sys.argv[2]))
