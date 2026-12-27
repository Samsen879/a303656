"""Here: python3 -I -B -S code/rising.py 7 9 84 8"""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_right
from functools import lru_cache
from math import isqrt
import csv,io,sys,contextlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from halfprice import even,root,rows,A,S,tail,cuts,setup,scheme,run,tables,out,sq
from closecheck import exact

def primes_end(a):
    return all(a%p for p in range(2,isqrt(a)+1))
def ceil16(v):
    for _ in range(4):
        k=isqrt(v)
        v=k+(k*k!=v)
    return v
@lru_cache(None)
def units():
    data=list(rows(root/'splitnorm_15015_251_16.csv'))
    assert data[0]==['norm',15015,251,16,4,S]
    primes=[p for p in range(101,252) if primes_end(p)]
    assert [row[1] for row in data[1:1+len(primes)]]==primes
    old=exact(4)
    assert len(data)==471 and len(primes)==29
    groups=[]
    totals=[0]*15
    raw=(root/'splitnorm_ranges.txt').read_text().splitlines()
    assert list(map(int,raw[0].split()))==[251,16,len(raw)-1,S]
    assert len(data)==len(primes)+len(raw)
    for i,row in enumerate(data[1:]):
        if i<len(primes):
            assert row[0]=='prime'
            q=row[1]
            s=bisect_right(cuts,q)-1
            z=row[2:]
            for j,t in enumerate(z):totals[j]+=t
        else:
            tag,s,b,*z=row
            assert tag=='band'
            g,k,v,r,w=map(int,raw[1+i-len(primes)].split())
            assert (g,k)==(s,b) and 0<r<=v<S-r and w>0
            q=max(252,cuts[s],ceil16(1<<(b-(4 if s==30 else 1))))
        assert 3<=s<=30 and len(z)==15 and all(a>=b>=0 for a,b in zip(z,z[1:]))
        groups.append((s,q,tuple(F(z0,S) for z0 in z)))
    for j,t in enumerate(totals):assert 0<F(t,S)<=old[38+j][1]
    return groups

def cap(B,r,q):
    assert 1<=B<=101 and q>=101 and 0<r<=F(1,100)
    y=min(1,F(B,q));b=max(F(5001,10000),F(1,2)+r)
    assert 8*b<=(F(2001,1000))**2 or r>F(84,10**6)
    constant=sq(8*b)+b/6
    return max(constant*r,b*y+r*r/(4*y) if y*8>=r else 0)

def value(B,r,j=38):
    cost=[F(0)]*31
    for s,q,z in units():cost[s]+=cap(B,r,q)*z[j-38]
    cost[30]+=F(3610,10**12)
    return cost

def plain(ctx,c,J,cost):
    U=ctx[1][0].copy()
    tab=list(rows(root/'nonzeroparts_mean.csv'))
    assert tab[9][:2]==['total',1857858]
    assert sum(t[3] for t in tab[10:])==tab[9][2]
    end=tail(F(tab[9][3],A)**2,30000000,4,F(2),0)
    v=list(rows(root/'nonzeroparts_var.csv'))[1][1:-1]
    for s,item in enumerate(tab[10:]):
        assert item[:3]==['slice',s,cuts[s]]
        M=F(item[3],A*A)+(end if s==30 else 0)
        V=F(v[s],S)+(F(3610,10**12) if s==30 else 0)
        assert U[s]==sq(M+V)
        U[s]=sq(M+cost[s])
    return U
@lru_cache(None)
def saved(c):
    return tables(c)[2]
def output(data,B,m,c,j,calc=plain):
    if c==0:
        assert j==38 and calc==plain
        even(data,B)
    elif c==2 or (c,j)==(1,38):
        name=f'combined_{j}_12_50' if c==2 else 'manyline_38_15_50'
        if (c,j)==(2,48):name='tangent0_48_12_50'
        if (c,j)==(2,49):name='bonus_49_12_50'
        scheme(data,c,j,name,m,saved(c),calc=calc,reprice_half=True)
    else:
        assert c in (1,3) and j in (46,47,48)
        name='manyline_46_12_50' if j==46 else f'many_{j}_12_50'
        run(data,c,j,name,use_kernel=False,calc=calc,reprice_half=True)
def main(stop,B,e,m,*pairs):
    assert 1<=e<=84
    r=F(e,10**6)
    cost=value(B,r)
    print('bound, millionths, bins, variance x1e18',B,e,m,out(sum(cost)))
    print('bands x1e18',*(out(y) for y in cost[3:]))
    ctx,front,_,high=setup(stop,10**6)
    for k in pairs or (38,138,146,247,347):
        output((ctx,front,cost,high),B,m,*divmod(k,100))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
