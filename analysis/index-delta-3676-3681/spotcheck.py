"""Independent finite arithmetic for the #3676–#3681 index."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

def pell(n, modulus=None):
    def mul(v,w):
        a,b=v
        c,d=w
        x,y=a*c+15*b*d,a*d+b*c
        return (x,y) if modulus is None else (x%modulus,y%modulus)
    x,y=(1,0),(4,1)
    while n:
        if n%2:
            x=mul(x,y)
        y=mul(y,y)
        n//=2
    return x

p=4446926947
lam,beta=1424420907,180423872
h=prod((3,3,3,7,11,17,53,1187))
j=1982023284
assert h==2223463473 and pow(lam,2*j+1,p)==beta
assert pow(lam,2*h,p)==1
assert all(pow(lam,2*(h//q),p)!=1 for q in (3,7,11,17,53,1187))
phase=lambda j:(j%27,j%11,j%53)
assert phase(j)==(21,10,39) and phase(-1-j)==(5,0,13)
assert phase(20514)==(21,10,3)
w=pow(lam,(p-1)//53,p)
eta=pow(beta,(p-1)//53,p)
assert w!=1 and eta==pow(w,26,p) and eta not in (pow(w,7,p),pow(w,-7,p))
print("native isolated 53: actual phases",phase(j),phase(-1-j),"forced",phase(20514))

# Independent pair-power check of the native fundamental-order application.
for m in range(1,34):
    _,y=pell(m)
    z=(1%y,0)
    if m==1:
        assert pell(1,y)==z
    else:
        assert [j for j in range(1,2*m+1) if pell(j,y)==z]==[2*m]
m=11891
_,y=pell(m)
k=2*m
j=529409247004
assert k==23782 and k==2*11*23*47 and j%k==0
assert pell(k,y)==pell(j,y)==(1,0)
assert all(pell(k//r,y)!=(1,0) for r in (2,11,23,47))
digits=[]
for shift,r in ((2,211),(6,23),(10,107)):
    x,z=pell(j,r*r)
    u=x+3*z
    digit=(70*u*u+4-shift)%(r*r)
    assert digit%r==0
    digits.append(digit//r)
assert digits==[92,6,13]
print("native Pell repair: exact order",k,"depth-one units",digits)

# Recalculate actual sharp overlaps using a narrower width than the published fixture.
M=216*169
n=(30*M)**8
H=9*n**10
w0=6*n**6//5
w0+=(6-w0)%(5*M)
for phase,seed in ((73,-905),(181,-203)):
    s=2*n*isqrt(n)
    s+=(seed-s)%M
    def level(j):
        w=w0+5*M*j
        c,q=2*w+5,3*w+5
        ell=24+5*s
        k=w*s+24*((w-1)//5)
        a,b=ell+2*k,ell+3*k
        four=(a-q)**2+(b+c)**2
        assert a*q-b*c==24 and gcd(c,q)==1
        assert q<=2*c and 4*c<=3*q
        assert four%864==4*phase and four%13==0 and four%169!=0
        return four//4,c*c+q*q
    first,N0=level(0)
    f1,_=level(1)
    f2,_=level(2)
    alpha=(f2-2*f1+first)//2
    beta=f1-first-alpha
    assert alpha>0 and beta>0
    j=(isqrt(beta*beta+4*alpha*H)-beta)//(2*alpha)
    second,N1=level(j)
    assert 0<second-first<=H<level(j+1)[0]-first
    Hs=F(second-first)+F(1,256)
    lo,hi=second-Hs,F(first)
    inside=lambda m,z:z<m<=z+Hs
    assert Hs**6<=N0**5<=N1**5<=4**5*Hs**6
    assert 9*lo**2>=Hs**3 and hi**2<=Hs**3
    assert hi-lo==F(1,256)
    assert inside(first,lo) and inside(second,lo)
    assert not inside(first,hi) and not inside(second,lo-F(1,1024))
    print("actual sharp overlap width 1/256, left included, right excluded, phase",phase)
assert (F(39,40)-F(2,3))/2==F(37,240)

if len(argv)==2:
    pth=Path(argv[1])
    assert sha256(pth.read_bytes()).hexdigest()=="9ca6882ef2f0a26968cdafa3f2e82ce6c9ab8adb34bdb776f650663aaefd1fec"
    with redirect_stdout(StringIO()):
        env=run_path(str(pth))
    a,b,d,t,U=(env[k] for k in ("a","b","d","e","U"))
    A=a*b
    energy=26*U-t*t-169*d*d
    discriminant=energy*energy-676*A*A
    z=isqrt(discriminant)
    assert z*z==discriminant
    b2=[(energy-i*z)//2 for i in (1,-1)]
    assert all((energy-i*z)%2==0 for i in (1,-1))
    possible=[x for x in b2 if (x+t*t)%13==0]
    assert possible==[b*b] and (b*b+t*t)%169!=0
    print("fixed plus selects the single 13-divisible norm, reflected root rejected")
