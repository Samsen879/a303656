"""Here: python3 -I -B -S code/margprice.py 256 1024 0 4 3 0"""
from pathlib import Path
from collections import Counter
from math import comb,prod,ceil
from functools import lru_cache
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gaptest import fk,Z,F
from cost39 import factor,root,cuts,readcost
def load(tag,folder=root):
    i,j,s,e,d,c=tag
    p=folder/('margin'+'_'.join(map(str,tag))+'.csv')
    header,*rows=csv.reader(open(p))
    assert header==['margin',*map(str,tag),'48','72']
    return [list(map(int,t)) for t in rows]
@lru_cache(None)
def norm(q):
    ps=[p for p in fk.primes_upto(q-1) if p>2]
    L=(F(4,3) if q<=31 else F(1))*prod(Z(l) for l in ps)/(q-1)**2
    return ps,L
def compute(row,d):
    s,q,n,m,k,u,*t=row
    assert 1<=k<=m and len(t)==3*(d+1) and cuts[s]<=q<cuts[s+1] and fk.primes_upto(q)[-1]==q
    ps,L=norm(q);assert n==len(ps)
    U=F(u,1<<72)
    fx=[];jx=[];vlow=[];vhigh=[];whigh=[]
    for a in range(d+1):
        z,x,y=t[3*a:3*a+3]
        assert z==comb(n,a) and x>=y>=0 and (a>0 or x==y)
        err=z if a else 0
        fx.append((x,x+err));jx.append((y,y+err))
        def bound(val,h):
            r=0
            if a<=n:
                for b in range(a+1):
                    sign=(a-b)%2
                    r+=(-1)**sign*comb(n-b,a-b)*val[b][h^sign]
            return F(r,1<<144)/L
        vl=max(0,bound(fx,0));vh=bound(fx,1);wh=bound(jx,1)
        assert 0<=vl<=vh and 0<=wh and vh>=max(0,bound(jx,0))*2**a
        vlow.append(vl);vhigh.append(vh);whigh.append(min(wh,vh/2**a))
    assert sum(vlow)<=U
    out=[U];best=cheap=U
    for a in range(d+1):
        y=F(1,2**(a+1))
        left=U-sum(vlow[:a+1])
        best=min(best,left*y+sum(whigh[:a+1]))
        cheap=min(cheap,U*y+sum((F(1,2**r)-y)*vhigh[r] for r in range(a+1)))
        best=min(best,cheap)
        assert 0<=best<=cheap<=U
        out.extend((cheap,best))
    return out
def check(tag,folder=root):
    i,j,a,b,d,mode=tag
    data=load(tag,folder)
    direct=folder/f'directrow{i}_{j}_{a}_{b}_{0 if mode==2 else mode}.csv'
    ref=readcost(direct) if direct.exists() else {}
    if ref:assert set(ref)==set(range(a,b))
    base=root/f'row{i}_{j}_{5 if j==257 else 11}.csv'
    if base.exists():baseline=list(csv.reader(open(base)))[1:]
    costly='U' if mode==2 else 'G'
    last=0;C=Counter();D=Counter();tot=[F(0)]*(2*d+4);prices={}
    print('range',i,j,'slices',a,b,'depth',d,'mode',mode,'upper x1e18')
    print('s labels D U',*sum(([f'bound{e}',f'exact{e}'] for e in range(d+1)),[]),'direct(-1=absent)')
    for row in data:
        s,q,n,m,k=row[:5]
        assert a<=s<b and last<q
        last=q;C[s]+=m;D[s]+=k
        x=compute(row,d)
        if s not in prices:prices[s]=[F(0)]*len(x)
        prices[s]=[v+w for v,w in zip(prices[s],x)]
    show=lambda e:ceil(e*10**18)
    for s in range(a,b):
        v=prices.get(s,[F(0)]*(2*d+3))
        if mode in (0,2) and base.exists():
            r=list(map(int,baseline[s]))
            assert r[0]==s and C[s]==r[1] and D[s]==r[2]
            assert v[0]<=F(r[7+(mode==2)],2**72)*(1+F(1,100000))+F(C[s],1<<62)
        if ref:
            assert ref[s]['new']==C[s]
            h=ref[s][costly+'i']*factor(s)
            assert h/(1+F(j,2**34))**2<=min(v)
        else:h=0
        print(s,C[s],D[s],*map(show,v),show(h) if ref else -1)
        tot=[r+w for r,w in zip(tot,v+[h])]
    print('total',sum(C.values()),sum(D.values()),*map(show,tot[:-1]),show(tot[-1]) if ref else -1)
if __name__=='__main__':check(list(map(int,sys.argv[1:])))
