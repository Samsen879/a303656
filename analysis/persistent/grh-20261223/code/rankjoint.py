"""Here: python3 -I -B -S code/rankjoint.py 128 | cmp - code/receipts/rankjoint_128.txt"""
import sys
from pathlib import Path
from math import ceil
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cofrank import readcf,D,S,T,R,FAR,up,ranks,grids
from rankmix import plans,norm
from cellbudget import lower,cap
from functools import lru_cache
def cells(b):
    n=40*b
    chk,w=readcf(20,b)
    a=[[0]*(n+1) for i in range(33)]
    for line in (R/f'cofactor_20_{b}.columns').read_text().splitlines():
        j,k,r=map(int,line.split())
        assert 1<=j<20 and j*b<=k<=n and not a[j][k] and r>0
        a[j][k]=r
    assert [sum(h) for h in zip(*a)]==chk
    h=(R/'cellfar_32.txt').read_text().splitlines()
    L=int(h[3].split()[-2]);W=sum(w)
    for j,row in enumerate(h[4:],20):
        k,count,x,y,lo,hi,s,t=map(int,row.split())
        assert k==j
        for i,v in enumerate(w): a[j][min(n,i+b*(j+1))]+=up(v*y,FAR)
        a[j][n]+=up(W*(hi*FAR-(L-FAR)*x),L*FAR)
    Q=F(W*t,L)
    # Combine j>=32 into one column for the cofactor-only test.
    z=0
    tail=[]
    for j in range(32,49):
        Q*=F(j,j-4)
        u=Q*F(2,j<<j)
        z+=u*(1 if j<48 else F(5,2))
        tail.append((j,u*(1 if j<48 else F(8,3))))
    a[32][-1]=ceil(z)
    assert [sum(h) for h in zip(*a)]==grids(b)
    a[32][-1]=0
    return [(j,i,r) for j,h in enumerate(a) for i,r in enumerate(h) if r],tail
@lru_cache(None)
def height(j,i):
    a,y=cap(j,i)
    return up(max(lower(a)+1,min(1<<64,lower(y)+1)),4)
def price(b):
    data,tail=cells(b)
    count=sorted({1}|{x for v in plans.values() for l,x,m in v})
    h={x:[] for x in count}
    for k,v in ranks(b,19,count):
        for i,r in zip(count,v):h[i].append(r)
    for v in h.values():
        v.reverse()
        assert all(a>=b for a,b in zip(v,v[1:]))
    def fee(P):
        w=[max(r*h[x][max(0,L*b-i)] for L,x,r in P) for i in range(40*b+1)]
        main=[0]*49
        for j,i,v in data:
            t=height(j,96 if i==40*b else i//b-j)
            main[j]+=max(w[i],t)**2*v
        for j,v in tail:main[j]+=v*max(w[-1],height(j,96))**2
        return [F(x,S*D**2) for x in main]
    assert F(34**2,2*33*29)<F(5,8)
    return {s:fee(p) for s,p in plans.items()}
if __name__=='__main__':
    b=int(sys.argv[1])
    pr=price(b)
    old={row.split()[0]:int(row.split()[3]) for row in (R/f'rankmix_{b}.txt').read_text().splitlines()[1:]}
    for s,row in pr.items():
        assert old[s]-1<=sum(row)*T<old[s]+3000000000000000
        pay=ceil(sum(row)*T)+3376**2*10**6
        print('plan',s,pay,*[(z*z*100-pay-1)//10**9 for z in norm])
        print('groups',*(ceil(T*sum(row[l:h])) for l,h in zip([1,5,7,10,12,14,16,18,21,24,28,32,40],[5,7,10,12,14,16,18,21,24,28,32,40,49])))
