from math import gcd
from pathlib import Path
from runpy import run_path
s=run_path(str(Path(__file__).with_name("lower_phase_controls.py")))
p,q,C=s["p"],s["q"],s["C"]
m=88*q*q
a,b,c=6,1,5
Amod=lambda u,m:(50*s["at"](u,m)[1]**2+9)%m
tau=(63496,19137)
assert tau[0]**2-11*tau[1]**2==1621*q
assert a*a-11*b*b==c*c and gcd(a,gcd(b,c))==1
for h,u,x,y,answer in (
    (1,s["u1"],212837409,310829640,7331640581895931100803678200),
    (2,s["u2"],244786689,297694936,876634686609605089647951362996684590),
):
    P=5*C*p**h
    X=P*(tau[0]*x+11*tau[1]*y)
    Y=P*(tau[1]*x+tau[0]*y)
    a0=Amod(u,p)
    assert a0==16912335 and pow(-11*a0,(p-1)//2,p)==p-1
    r=(a*X-11*b*Y-c*Amod(u,m))%m
    hard=(-c*Amod(u,P))%P
    assert r+m*((hard-r)*pow(m,-1,P)%P)==answer
    assert (x%88,y%88)==(81,0)
    print("depth, exact least positive offset, modulus:",2*h,answer,m*P)
assert abs(a*tau[1]-b*tau[0])+abs(a*tau[0]-11*b*tau[1])==221795
Z=404641512
W=100*Z**4+36*Z**2+5
N=W//(1621*q)
z=52497457903875812714653352602
assert N==819960300936273521704007477777 and N*1621*q==W
assert (z*z-11)%N==0
R,D=1092195901792955362,-6991987990507451510
A=50*Z*Z+9
X,Y=A+11*(R//2),D//2
assert R%8==2 and D%4==2 and 0<R and A<X<=10*A
assert X*X-11*Y*Y==A*A+44
ell=a*Y-b*X
assert ell*ell>A//16
print("PASS: both native modular offset controls and full nonfrozen bounded positive control")
