"""Here: python3 -I -B -S code/pairmoment.py"""
from fractions import Fraction as F
from math import gcd,ceil
from pathlib import Path
from functools import lru_cache
import csv,sys
sys.path.insert(0,str(Path('../../wave4/tools').resolve()))
import fibrekit as fk
root=Path(__file__).resolve().parent/'receipts'
S=2**10
@lru_cache(None)
def bracket(x,a,b):
    power=0
    # Compare to the original x throughout, without chopping bits during lookup.
    while x>=4096*(1<<power):power+=b
    step=2**(power//b*a)
    def exact(z,upper):
        w=z**a*S**b
        l=0;r=1<<((w.bit_length()+b-1)//b)
        while r-l>1:
            t=(l+r)//2
            if t**b>w:r=t
            else:l=t
        return step*(l+(upper and l**b<w))
    lo=exact(x//2**power,False)
    hi=exact(ceil(F(x,2**power)),True)
    assert lo**b<=S**b*x**a<=hi**b and hi<2**80
    return lo,hi
def verify(p,h,g,q):
    assert fk.is_inert(p) and fk.periods(p)==(h,g) and fk.top_prime(p)==q
def at(p):
    assert fk.is_inert(p)
    h,g=fk.periods(p)
    return (p//2//h,p//2//g)
def selected(l,r):
    z=[0]*8
    mc=mp=(0,0)
    for row in csv.reader((root/'sel.csv').open()):
        p,q,h,g=map(int,row)
        if not l<p<=r:continue
        assert q<=31
        if z[0]%313==0:verify(p,h,g,q)
        a,b=p//2//h,p//2//g
        c=gcd(a,b);d=a*b
        x,y=bracket(c,7,4),bracket(d,2,3)
        t=[1,int(max(c,d)>=4096),*x,*y,*map(max,x,y)]
        z=list(map(sum,zip(z,t)))
        mc=max(mc,(c,-p));mp=max(mp,(d,-p))
    return z+[mc[0],-mc[1],mp[0],-mp[1]]
def read(i,j):
    f=(root/f'moment_{i}_{j}.csv').read_text().splitlines()
    c,*v=f[0].split(',')
    assert c=='counts'
    s={int(k):list(map(int,row)) for k,*row in csv.reader(f[1:])}
    assert len(s)==len(f)-1
    l=10**7 if not i else i<<31
    assert s.pop(0)==selected(l,j<<31)
    v=list(map(int,v))
    assert sum(v)==sum(row[0] for row in s.values())
    return s,v
def main():
    x,a=read(0,32);y,b=read(32,256)
    assert not x.keys()&y.keys()
    x.update(y)
    assert sorted(x)==list(range(23,39))
    counts=[int(r['labels']) for r in csv.DictReader((root/'profile256.csv').open())]
    assert list(map(sum,zip(a,b,strict=True)))==counts and sum(counts)==10575634156
    print('selectors and all slices PASS',sum(counts[:2]),sum(counts))
    print('j count scaled_arguments C_lo C_hi P_lo P_hi max_lo max_hi c_max p_c P_max p_P ratio_up')
    for j,r in x.items():
        n,k,*t=r
        c,p,d,q=t[6:]
        assert gcd(*at(p))==c and at(q)[0]*at(q)[1]==d
        assert p.bit_length()==q.bit_length()==j+1
        assert 0<k<n and 0<t[0]<=t[1]<=t[5] and 0<t[2]<=t[3]<=t[5]
        assert max(t[0],t[2])<=t[4]<=t[5]<=t[1]+t[3]
        # x1e6 in units of 2^j, then upper ratio to the proposed moment bound.
        v=[a*10**6//(S<<j) if i%2==0 else ceil(F(a*10**6,S<<j))
           for i,a in enumerate(t[:6])]
        z=F(t[5]*10**6,S<<j)
        lo=0;hi=10**6
        assert z**96<hi**96*2**j
        while hi-lo>1:
            m=(hi+lo)//2
            if z**96<=m**96*2**j:hi=m
            else:lo=m
        print(j,n,k,*v,c,p,d,q,hi)
if __name__=='__main__':main()
