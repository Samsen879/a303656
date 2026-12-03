from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
s=run_path(str(Path(__file__).with_name("prior_native.py")))
p,q,C = s["p"],s["q"],s["C"]
r,d=25799,12899
assert all(r%i for i in range(2,isqrt(r)+1))
assert pow(11,(r-1)//2,r)==r-1 and gcd(r,1621*C*p*q)==1
rows=(
    (1,307420308145306299905604,382474834660559377588681,
     [(1884,525,8924),(4800,15735,3432),(7161,12979,1976),(10077,2390,1567)]),
    (2,116289399488973474794689540913459676322,157286868739587946481734754974436498041,
     [(6872,4339,24326),(8819,14755,20739),(10196,304,14934),(12143,10720,25139)]),
)
for h,u,t,expected in rows:
    step=s["S"]*s["T0"]*t
    assert s["w"](u,p**(2*h+1))%p**(2*h)==0 and s["w"](u,p**(2*h+1))!=0
    assert s["w"](u,q*q)%q==0 and s["w"](u,q*q)!=0
    assert s["pell"](step,p**(2*h+1))==s["pell"](step,q*q)==(1,0)
    b0,b1=s["pell"](step,r)
    a0,a1=s["at"](u,r)
    roots=[]
    for j in range(d):
        if (100*a1**4+36*a1*a1+5)%r==0:
            roots.append(j)
        a0,a1=(a0*b0+250*a1*b1)%r,(a0*b1+a1*b0)%r
    assert (a0,a1)==s["at"](u,r) and s["pell"](step*d,r)==(1,0)
    x,y=s["pell"](step*d,r*r)
    assert x==1 and y%r==0 and y!=0
    assert s["pell"](step*d*r,r*r)==(1,0)
    assert roots==[a for a,_,_ in expected]
    for a,b,c in expected:
        w0=s["w"](u+t*a,r*r)
        w1=s["w"](u+t*(a+d),r*r)
        slope=(w1-w0)//r %r
        assert w0%r==w1%r==0 and slope!=0
        assert (-w0//r)*pow(slope,-1,r)%r==b
        assert s["w"](u+t*(a+d*b),r**3)==c*r*r and 0<c<r
    print("native p-depth / base labels / exceptional lift / depth-two units:",2*h,expected)
assert Fraction(4*(r-1),d*r)==Fraction(8,r)
print("PASS: both literal frozen progressions, exactly 8/25799 odd-depth veto from this prime")
