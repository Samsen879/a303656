"""Here: python3 -I -B -S code/holdcheck.py samples | cmp - code/receipts/holdsample.txt"""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from math import ceil,isqrt,gcd,lcm,prod
from hashlib import sha256
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordscale import fk,R,volume,UN
from charged import floorroot
samples=(128,256,512,1024,2048,4095)
def lg(n):
    assert n>0
    return n.bit_length()-1
def read(a,b,mode='run',base=R):
    j=lg(a)+31
    assert 128<=a<b<=4096 and lg(b-1)+31==j
    cells={}
    with (base/f'holdout_{a}_{b}_{mode}.txt').open() as f:
        total=0
        blocks={}
        for i in range(a,b):
            key,t,x=next(f).split()
            assert key=='block' and int(t)==i
            blocks[i]=int(x)
            total+=int(x)
        line=next(f).split()
        assert line[0]=='summary'
        lo,hi,n,admit,*steps=map(int,line[1:])
        assert (lo,hi,n)==(a,b,total) and sum(steps)==n and len(steps)==12
        assert steps[11]==admit and min(steps)>=0
        for s in f:
            k,*row=s.split()
            assert k=='cell'
            d,w,m,box,rare,act,hi,high,either,x,y,v=map(int,row)
            assert 0<=w<=d<j and (d,w) not in cells and 0<m
            assert (box==m if 3*(d+w)<5*j else box==0 and high==m)
            assert 0<=hi<=act<=rare<=box and 0<=high<=either<=min(high+hi,m)
            assert max(x,y)<=v<=x+y and act<=min(x,y)
            assert (act>0)==(v>0)
            cells[d,w]=(m,box,rare,act,hi,high,either,x,y,v)
        assert sum(t[0] for t in cells.values())<=admit
    return blocks,admit,steps,cells
