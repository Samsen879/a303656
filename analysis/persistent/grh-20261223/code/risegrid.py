"""Here: python3 -I -B -S code/risegrid.py 7 9 84 8 247 347"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rising import root,rows,units,cap,S,setup,output,sq,out,plain
@lru_cache(None)
def grids(j):
    grid=list(rows(root/f'splitgrid_{j}.csv'))
    raw=list(rows(root/'splitnorm_15015_251_16.csv'))
    assert len(grid)==len(raw) and grid[0]==raw[0]
    data=[]
    for row,label,base in zip(grid[1:],raw[1:],units(),strict=True):
        lo=2 if row[0]=='prime' else 3
        assert row[:lo]==label[:lo] and len(row)==lo+2*j+2
        assert min(row[lo:])>=0
        data.append((*base,row[lo:]))
    return data
def cube(y):
    x=(y.numerator*(1<<120)+y.denominator-1)//y.denominator
    n=1<<((x.bit_length()+2)//3)
    while True:
        k=(2*n+x//(n*n))//3
        if k>=n:break
        n=k
    n+=int(n**3<x)
    assert (n-1)**3<x<=n**3
    return F(n,1<<40)
@lru_cache(None)
def coeff(r):
    b=max(F(5001,10000),F(1,2)+r)
    return b,sq(8*b)+b/6
def bound(r,y):
    b,c=coeff(r)
    return max(c*r,b*y+r*r/(4*y) if 8*y>=r else 0)
@lru_cache(None)
def limit(r,q,j,i):
    if i>2*j:return None
    d=sq(F(1<<i))
    return d,min(r*d/sqdown(F(2<<j)),cube(r*r*d/(2*q*q)))
def sqdown(x):
    return F(isqrt(int(x*(1<<96))),1<<48)
def gridcost(B,r,j=38,extra=False):
    assert j==38 and 1<=B<=101
    cost=[F(0)]*31
    check=used=0
    mult=1<<56
    for s,q,norm,weights in grids(j):
        y=F(B,q)
        y0=bound(r,y)
        assert y0==cap(B,r,q)
        old=norm[0]*y0
        z=0
        for i,w in enumerate(weights):
            if not w:continue
            item=limit(r,q,j,i)
            if item is None:v=y0
            else:
                d,y1=item
                v=min(y0,d*r*r,bound(r,min(y1,y)))
            assert 0<=v<=y0
            z+=w*((v.numerator*mult+v.denominator-1)//v.denominator)
        new=F(z,S*mult)
        cost[s]+=min(new,old)
        check+=1;used+=new<old
    if extra:print('groups, grid chosen',check,used)
    cost[30]+=F(3610,10**12)
    return cost
def main(stop,B,e,m,*pairs):
    assert 1<=e<=84
    r=F(e,10**6)
    cost=gridcost(B,r,extra=True)
    print('grid B, tau x1e6, bins, variance x1e18',B,e,m,out(sum(cost)))
    print('bands x1e18',*(out(y) for y in cost[3:]))
    ctx,front,_,high=setup(stop,10**6)
    for k in pairs or (38,138,146,247,347):
        output((ctx,front,cost,high),B,m,*divmod(k,100))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
