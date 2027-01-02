"""Here: python3 -I -B -S code/sign10.py build 6 >.work/aux6.txt
Here: python3 -I -B -S code/sign10.py check 6
"""
import sys
from pathlib import Path
from math import prod,gcd
from hashlib import sha256
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from curve import boundary,ix,starts,fk
P=[5,7,11,13,17,19,23]
def divisor(m):return 3*prod(p for j,p in enumerate(P) if m>>j&1)
top=1<<24
def read(path):
    with open(path) as f:
        head=f.readline().strip()
        for line in f:
            p,h,m,*w=map(int,line.split())
            yield p,h,m,w[::2],w[1::2]
def spec(s):
    if s==6:return [530,363,426,203],[880,900]
    if s==7:return [550,396,446,243],[880,900,930]
    raise ValueError(s)
def locate(s):return Path(f'.work/sign10_{s}.txt')
def check(s):
    path=locate(s)
    blocks=list(read(path))
    h=int(path.read_text().splitlines()[0].split()[-1])
    assert h==prod(P[:s])
    print(s,sha256(path.read_bytes()).hexdigest(),len(blocks),h)
    def compare(other,old):
        z=read(other)
        cnt=0
        for a,b in zip(blocks,z,strict=True):
            assert a[:3]==b[:3]
            for j in range(1<<old):
                u=ix(divisor(j),2) if other.name=='curve.txt' else j
                assert a[3][j+(1<<s)-(1<<old)]==b[3][u]
                cnt+=1
        print('agrees',other.name,cnt)
    compare(Path('.work/curve.txt'),4)
    if s>4:compare(locate(4),4)
    if s>6:compare(locate(6),6)
    if s==4:return
    raw=Path(f'code/receipts/aux{s}.txt').read_text().splitlines()
    _,k,*alphas=raw[0].split()
    assert int(k)==s and list(map(int,alphas))==spec(s)[1]
    _,*a=raw[1].split()
    rates=dict(zip(*[iter(map(int,a))]*2))
    assert len(rates)==61 and all(0<=x<=1000 for x in rates.values())
    b0={int(g):int(v) for g,v in (line.split() for line in raw[2:])}
    assert len(b0)==16
    W=defaultdict(list);t=0;columns=[None]*(1<<s)
    alphas=list(map(int,alphas));checks=0
    for p,h,m,lo,w in blocks:
        assert boundary(p)==boundary(h)
        t+=m*rates[boundary(p)]
        for j,r in enumerate(w):
            assert r<prod(P[:s])
            div=prod(y for i,y in enumerate(alphas,4) if j>>i&1)
            k=sum(j>>i&1 for i in range(4,s))
            assert lo[j]*10**6*1000**k>=t*b0[divisor(j%16)]*div
            checks+=1
            if t>0:
                z=(lo[j]*10**6//t,p,r,lo[j])
                if columns[j] is None or z<columns[j]:columns[j]=z
    for j,(_,p,r,v) in enumerate(columns):
        d=0;n=1
        for l in P[:s]:
            r,k=divmod(r,l)
            # Choose the residue 0 or the residue with forbidden q = k.
            x=0 if not k else (-pow(2*k,-1,l))%l
            d+=((x-d)*pow(n,-1,l)%l)*n
            n*=l
        assert r==0 and gcd(d,n)==divisor(j)//3
        W[p].append((d,v))
    a=b=1<<84
    batches=[];total=count=0
    for q in fk.primes_upto(top):
        if q<101:continue
        if not batches or q<=2048 or q in starts or q*128>batches[-1][0]*129:
            batches.append([q,0,[]])
        x,y=(8,5) if q<401 else (1,1)
        z=y*q*q*2**14
        upper=-(-x*b//z);lower=x*a//z
        a=a*(q-2)//q;b=-(-b*(q-2)//q)
        batches[-1][2].append((q,lower))
        batches[-1][1]+=upper
        total+=upper;count+=1
    credit=a>>49
    sig=prod(P[:s])
    atoms=[];seen=0;num=0
    for row,(p,m,more) in zip(blocks,reversed(batches),strict=True):
        assert row[:3]==(p,more[-1][0],m)
        if len(more)==1:atoms.extend(more)
        for d,v in W[p]:
            score=credit+sum(y for q,y in atoms if gcd(2*d*q+1,sig)>1)
            assert score==v
            num+=len(atoms);seen+=1
        if len(more)>1:atoms.extend(more)
    assert seen==1<<s and count==1077846 and credit==2698664226
    print('primes mass credit conditions witnesses tests',count,total,credit,checks,seen,num,'PASS')
def build(s):
    targets,alpha=spec(s)
    rows=list(read(locate(s)))
    assert len(rows)==1398
    rates={};prior=weight=0;pay=1000
    for p,h,m,lo,at in rows:
        e=boundary(p);weight+=m
        pay=min(pay,*((lo[j]*10**6//b-prior)//weight for j,b in enumerate(targets)))
        if p==e:
            assert 0<=pay<=1000
            rates[e]=pay;prior+=weight*pay;weight=0;pay=1000
    total=0;best=[1000]*16
    for p,h,m,lo,at in rows:
        total+=rates[boundary(p)]*m
        for j,v in enumerate(lo):
            div=prod(c for i,c in enumerate(alpha,4) if j>>i&1)
            k=sum(j>>i&1 for i in range(4,s))
            if total:best[j%16]=min(best[j%16],v*10**6*1000**k//(total*div))
    assert total==prior and max(best)==targets[0]
    print('extra',s,*alpha)
    print('rates',*(k for p in sorted(rates) for k in (p,rates[p])))
    for i,b in enumerate(best):print(divisor(i),b)
if __name__=='__main__':
    (check if sys.argv[1]=='check' else build)(int(sys.argv[2]))
