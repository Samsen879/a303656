from math import isqrt
from pathlib import Path
import re
E,S = map(int,re.findall('"([0-9]+)"',Path(__file__).with_name("frozen.inc").read_text()))
e=145136801226917022041956472894336429954
def pell(k,p):
    def f(a,b):
        x,y=a; u,v=b
        return ((x*u+250*y*v)%p,(x*v+y*u)%p)
    a,b=(1,0),(39480499,2496966)
    while k:
        if k&1:a=f(a,b)
        b=f(b,b);k//=2
    return a
for p,x,y,r,n in ((73,11,23,5,43),(4259,149,2754,2757,2986)):
    assert all(p%q for q in range(2,isqrt(p)+1))
    assert pell(E,p)==(x,y) and pell(S,p)==(1,0)
    assert (x*y+e)%p==r and (11*r*r+(200*y*y+36)*r-16)%p==n
    assert pow(n,(p-1)//2,p)==p-1
    print(p,x,y,r,n,"nonsquare")
assert 4259*4017==17108403
