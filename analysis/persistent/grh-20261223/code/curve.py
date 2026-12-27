"""Here: python3 -I -B -S code/curve.py .work/curve.txt > .work/curve.csv
Here: python3 -I -B -S code/curve.py check code/receipts/curve.csv
"""
from math import gcd
from bisect import bisect_right
from collections import defaultdict
from pathlib import Path
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairedsift import fk,mask
from blocked import R,starts
G=[d for d in range(1,R+1) if R%d==0]
def ix(g,c):return G.index(g)*3+c-1
cuts=[s for s in starts if s>=401]
def boundary(q):return q if q<401 else cuts[bisect_right(cuts,q)-1]
def write(path):
    f=open(path)
    print(f.readline().strip())
    lines=[];tar=[(ix(d,2),a) for d,a in ((3,475),(15,294),(21,367))]
    # Each group starts at p. Its upper mass m includes the whole group.
    # A lower blocked suffix already includes the terminal compensation.
    store=[];prior=0;rates={};weight=0;pay=1000
    for line in f:
        p,h,m,*pairs=map(int,line.split())
        assert len(pairs)==192 and boundary(p)==boundary(h)
        lo=pairs[::2];at=pairs[1::2]
        e=boundary(p)
        store.append((p,e,m,lo,at))
        weight+=m
        pay=min(pay,*((lo[j]*10**6//b-prior)//weight for j,b in tar))
        if p==e:
            assert e not in rates and 0<=pay<=1000
            rates[e]=pay
            prior+=weight*pay
            weight=0;pay=1000
    assert weight==0
    print('rates',*(y for x in sorted(rates) for y in (x,rates[x])))
    total=0;best=[(1001,-1,-1)]*96
    for p,e,m,lo,at in store:
        total+=rates[e]*m
        assert total>0
        for j,a in enumerate(lo):
            b=a*10**6//total
            best[j]=min(best[j],(min(b,1000),at[j],p))
    assert total==prior and all(best[j][0]>=v for j,v in tar)
    for i,g in enumerate(G):
        print(101,g,*(y for x in best[3*i:3*i+3] for y in x),sep=',')
def read(path):
    with open(path) as f:
        line=f.readline().strip()
        tag,*row=f.readline().split()
        assert tag=='rates' and len(row)%2==0
        vals=dict(zip(*[iter(map(int,row))]*2))
        assert sorted(vals)==[p for p in fk.primes_upto(400) if p>97]+cuts
        assert all(0<=x<=1000 for x in vals.values())
        data=list(csv.reader(f))
    assert len(data)==32
    return line,vals,data
def check(path):
    line,rates,rows=read(path)
    witnesses=defaultdict(list)
    for (s,g,*data),d in zip(rows,G):
        assert int(g)==d and int(s)==101 and len(data)==9
        for c,(b,r,p) in enumerate(zip(*[iter(map(int,data))]*3),1):
            assert gcd(r,R)==d and p>=101 and 0<=b<=1000
            witnesses[p].append((c,b,r))
    P=1<<84
    a=b=P
    batches=[];total=0;cnt=0
    for p in fk.primes_upto(1<<24):
        if p<101:continue
        if not batches or p<=2048 or p in starts or p*128>batches[-1][0]*129:
            batches.append([p,0,[]])
        D=(p*p)<<14
        n,h=(8,5) if p<401 else (1,1)
        l=a*n//(D*h);u=-((-b*n)//(D*h))
        assert boundary(p)==boundary(batches[-1][0])
        batches[-1][1]+=u
        batches[-1][2].append((p%R,l))
        total+=u;cnt+=1
        a-=-((-2*a)//p)
        b-=(2*b)//p
        assert a<=b
    credit=a>>49
    assert line==f'Q {1<<24} groups {len(batches)} price {total} credit {credit}'
    assert 0<credit and total+credit<2**64
    test=[d for d in range(R) if gcd(d,R)==1]
    sums=[0]*R;amount=seen=checked=0
    for p,cost,primes in reversed(batches):
        amount+=rates[boundary(p)]*cost
        seen+=cost
        if len(primes)==1:
            a,b=primes[0];sums[a]+=b
        for c,b,r in witnesses[p]:
            x=credit+sum(sums[q] for q in test if not mask(q*r,c,R))
            assert b==min(1000,x*10**6//amount)
            checked+=1
        if len(primes)>1:
            for a,b in primes:sums[a]+=b
    assert len(batches)==1398 and cnt==1077846 and checked==96 and seen==total
    print('tops batches rates witnesses total credit weighted',cnt,len(batches),len(rates),checked,total,credit,amount,'PASS')
    for p in (101,149,251,397,401,601,1009,2003,4001,10007,30011,100003):
        print(p,rates[p])
if __name__=='__main__':
    if sys.argv[1]=='check':check(sys.argv[2])
    else:write(sys.argv[1])
