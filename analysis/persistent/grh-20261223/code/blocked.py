"""Here: python3 -I -B -S code/blocked.py"""
import csv,sys
from math import gcd
from pathlib import Path
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairedsift import mask,fk
R=15015
starts=[101,151,251,401,601,1009,2003,4001,10007,30011,100003]
def check():
    root=Path(__file__).resolve().parent/'receipts'
    f=(root/'blocked.csv').open()
    line=f.readline()
    assert next(f).startswith('start,gcd,')
    witness=defaultdict(list)
    rows={}
    for a,r,*tail in csv.reader(f):
        h=int(a);g=int(r);assert (h,g) not in rows
        rows[h,g]=tuple(map(int,tail[::3]))
        for c,(b,d,p) in enumerate(zip(*[iter(map(int,tail))]*3),1):
            assert gcd(d,R)==g and h<=p and 0<=b<=1000
            witness[p].append((c,b,d))
    assert sorted(rows)==[(h,g) for h in starts for g in range(1,R+1) if R%g==0]
    # Independent list from fibrekit. Compute the cost of every reported witness
    # directly modulo R, without the tensor contraction.
    P=1<<84
    a=b=P
    batches=[];total=0;cnt=0
    for p in fk.primes_upto(1<<24):
        if p<101:continue
        if not batches or p<=2048 or p in starts or p*128>batches[-1][0]*129:
            batches.append([p,0,[]])
        D=(p*p)<<14
        l=a//D;u=-((-b)//D)
        batches[-1][1]+=u
        batches[-1][2].append((p%R,l))
        total+=u;cnt+=1
        a-= -((-2*a)//p)
        b-= (2*b)//p
        assert a<=b
    credit=a>>49
    assert line.rstrip()==f'Q {1<<24} groups {len(batches)} price {total} credit {credit}'
    assert all(s in [x[0] for x in batches] for s in starts)
    u=checks=0
    test=[d for d in range(R) if gcd(d,R)==1]
    sums=[0]*R
    for start,cost,data in reversed(batches):
        u+=cost
        if len(data)==1:
            r,t=data[0];sums[r]+=t
        for c,b,d in witness.get(start,()):
            v=credit+sum(sums[q] for q in test if not mask(q*d,c,R))
            assert min(1000,v*1000//u)==b
            checks+=1
        if len(data)>1:
            for r,t in data:sums[r]+=t
    assert u==total and checks==len(rows)*3
    for g in range(1,R+1):
        if R%g:continue
        values=list(zip(*(rows[h,g] for h in starts)))
        assert all(sorted(v)==list(v) for v in values)
    print('prime tops',cnt,'groups',len(batches),'residues',len(test),'witnesses',checks,'PASS')
    for h in (101,251,401,1009,4001):
        for g in (1,3,15,105,15015):
            print(h,g,*rows[h,g])
if __name__=='__main__':check()
