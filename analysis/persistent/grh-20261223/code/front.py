"""Here: python3 -I -B -S code/front.py direct 272
Here: python3 -I -B -S code/front.py fused .work/fused0_256_0_3.csv
Here: python3 -I -B -S code/front.py price 512 8
Here: python3 -I -B -S code/front.py count 1024
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import ceil
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold import load,window,kept_count
from blend import sq,up,a,b,groupfee,root
from gram import items,profile
from marksum import prefix
from cost39 import factor,cuts
import selector
def booked(n):
    pp=profile(256,root)
    c=Counter({s:pp[s]['labels'] for s in range(16)})
    pos=256
    for f in sorted(root.glob('fold*_*.csv'),key=lambda f:int(f.stem[4:].split('_')[0])):
        i,j=map(int,f.stem[4:].split('_'))
        if j>n:continue
        t,_,_,R,_,_=load(f)
        assert t==('range',i,j,kept_count(i,j),1) and pos==i
        c.update({s:R[s] for s in range(16)})
        pos=j
    assert pos==n
    return c
def count(n):
    from pi4 import read_folds as read
    d=read()
    total=d[1<<39]-d[10**7]
    print('first 256',total)
    pos=256
    rows=parts=kept=size=0
    for f in sorted(root.glob('fold*_*.csv'),key=lambda f:int(f.stem[4:].split('_')[0])):
        i,j=map(int,f.stem[4:].split('_'))
        if j>n:continue
        t,_,_,R,B,z=load(f)
        assert t==('range',i,j,kept_count(i,j),1) and i==pos
        pos=j
        rows+=sum(B.values())
        parts+=1;size+=z
        kept+=sum(R[s] for s in range(t[3]))
        if j<<31 in d:assert total+rows==d[j<<31]-d[10**7]
        if j==512 or j%512==0:
            total+=rows
            print('end, batches, full labels, kept, bytes, total',j,parts,rows,kept,size,total)
            rows=parts=kept=size=0
    assert pos==n and not rows and total==d[n<<31]-d[10**7]
    print('vs pi4 PASS')
def direct(n):
    name=Path(f'.work/selplus_{n}_3_13')
    f=Path(str(name)+'.rows.csv')
    old=iter(csv.reader(open(root/'sel.csv')))
    N=booked(n)
    count=Counter();new=Counter();sample=[];prev=(0,0)
    for row in csv.reader(open(f)):
        p,q,h,g=map(int,row)
        assert prev<(q,p) and 10**7<p<(n<<31) and 3<=q<=31
        prev=(q,p)
        assert selector.fk.is_inert(p) and (h,g)==selector.fk.periods(p) and selector.fk.top_prime(p)==q
        count[q]+=1
        if p<1<<39:
            assert row==next(old)
            if count[q]<=4:sample.append(p)
        else:
            new[q]+=1
            if new[q]<=6 or new[q]%1543==0:sample.append(p)
    assert next(old,None) is None and list(count)==[3,5,7,11,13,17,19,23,29,31]
    assert count[3]==N[0] and sum(count.values())==N[0]+N[1] and max(count.values())<=65536
    print('fibrekit PASS',sum(count.values()),sum(new.values()),sha256(f.read_bytes()).hexdigest())
    print('sizes',*count.values())
    selector.compare(sample,program=str(name))
    second=Path(f'.work/selplus_{n}_17_31.rows.csv')
    if second.exists():assert f.read_bytes()==second.read_bytes()
    return count
def priced(n):
    lines=(root/f'selplus_{n}.txt').read_text().splitlines()
    _,*rec=lines[1].split()
    assert lines[0].startswith('fibrekit PASS ') and lines[1].startswith('sizes ') and len(rec)==10
    selector.sizes=Counter(dict(zip((3,5,7,11,13,17,19,23,29,31),map(int,rec))))
    counts=booked(n)
    assert sum(selector.sizes.values())==counts[0]+counts[1]==int(lines[0].split()[2])
    return selector.price([root/f'selplus_{n}_3_13.csv',root/f'selplus_{n}_17_31.csv'])
def fused(path):
    tag,G,O,R,_,_=load(path)
    name,lo,n,i,j=tag
    assert name=='fused' and lo==0
    pp=profile(256,root)
    counts=booked(n)
    raw=items(256,35)
    norm=[{} for _ in range(4)]
    for s,t in G.items():
        assert t['new']==counts[s] and t['groups']==pp[s]['groups']
        assert t['inner']>=pp[s]['ordered'] and t['visits']>=pp[s]['divs']
        assert t['peak']>=pp[s]['peak']
        old=sum(raw[s][k] for k in ('G0','Gi','Gc'))
        assert old<=t['Gi'] and (n>256 or old==t['Gi'])
        for k in ('L','U'):
            assert raw[s][k+'i']+raw[s][k+'c']<=t[k+'i']
        for c in range(4):
            k='P'+format(c,'02b') if c else 'R'
            norm[c][s]=sq(factor(s)*min(t['Gi'],O[s][k] if O[s] else t['Gi']))
    print('fused',n,i,j,'labels',sum(R.values()),'visits',sum(t['visits'] for t in G.values()),
          'terms',sum(t['inner'] for t in G.values()),'PASS')
    return norm
def price(n,stop):
    assert n in range(512,4097,512) and 2<=stop<=16
    sm=priced(n)
    _,span=prefix()
    first=min(n,512)
    d=window(256,first,start=stop)
    for k in range(first,n,512):
        e=window(k,k+512,start=2)
        d=[[x+y for x,y in zip(r,s)] for r,s in zip(d,e)]
    pos=2
    for path in sorted(root.glob(f'fused0_{first}_*_*.csv'),key=lambda f:int(f.stem.split('_')[2])):
        l,h=map(int,path.stem.split('_')[2:])
        if l>=stop:continue
        assert pos==l<h<=stop
        norm=fused(path)
        assert list(norm[0])==list(range(l,h))
        for c in range(4):
            for i in range(l,h):d[c][i]+=norm[c][i]
        pos=h
    assert pos==stop
    print('up x1e15 c, selector norm, fused norm, remaining norm, total square, norm, base, allowance x1e4, total')
    for c in range(4):
        for i in range(stop,35):d[c][i]+=span(c,i,i+1)
        assert d[c][:2]==[0,0]
        def piece(i,j=35):return sq(sum(z*z for z in d[c][i:j]))
        y=sm[c]+sum(z*z for z in d[c])
        v=[sq(y)]+[piece(i) for i in (22,26,30,31,32)]
        assert all(cuts[i]<=1<<k for i,k in zip((22,26,30,31,32),(18,21,24,28,32)))
        delta=sum(g*(g+2*h) for g,h in zip(groupfee,v))
        tail=b*b+2*b*sq(sum((g+h)**2 for g,h in zip(groupfee[2:],v[2:])))
        base=a+sq(y+delta+tail)
        k=ceil((F(1,5)-base)*10000)-1
        assert 0<k<2000 and base+F(k,10000)<F(1,5)
        print(c,*(up(x,15) for x in (sq(sm[c]),piece(2,stop),piece(stop),y,sq(y),base)),k,up(base+F(k,10000),15))
    return sm,d
if __name__=='__main__':
    mode,*args=sys.argv[1:]
    if mode=='direct':direct(int(args[0]))
    elif mode=='count':count(int(args[0]))
    elif mode=='fused':fused(args[0])
    else:
        assert mode=='price'
        price(*map(int,args))
