"""From here after bash code/multisign.sh 6 and bash code/slope.sh 7
python3 -I -B -S code/multibeta.py build >.work/multibeta.txt
python3 -I -B -S code/multibeta.py check code/receipts/multibeta.txt
"""
from pathlib import Path
from hashlib import sha256
from math import prod,gcd
from bisect import bisect_right
from collections import defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import slopecert as old
from slopecert import fk,credit,total,top,read,anchors,wt

source=Path('.work/multisign6.txt')
axes=old.P[1:]
factor=prod(axes)
cap=855
targets=(855,688,842,333)
classes=((0,1,-1,-1),(0,2,-1,3))
def raw():
    assert source.read_text().splitlines()[0]==f'Q {top} groups 1398 price {total} credit {credit} mod {factor}'
    blocks=list(read(source))
    assert len(blocks)==1398 and sum(m for l,h,m,a,w in blocks)==total
    return blocks
def build(blocks,dest=targets):
    # Use one schedule for both parities. Re-evaluate all constraints after choosing it.
    price=old.build(blocks,dest)[0]
    edges=list(price)
    used=0;best=[cap]*320
    for p,h,m,L,_ in blocks:
        used+=m*price[edges[bisect_right(edges,p)-1]]
        if used:best=[min(v,t*10**6//used) for v,t in zip(best,L,strict=True)]
    return price,best
def beta(best):
    return [tuple(-1 if w[t%4]<0 else best[t//4*5+w[t%4]] for w in classes) for t in range(256)]
def emit(price,best):
    print('rates',*(x for p in price for x in (p,price[p])))
    for i,(x,y) in enumerate(beta(best)):print(i,x,y)
def unpack(path):
    head,*tail=Path(path).read_text().splitlines()
    tag,*t=head.split()
    price=dict(zip(*[iter(map(int,t))]*2))
    assert tag=='rates' and len(t)==2*len(price) and list(price)==sorted(price) and min(price)==101
    assert all(0<=u<=1000 for u in price.values())
    pairs=[tuple(map(int,l.split())) for l in tail]
    assert len(pairs)==256 and [x[0] for x in pairs]==list(range(256))
    assert all(len(a)==3 and -1<=a[1]<=cap and -1<=a[2]<=cap for a in pairs)
    return price,[(x,y) for i,x,y in pairs]
def check(blocks,price,best):
    print('multisign SHA256 batches modulus',sha256(source.read_bytes()).hexdigest(),len(blocks),factor)
    print('rates min max',len(price),min(price.values()),max(price.values()))
    assert set(price).issubset(r[0] for r in blocks)
    W=defaultdict(list);lim=[None]*320;cum=checks=match=0
    edges=list(price)
    for row,prev in zip(blocks,old.raw(),strict=True):
        p,h,m,lo,w=row
        assert row[:3]==prev[:3] and bisect_right(edges,p)==bisect_right(edges,h)
        cum+=m*price[edges[bisect_right(edges,p)-1]]
        assert len(lo)==len(w)==320
        for j,r in enumerate(w):
            assert 0<=r<factor and credit<=lo[j]<=total+credit
            mask=0;ix=r
            for a,b in enumerate(axes):
                ix,t=divmod(ix,b)
                if not t:mask|=1<<a
            assert ix==0 and mask==j//5
            assert lo[j]*10**6>=cum*best[j]
            if j%5 in (3,4):
                assert lo[j]==prev[3][(mask<<1)+(j%5==3)]
                match+=1
            checks+=1
            if cum:
                pos=(lo[j]*10**6//cum,p,r,lo[j])
                if lim[j] is None or pos<lim[j]:lim[j]=pos
    for j,(b,p,r,v) in enumerate(lim):
        assert best[j]==min(b,cap)
        d=0;n=1
        for l in axes:
            r,k=divmod(r,l)
            s=0 if k==0 else -pow(2*k,-1,l)%l
            d+=(s-d)*pow(n,-1,l)%l*n
            n*=l
        assert r==0 and gcd(d,n)==prod(t for i,t in enumerate(axes) if (j//5)>>i&1)
        W[p].append((d,j%5,v))
    print('constraints agree weighted denominator first five',checks,match,cum,*best[:5])
    # Enumerate allowed classes directly from the two signs, not the max formula.
    masks=[set() for _ in range(5)]
    Q15=[q for q in range(15) if gcd(q,15)==1]
    for z in range(15):
        for c in (1,2,3):
            allowed=[]
            for i,q in enumerate(Q15):
                p=2*q*z+1
                if gcd(p,15)>1:continue
                if ((c>>1)*(p%3==1)+(c&1)*(p%5 in (2,3)))%2:allowed.append(i)
            idx=({1:(0,1,-1,-1),2:(-1,4,-1,3),3:(0,2,-1,3)}[c])[(z%3==0)+2*(z%5==0)]
            assert (idx<0)==(not allowed)
            if idx>=0:masks[idx].add(tuple(allowed))
    assert list(map(len,masks))==[8,4,4,1,4]
    a=b=1<<84
    batches=[];mass=count=0
    for q in fk.primes_upto(top):
        if q<101:continue
        if not batches or q<=2048 or q in anchors or q*128>batches[-1][0]*129:
            batches.append([q,0,[]])
        f=wt(q)/wt(top)
        div=f.denominator*q*q*2**14
        assert div<2**64 and b*f.numerator<2**128
        upper=-(-b*f.numerator//div);lower=a*f.numerator//div
        assert 0<lower<=upper
        a=a*(q-2)//q;b=-(-b*(q-2)//q)
        batches[-1][2].append((q,lower))
        batches[-1][1]+=upper
        mass+=upper;count+=1
    assert a>>49==credit and total==mass and count==1077846
    atoms=[];seen=num=low=0;cache={}
    for row,(p,m,more) in zip(blocks,reversed(batches),strict=True):
        assert row[:3]==(p,more[-1][0],m)
        if len(more)==1:atoms.extend(more);low+=more[0][1]
        for d,k,v in W[p]:
            i,A=cache.setdefault(d,(0,[0]*15))
            for u in range(i,len(atoms)):
                q,y=atoms[u]
                if gcd(2*d*q+1,factor)==1:A[q%15]+=y
            cache[d]=(len(atoms),A)
            z=credit+low-max(sum(A[Q15[i]] for i in I) for I in masks[k])
            assert v==z,(d,k,p,v,z)
            num+=len(atoms)-i;seen+=1
        if len(more)>1:atoms.extend(more);low+=sum(x[1] for x in more)
    assert seen==320 and checks==1398*320 and match==1398*128
    print('primes mass credit witnesses tests',count,total,credit,seen,num,'PASS')
if __name__=='__main__':
    blocks=raw()
    if sys.argv[1]=='build':emit(*build(blocks))
    else:
        assert sys.argv[1]=='check'
        price,b=unpack(sys.argv[2])
        a,best=build(blocks)
        assert price==a and b==beta(best)
        check(blocks,a,best)
