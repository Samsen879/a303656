# Replay: TMPDIR="$PWD/.work" timeout 7200 python3 -I -B -S code/siftrest_price.py | cmp - code/receipts/siftrest_price.txt
"""Prices for (5659), in units of 10^-18. All roots and checks use integers."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

ROOT=Path(__file__).resolve().parent/'receipts'
RATE=10**30
G=1<<40
QQ=10**18
B0=18483155233
OLD=(34141233798,39082543792,16525858103,24773022259)
def up(x,y):
    return -(-x//y)

def read(name):
    cells={}
    anchor={}
    for line in (ROOT/name).read_text().splitlines():
        z=line.split()
        if z[0]=='scale':
            assert int(z[2])==RATE
        elif z[0] in ('cell','anchor'):
            j,n,c,e,b,h=map(int,z[1:])
            assert c==min(e,b) and h>0 and c>0
            y=cells if z[0]=='cell' else anchor
            assert (j,n) not in y
            y[j,n]=c,h
    return cells,anchor

@lru_cache(None)
def exp2(x):
    # ceil(G*2**x)
    x=F(x)
    e=x.numerator+40*x.denominator
    d=x.denominator
    assert e>=0
    low,high=0,1<<up(e,d)
    while low+1<high:
        m=(low+high)//2
        if m**d>=1<<e:
            high=m
        else:
            low=m
    assert (high-1)**d < 1<<e <= high**d
    return high

@lru_cache(None)
def charge(delta):
    return 100*G+283*exp2(delta)

def plan(name,S,D,A,b=256,K=20,nz='',low=False,short=False,extra=False):
    fees=[0]*4
    tally=[0]*4
    for (j,n),(F0,H0) in S.items():
        a=t=0
        if nz=='N' and j>=96 and 4*(n-1)<j:
            a=charge(0)
        if nz=='P':
            delta=F(j-96,2 if j<96 else 12)
            if 2*(n-1)<F(j,2)+delta:
                a=charge(delta)
        if j>=b and n<=K:
            a=max(a,200*G*(1<<K))
        if short and j<b:
            if j>=13*n or (j>=216 and 6*(n-1)<j):
                a=max(a,200*G*(1<<n))
            if 9*(n+6)<j:
                a=max(a,200*exp2(F(j,9)-7))
        if low and 56<=j<96:
            d=-4 if j<64 else 0
            if 4*(n-1)<j+2*d:
                t=4*charge(d)
        fees[0]+=a*F0
        tally[0]+=a>0
        fees[1]+=t*H0
        tally[1]+=t>0
    for (j,n),(F0,H0) in D.items():
        if not extra:break
        if not ((j>=112 and n>=11) or (j>=160 and n>=9) or (j>=224 and n>=7)):
            continue
        delta=F(j-112,16) if n>=18 else F(0)
        if 2*(n-1)>=F(j,2)+delta:continue
        a=charge(delta)
        if j>=b and n>K and 6*n<=j:
            assert (j,n) in A and a<200*G*(1<<K)
            continue
        fees[2]+=a*F0
        tally[2]+=1
    for (j,n),(F0,H0) in A.items():
        if j>=b and n>K:
            fees[3]+=200*G*F0
            tally[3]+=1
    fees=[up(z*QQ,200*G*RATE) for z in fees]
    price=sum(fees)
    left=[z-up(price,10**6) for z in (B0,*OLD)]
    print('price',name,*fees,price,*left)
    print('used',name,*tally)
    return price

def main():
    S,Z=read('siftrest.txt')
    D,A=read('siftrest_full.txt')
    assert not Z
    assert set(S)=={(j,n) for j in range(41,256) for n in range(9,81) if 16*(n-1)<5*j}
    assert set(D)=={(j,n) for j in range(41,256) for n in range(7,81) if 16*(n-1)<5*j}
    assert set(A)=={(j,n) for j in range(184,256) for n in range(19,44) if 6*(n-1)<j}
    assert F(1415,1000)**2>2+F(1,G)
    assert F(2,1)*(1+F(1,G))*(F(353948,10**6)+F(1,4*G)) < F(1022*693,10**6)
    assert F(4486,1000)*(1+F(1,G))<F(449,100)
    print('tables',len(S),len(D),len(A))
    p=plan('N96',S,D,A,nz='N')
    assert p<504*10**12
    plan('P',S,D,A,nz='P')
    plan('U',S,D,A,low=True)
    plan('D',S,D,A,extra=True)
    for b in (190,192,200,208,216,224,232,240,248):
        K=19 if b<208 else 20
        p=plan('H'+str(b),S,D,A,b=b,K=K)
        if b==190:
            u=plan('E190',S,D,A,b=b,K=K,nz='N')
            assert u<18483*10**12
        if b>=200:
            u=plan('B'+str(b),S,D,A,b=b,K=K,nz='P',low=True,short=True,extra=True)
            if b==224:
                assert u<10**16
if __name__=='__main__':
    main()
