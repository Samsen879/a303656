from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
s=run_path(str(Path(__file__).with_name("prior_native.py")))
r,t,d=25799,51599,12899
step=s["S"]*s["T0"]
rows=(
    (r,d,[(103,186855017,16059),(4215,76830659,9384),(5596,279256047,16521),(11621,317210930,17383)]),
    (t,r,[(2806,1262657464,50877),(17090,1081717562,5749)]),
)
for m,period,table in rows:
    assert all(m%i for i in range(2,isqrt(m)+1))
    assert pow(11,(m-1)//2,m)==m-1
    assert s["pell"](step*period,m)==(1,0)
    assert s["pell"](step*period*m,m*m)==(1,0)
    x,y=s["pell"](step,m)
    a,b=s["at"](0,m)
    found=[]
    for j in range(period):
        if (100*b**4+36*b*b+5)%m==0:
            found.append(j)
        a,b=(a*x+250*b*y)%m,(a*y+b*x)%m
    assert found==[i for i,_,_ in table]
    A,B=s["pell"](step*period,m*m)
    assert A==1 and B%m==0 and B!=0
    for j,k,unit in table:
        w0=s["w"](j,m*m); w1=s["w"](j+period,m*m)
        slope=(w1-w0)//m %m
        assert w0%m==w1%m==0 and slope!=0
        assert (k-j)//period==(-w0//m)*pow(slope,-1,m)%m
        assert s["w"](k,m**3)==unit*m*m
    print("base prime, full period and exact lift table:",m,period,table)
a=[i for i,_,_ in rows[0][2]]
ar=[j for _,j,_ in rows[0][2]]
b=[i for i,_,_ in rows[1][2]]
br=[j for _,j,_ in rows[1][2]]
assert {j%r for j in ar}.isdisjoint(b)
A=[(1,x,d) for x in a]+[(-1,x,d*r) for x in ar]
B=[(1,x,r) for x in b]+[(-1,x,r*t) for x in br]
U=A+B+[(-w,i+d*((x-i)*pow(d,-1,m)%m),d*m) for i in a for w,x,m in B]
assert len(U)==28
assert sum(F(w,m) for w,_,m in U)==F(6655316428,17171182350299)
assert (1-F(4,d))*F(2,r)*(1-F(1,t))==F(51580,665575501)
assert F(4,d)*F(r,r+1)+(1-F(4,d))*F(2,r)*F(t,t+1)==F(1109240903,2861919188600)
for u,T in ((307420308145306299905604,382474834660559377588681),
            (116289399488973474794689540913459676322,157286868739587946481734754974436498041)):
    assert gcd(T,d*r*t)==1
    def count(w,x,m):
        start=(x-u)*pow(T,-1,m)%m
        return w*((10**12-1-start)//m+1)
    assert sum(count(w,x,m) for w,x,m in U)==387586382
print("PASS: complete native cycles, affine lift controls and exact 28-term finite window count")
