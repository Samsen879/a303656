"""After bash code/slope.sh 7, from here
python3 -I -B -S code/slopecert.py build >.work/slopebeta.txt
python3 -I -B -S code/slopecert.py check code/receipts/slopebeta.txt
"""
import sys
from pathlib import Path
from math import prod,gcd
from fractions import Fraction as F
from hashlib import sha256
from collections import defaultdict
from bisect import bisect_right
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sign10 import P,divisor,top,read,fk
source=Path('.work/slope7.txt')
anchors=[401,601,1009,2003,3001,4001,10007,30011,100003]
credit=2698664226
total=3250096581382668732
factor=prod(P)
def wt(p):
    if p<101:return F(6)
    if p<401:return F(12,5)
    if p<1001:return F(3,2)
    if p<3001:return F(4,3)
    if p<9974:return F(6,5)
    return F(23,20)
def raw():
    assert source.read_text().splitlines()[0]==f'Q {top} groups 1398 price {total} credit {credit} mod {factor}'
    blocks=list(read(source))
    assert len(blocks)==1398 and sum(m for l,h,m,a,w in blocks)==total
    return blocks
def build(blocks,dest=(550,396,446,243),ratio=(5,4)):
    # Choose breakpoints first, then greedily fill each piece from the right.
    edges=[]
    for p,h,m,L,w in reversed(blocks):
        if p<401 or p in anchors or (p<=100003 and p*ratio[1]>=edges[-1]*ratio[0]):edges.append(p)
    price={};prev=mass=0;val=1000
    for p,h,m,L,w in blocks:
        mass+=m
        val=min(val,*((L[i]*10**6//z-prev)//mass for i,z in enumerate(dest)))
        if p in edges:
            assert 0<=val<=1000
            price[p]=val
            prev+=val*mass;mass=0;val=1000
    assert not mass
    best=[550]*128
    used=0
    for p,h,m,L,w in blocks:
        used+=m*price[edges[bisect_right(edges,p)-1]]
        if used:best=[min(v,t*10**6//used) for v,t in zip(best,L)]
    return {p:price[p] for p in edges},best
def emit(price,best):
    print('rates',*(x for p in price for x in (p,price[p])))
    for i,c in enumerate(best):print(i,c)
def unpack(path):
    head,*tail=Path(path).read_text().splitlines()
    tag,*t=head.split()
    price=dict(zip(*[iter(map(int,t))]*2))
    assert tag=='rates' and len(t)==2*len(price) and list(price)==sorted(price) and min(price)==101
    assert all(0<=u<=1000 for u in price.values())
    pairs=[tuple(map(int,l.split())) for l in tail]
    assert len(pairs)==128 and [x[0] for x in pairs]==list(range(128))
    beta=[u for i,u in pairs]
    assert min(beta)>=0 and max(beta)==550
    return price,beta
def check(blocks,price,beta):
    print('slope SHA256 batches modulus',sha256(source.read_bytes()).hexdigest(),len(blocks),factor)
    print('rates min max',len(price),min(price.values()),max(price.values()))
    assert set(price).issubset(r[0] for r in blocks)
    W=defaultdict(list);lim=[None]*128;cum=checks=0
    edges=list(price)
    for p,h,m,lo,w in blocks:
        assert bisect_right(edges,p)==bisect_right(edges,h)
        cum+=m*price[edges[bisect_right(edges,p)-1]]
        assert len(lo)==len(w)==128
        for j,r in enumerate(w):
            assert 0<=r<factor and credit<=lo[j]<=total+credit
            assert lo[j]*10**6>=cum*beta[j]
            checks+=1
            if cum:
                pos=(lo[j]*10**6//cum,p,r,lo[j])
                if lim[j] is None or pos<lim[j]:lim[j]=pos
    for j,(b,p,r,v) in enumerate(lim):
        assert beta[j]==min(b,550)
        # Construct the representative from the maximizer's excluded residues.
        d=0;n=1
        for l in P:
            r,k=divmod(r,l)
            s=0 if k==0 else -pow(2*k,-1,l)%l
            d+=(s-d)*pow(n,-1,l)%l*n
            n*=l
        assert r==0 and gcd(d,n)==divisor(j)//3
        W[p].append((d,v))
    print('constraints',checks,'weighted denominator',cum,'first four',*beta[:4])
    a=b=1<<84;prev=0
    batches=[];mass=count=0
    for q in fk.primes_upto(top):
        if q<101:continue
        if not batches or q<=2048 or q in anchors or q*128>batches[-1][0]*129:
            batches.append([q,0,[]])
        f=wt(q)/wt(top)
        assert q/f>=prev and f>=1
        prev=q/f
        div=f.denominator*q*q*2**14
        assert div<2**64 and b*f.numerator<2**128
        upper=-(-b*f.numerator//div);lower=a*f.numerator//div
        assert 0<lower<=upper
        a=a*(q-2)//q;b=-(-b*(q-2)//q)
        batches[-1][2].append((q,lower))
        batches[-1][1]+=upper
        mass+=upper;count+=1
    assert a>>49==credit and total==mass and count==1077846
    atoms=[];seen=num=0
    for row,(p,m,more) in zip(blocks,reversed(batches),strict=True):
        assert row[:3]==(p,more[-1][0],m)
        if len(more)==1:atoms.extend(more)
        for d,v in W[p]:
            z=credit+sum(y for q,y in atoms if gcd(2*d*q+1,factor)>1)
            assert z==v
            num+=len(atoms);seen+=1
        if len(more)>1:atoms.extend(more)
    assert seen==128 and checks==1398*128
    print('primes mass credit witnesses tests',count,total,credit,seen,num,'PASS')
if __name__=='__main__':
    blocks=raw()
    if sys.argv[1]=='build':emit(*build(blocks))
    else:
        assert sys.argv[1]=='check'
        A=unpack(sys.argv[2])
        assert A==build(blocks)
        check(blocks,*A)