def cell(p,h,g):
    j=lg(p);D=lcm(h,g);n=gcd(h,g);M=p//2
    assert D*n==h*g and M%D==0
    C=M//D;P=M*M//(h*g)
    d,w=lg(D),lg(n)
    box=3*(d+w)<5*j
    rare=(h*g)**3<M**5
    active=P**3>1<<j
    small=C**6>1<<j
    high=10000*P*P>M
    assert rare==(P**3>M)
    if not (box or high):return None
    x=y=0
    if active:
        x=C*C
        e=max(0,(P.bit_length()-16)//5)
        assert (P>>(5*e))<2**20 and (not e or P>>(5*(e-1))>=2**20)
        u=1+((P-1)>>(5*e))
        y=(1+floorroot(u**3-1,5))<<(3*e)
        assert y**5>=P**3
    return (d,w),(1,box,rare,active,small,high,small or high,x,y,max(x,y))
def add(cells,d,t):
    cells[d]=tuple(x+y for x,y in zip(cells.get(d,(0,)*10),t,strict=True))
def verify_bill(sums,p,h,g,primes,flags):
    # Work from the two orders and their support, independently of the C++ entry.
    D=lcm(h,g)
    roots=sorted(r for r in primes if D%r==0)
    q=roots[-1]
    k=F(4,3) if q<=31 else F(1)
    w=k*prod(F(4,3) if r<=31 else 2 for r in roots[:-1])
    S=1280
    def fits(v):return (F(v,S*D))**3*(h*g)**2>=F(21,10)**3
    v=S
    if not fits(v):
        hi=2*v
        while not fits(hi):hi*=2
        while hi>v+1:
            mid=(hi+v)//2
            if fits(mid):hi=mid
            else:v=mid
        v=hi
    assert fits(v) and (v==S or not fits(v-1))
    A=(1<<64)*5*w/(S*D)
    for t,z in enumerate(flags):
        if z:
            row=sums[t];row[0]+=1;row[1]+=v>S
            row[2]+=int(max(S,v-1)*A);row[3]+=ceil(v*A)
def scalar(i,prices=False,extra=None,cashrow=None):
    # Independent sieve on all consecutive integers. Factor only the surviving M.
    lo=i<<31;size=1<<22;last=lo+size
    ps=fk.primes_upto(isqrt(last))[1:]
    prime=bytearray([1])*size
    for q in ps:
        first=(-lo)%q
        prime[first::q]=bytes(len(range(first,size,q)))
    keys={p//2:[] for p in range(lo+3,last,4) if prime[p-lo]}
    for q in ps:
        if 2*q*q>last:break
        for m in range((lo//2//q+1)*q,last//2,q):
            if m in keys:keys[m].append(q)
    made={}
    sums=[[0]*4 for _ in range(4)]
    steps=[0]*12;ref=0
    j=lg(lo)
    for idx,(m,L) in enumerate(keys.items()):
        p=2*m+1;r=m
        for q in L:
            assert r%q==0
            while r%q==0:r//=q
        if r>1:L.append(r)
        def order(base):
            t=m
            for q in reversed(L):
                while t%q==0 and pow(base,t//q,p)==1:t//=q
            assert pow(base,t,p)==1
            return t
        h,g=order(9),order(25)
        if idx%601==0:
            assert fk.is_inert(p) and fk.periods(p)==(h,g)
            ref+=1
        known=1
        for u,q in enumerate(reversed(L)):
            if (m//h)%q==0:assert pow(9,m//q,p)==1
            if (m//g)%q==0:assert pow(25,m//q,p)==1
            z=q
            while m%(z*q)==0:z*=q
            known*=z**(int(h%z==0)+int(g%z==0))
            if lg(known)>=(5*j+2)//3+1:
                steps[u]+=1;break
        else:steps[11]+=1
        c=cell(p,h,g)
        if cashrow:cashrow(p,h,g)
        if extra and (h*g)**3<m**5:extra(p,h,g)
        if c:
            add(made,*c)
            if prices:verify_bill(sums,p,h,g,L,[c[1][z] for z in (1,2,3,6)])
    if prices:
        for idx,row in enumerate((R/f'holdprice_{i}_{i+1}_sample.fees').read_text().splitlines()):
            assert [j,idx]+sums[idx]==list(map(int,row.split()))
        assert idx==3
        print('fees',i,'kept',*(v[0] for v in sums),'over',*(v[1] for v in sums),flush=True)
    b,a,t,tab=read(i,i+1,'sample')
    assert b=={i:len(keys)} and t==steps and a==steps[11] and tab==made
    print('sample',i,len(keys),'ref',ref,'admit',a,'cells',len(made),
          'rows',sum(x[0] for x in made.values()),flush=True)
    return len(keys),ref
def inclusion():
    assert prod(fk.primes_upto(41)[1:])>=1<<42
    assert 100*2**43<2**52
    for j in range(38,43):
        cut=(5*j+2)//3+1
        assert 10000*(1<<(2*(2*j-cut))) < 1<<(j-1)
        assert 3*(cut-1)>=5*j
        print('j',j,'bits',cut,'P below',1<<(2*j-cut))
if __name__=='__main__' and sys.argv[1:] in (['samples'],['pricing']):
    inclusion()
    runs=[scalar(i,sys.argv[1]=='pricing') for i in samples]
    print('total',sum(x for x,_ in runs),'ref',sum(t for _,t in runs))

def combine(lo,hi):
    blocks={};cells={};admit=0
    assert 128<=lo<hi<=4096 and lo%64==hi%64==0
    for i in range(lo,hi,64):
        tab,a,_,out=read(i,i+64)
        assert not blocks.keys()&tab.keys()
        blocks.update(tab);admit+=a
        for key,t in out.items():add(cells,(lg(i)+31,*key),t)
    seen=set()
    for f in sorted(R.glob('fold[0-9]*_[0-9]*.csv')):
        for line in csv.reader(f.open()):
            if not line or line[0]!='block':continue
            i,left,right,n=map(int,line[1:])
            if lo<=i<hi:
                assert i>=256 and (left,right,n)==(i<<31,(i+1)<<31,blocks[i])
                assert i not in seen
                seen.add(i)
    assert len(seen)==max(0,hi-max(lo,256))
    if lo==128:
        assert hi>=256
        before={}
        with (R/'ordbins_32_256.csv').open() as f:
            next(f)
            for line in f:
                j,d,w,u,a,b,c,h=map(int,line.split(','))
                if j!=38:continue
                nbox=u if 3*(d+w)<5*j else 0
                before[d,w]=(u,nbox,h,a+b+c)
                got=cells.get((38,d,w),(0,)*10)
                # At j=38 C^6>X already implies the second cutoff.
                assert (nbox,h,a+b+c,a+b+c)==(got[1],got[4],got[5],got[6])
                assert got[0]==max(nbox,a+b+c)
        assert all((d,w) in before for j,d,w in cells if j==38)
        assert sum(v[0] for v in before.values())==sum(blocks[i] for i in range(128,256))
        old=[list(map(int,t.split())) for t in (R/'ordmoment.txt').read_text().splitlines() if t.startswith('38 ')]
        assert len(old)==1
        old=old[0]
        v=[sum(t[k] for (j,d,w),t in cells.items() if j==38) for k in range(10)]
        assert (v[3],v[5])==(old[2],old[3])
        assert old[16]*(1<<38)<=v[7]*UN<=old[17]*(1<<38)
        print('j38 compared',len(before),'cells, box',v[1],'active',v[3])
    print('blocks',lo,hi,'n',sum(blocks.values()),'admit',admit,'fold',len(seen),'cells',len(cells))
    for j in sorted(set(lg(i)+31 for i in blocks)):
        n=sum(m for i,m in blocks.items() if lg(i)+31==j)
        v=[sum(t[k] for (y,d,w),t in cells.items() if y==j) for k in range(10)]
        print('j',j,'n',n,'kept box rare active C6 high union',*v[:7],
              'C2 P.6 max up x1e8',*(ceil(F(x*UN,1<<j)) for x in v[7:]))
    return cells
def subset(cells,lo,hi,stop):
    assert stop>=hi
    path=Path('.work')/f'selplus_{stop}_3_13.rows.csv'
    head=(R/f'selplus_{stop}.txt').read_text().splitlines()[0].split()
    assert head[:2]==['fibrekit','PASS']
    assert sha256(path.read_bytes()).hexdigest()==head[-1]
    count=0;part={}
    for p,q,h,g in csv.reader(path.open()):
        p,q,h,g=map(int,(p,q,h,g))
        if lo<<31<p<hi<<31:
            assert 3<=q<=31 and p%4==3 and p//2%lcm(h,g)==0
            count+=1;t=cell(p,h,g)
            if t:
                dw,v=t
                add(part,(lg(p),*dw),v)
    assert all(all(x<=y for x,y in zip(t,cells[k],strict=True)) for k,t in part.items())
    print('sub',stop,'available',count,'inside',sum(v[0] for v in part.values()),'cells',len(part))
def ratios(cells,lo,hi):
    # Truncated tests. Every interval printed includes each complete lower bin.
    assert lo==128 and hi>=256
    base=Counter()
    for a,b in ((0,32),(32,256)):
        with (R/f'ordbins_{a}_{b}.csv').open() as f:
            next(f)
            for line in f:
                j,d,w,u,*_=map(int,line.split(','))
                if j<38 and 3*(d+w)<5*j:base[j,min(d,d//2+w-3)]+=u
    for (j,d,w),v in cells.items():
        if v[1]>0:base[j,min(d,d//2+w-3)]+=v[1]
    print('test up to block',hi,'J z rows count largest x1e8 total minz')
    for J in range(23,lg(hi-1)+32):
        tab=Counter()
        for (j,z),n in base.items():
            if j>=J:tab[z]+=n
        val,z=max((n/volume(z,J,0),z) for z,n in tab.items())
        bound=ceil(UN*val)
        assert tab[z]>F(bound-1,UN)*volume(z,J,1)
        print(J,z,len(tab),tab[z],bound,sum(tab.values()),min(tab))
if __name__=='__main__' and sys.argv[1:2]==['check']:
    low,high,stop=map(int,sys.argv[2:])
    inclusion()
    data=combine(low,high)
    if stop:subset(data,low,high,stop)
    if low==128:ratios(data,low,high)
