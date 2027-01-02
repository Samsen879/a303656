"""From here after constructing slopebeta.txt: python3 -I -B -S code/slopeparam.py"""
from bisect import bisect_left,bisect_right
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slopecert import unpack,wt,top
cuts=[31,47,67,97,151,199,251,397,499,601,997,1999,4999,9973,20000,100000,1000000,5000000]
prices=[0,22,38,74,108,180,253,394,510,720,1100,1400,1800,2500,3500,5000,8000,15000,30000]
assert len(prices)==len(cuts)+1
def sigma(q):return F(prices[bisect_left(cuts,q)],1000) if q<=top else F(0)
def rate(q):
    x=wt(q)
    y=sigma(q)
    return x,y/(1+x*y)
def weight(q):
    if q<37 or q>top:return F(1)
    x=wt(q)
    return x/(x-1)
def schedule(many=False):
    root=Path(__file__).resolve().parent/'receipts'
    if many:
        from multibeta import unpack as unpack_m
        a,b=unpack_m(root/'multibeta.txt')
    else:a,b=unpack(root/'slopebeta.txt')
    edges=list(a)
    @lru_cache(maxsize=4096)
    def ratio(s,p,h):
        assert (s,h)==(101,7)
        return F(0) if p<101 else F(a[edges[bisect_right(edges,p)-1]],1000)
    return ratio,dict(enumerate(b))
if __name__=='__main__':
    from intersections import common,price
    schedule()
    price(common(),50,2,F(0),weight,sigma)
