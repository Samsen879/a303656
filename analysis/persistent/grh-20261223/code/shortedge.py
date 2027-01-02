"""Here: python3 -I -B -S code/shortedge.py
Supplementary C-strips near X^(1/9), using the explicit error without a degree cutoff.
"""
import sys
from fractions import Fraction as F
from functools import lru_cache
from math import ceil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import G,S,top,mass,out
from cutmass import table,missing
from linegrid import pw
from bothprice import price
@lru_cache(65536)
def parts(H,u):
    A=B=E=0
    delta=top(8*(H-2*u*G),G)
    for i in range(1000):
        if i<=1:h=8*u
        else:
            h=min(8*u,top(delta,i-1))
            if h<=46:break
        t=u-top(h,8)
        a,b,c,d,m=table()[h]
        x=a[t]-c[u];w=b[t]-d[u];z=m[u]
        if i>1 and i*h>delta+8:
            v,r,e=missing(h,i,delta,u)
            x-=v-r;w-=r;z-=e
        assert min(x,w,z)>=0
        # Without a history deduction: charge all supported mass once.
        b=max(1,i)
        A+=(x+w)<<b;B+=(x+2*w)<<b
        E+=min(1000*z,269*S)<<b
    return A,B,E
@lru_cache(None)
def row(j,l,h,depth=44,*,floor=36,component=parts):
    assert 224<=j<=320 and 0<l<h<=G*j//6
    f,g=mass(l,h);best=None
    for u in range(floor,depth+1):
        if 2*u*G>=j*G-h:continue
        A,B,E=component(j*G-l,u)
        # Error in units of S, using direct comparison and retaining all exponents.
        z=pw(u*G+3*h-j*G//2,G)
        v=F(602,100)*(F(121,10)+F(3*h,G)+u)*F(693148,10**6)*z
        err=ceil(E*v/1000)
        x=top(95*A,100)+err;y=top(95*B,200)+err
        assert x>=y>0
        # w=nonzero coefficient in BOTH (1315)
        w=ceil(S*F(515,1000)*pw(-l,G))
        a=top(((f*y+g*(x-y))*(S-w)+w*f*x)*1845500*out,j*693147*S**3)
        if best is None or a<best[0]:best=(a,u)
    return best
def scalar(j,step=15,off=60,depth=44):
    l=j*G//6-1815;end=j*G//9-off
    v=w=0;us={}
    while l<end:
        h=min(l+step,end)
        x,u=row(j,l,h,depth)
        us[u]=us.get(u,0)+1
        w+=x
        # Discount charged for the portion assigned to the C^2 part of R_j
        a=max(F(),1-1/pw(end-l,G))
        v+=ceil(a*x)
        l=h
    return w,v,sorted(us.items())
def diag():
    for j in range(224,265):
        x,y,z=scalar(j)
        print(j,'x1e12 full, discount',top(x*10**12,out),top(y*10**12,out),z,flush=True)
    for j in [226,236,246,256]:
        raw=sum(scalar(k)[1] for k in range(j,266))
        print('from',j,'through',265,'x1e8',top(raw*10**8,out),'old price',price(j,1000))
if __name__=='__main__':diag()
