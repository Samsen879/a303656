"""Here: python3 -I -B -S code/rowextra.py sample | cmp - code/receipts/extrasample.txt"""
from collections import Counter,defaultdict
from math import ceil
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diagcheck import entry,exact,root,S
from holdcheck import read,combine
from rangeprobe import cuts,top
from nearhalf import prime_check

def table(i,b,mode='run'):
    blocks,admit,_,cells=read(i,b,mode)
    high=sum(row[5] for row in cells.values())
    path=root/f'rowsrun_{i}_{b}_{mode}.fees.extra'
    rows={}
    peaks=0
    with path.open() as f:
        for s in range(10):
            for c in range(5):
                j,t,n,up,v,p,a,g0,k=map(int,next(f).split())
                assert (j,t)==(s,c)
                assert v<=up<=v*n and 0<=n<=high
                assert all((x>0)==(n>0) for x in (v,up,p,a,g0,k))
                assert n>0 or v==up==p==a==g0==k==0
                if n:
                    assert (i<<31)<p<=(b<<31)
                    if mode=='sample':assert p<=(i<<31)+(1<<22)
                    q,h,g,D,C,price,G=entry(p)
                    prime_check(p)
                    assert s==sum(q>d for d in top[1:]) and c==sum(C>d for d in cuts)
                    assert (G,p//2//h,p//2//g)==(k,a,g0)
                    assert k>16 and D>300001 and 16*(a*g0)**2>p//2*C**3
                    assert v==int(S*price*(F(k,16)**2-1))+1
                    peaks+=1
                rows[s,c]=(n,up,v,p)
        assert next(f,None) is None
    assert sum(t[0] for t in rows.values())<=high<=admit<=sum(blocks.values())
    return rows,peaks,sum(blocks.values())

def price(s):
    return (F(4,3) if s<2 else F(1))/S

def output(tab,lo,hi):
    def show(tag,sl,cl):
        n=0;u=z=F()
        v=p=0
        for s in sl:
            for c in cl:
                for i in range(lo,hi,64):
                    a,h,b,t=tab[i][s,c]
                    n+=a;u+=price(s)*h;z+=price(s)*a
                    v,p=max((v,p),(b*price(s),t))
        print(*tag,n,int((u-z)*10**15),ceil(u*10**15),ceil(v*10**15),p)
        return n,u-z,u
    for s in range(10):
        show(['row',s],(s,),range(5))
    for c in range(5):
        show(['C',c],range(10),(c,))
    for a,b in [(0,3),(4,8),(0,8),(0,9)]:
        for m in (4,5):
            n,l,u=show(['total',lo,hi,a,b,m],range(a,b+1),range(m))
            if lo==1024 and a==0 and b==8 and m==4:
                # Compare only with the reported point estimate, rounded *up*.
                v=F(62466,10**12)
                print('estimated factor lower x1e6',int(l/v*10**6))

def checks(tab,n):
    # Independently priced all q<=997 subset in blocks of 512.
    assert n in (1536,2048,2560,3072,3584,4096)
    rows,_=exact(3072 if n<=3072 else 4096)
    cnt=mass=direct=0
    for j in range(n//512-2):
        a=1024+512*j
        for s,sl in enumerate(((0,),(1,),(2,),(3,4,5,6,7))):
            for c in range(5):
                u=Counter()
                for b in sl:u.update(rows[b,j,c])
                k=sum(tab[i][s,c][0] for i in range(a,a+512,64))
                y=sum(tab[i][s,c][1] for i in range(a,a+512,64))
                # floor(x-y)+1 - (floor x - floor y) is 0 or 1.
                diff=y-(u['up']-u['unit'])
                assert k==u['k'] and 0<=diff<=k
                cnt+=k;mass+=y;direct+=diff
    print('diagonal 512-block checks, n, cost in raw units, rounding',20*(n//512-2),cnt,mass,direct)

def main(end):
    tab={};peaks=total=0
    for i in range(1024,end,64):
        t,k,n=table(i,i+64)
        tab[i]=t;peaks+=k;total+=n
    combine(1024,end)
    print('raw rows, peak positions checked, n',len(tab)*50,peaks,total)
    checks(tab,end)
    print('all prices outward x1e15')
    output(tab,1024,end)
    for i in range(1024,end,512):output(tab,i,i+512)
def sample():
    rows,k,n=table(1027,1028,'sample')
    found={x:t for x,t in rows.items() if t[0]}
    print('sample',k,n,found)
    assert k==1 and n==73753 and found=={(4,0):(1,677349,677349,2205466942859)}
    q,h,g,D,C,price,G=entry(2205466942859)
    print('q h g D C unit G16',q,h,g,D,C,price,G)
if __name__=='__main__':
    if sys.argv[1]=='sample':sample()
    else:main(int(sys.argv[1]))
