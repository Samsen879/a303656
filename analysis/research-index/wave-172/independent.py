"""Independent exact resultants, tilt controls, and literal order indices."""
import ast
from math import comb,gcd,isqrt,lcm,prod
from fractions import Fraction
from pathlib import Path

root=Path(__file__).resolve().parent


def literal(pr,names):
    text=(root/f"sources/{pr}/verify.py").read_text()
    return {n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(text).body
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
            and n.targets[0].id in names}


def poly_mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def remainder(a):
    a=a.copy()
    for j in range(len(a)-1,1,-1):
        a[j-1]-=356*a[j]
        a[j-2]-=49284*a[j]
    return a[:2]


def det(a):
    a=[r.copy() for r in a]
    piv=1
    sign=1
    for k in range(len(a)-1):
        if not a[k][k]:
            i=next(i for i in range(k+1,len(a)) if a[i][k])
            a[k],a[i]=a[i],a[k]
            sign=-sign
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                v,r=divmod(a[i][j]*a[k][k]-a[i][k]*a[k][j],piv)
                assert not r
                a[i][j]=v
        piv=a[k][k]
    return sign*a[-1][-1]


source=literal(1813,{"E","S","data"})
E,S=source["E"],source["S"]
for m,g in [(2,[-2,0,1]),(3,[0,-3,0,1])]:
    p=poly_mul(g,g)
    for i,x in enumerate(g): p[i]+=356*x
    p[0]+=49284
    a,b,fac=source["data"][m]
    assert remainder(p)==[a,b]
    f=[1,356,49284]
    p=p[::-1]
    d=len(p)-1
    M=[[0]*i+f+[0]*(d-1-i) for i in range(d)]
    M.extend([[0]*i+p+[0]*(1-i) for i in range(2)])
    assert det(M)==prod(q**v for q,v in fac.items())


def mul(x,y,p):
    a,b=x;c,d=y
    return (a*c+10*b*d)%p,(a*d+b*c)%p


def power(x,n,p):
    a=(1,0)
    for bit in bin(n)[2:]:
        a=mul(a,a,p)
        if bit=="1": a=mul(a,x,p)
    return a


def pell(n,p):
    a,b=power((39480499,12484830),n,p)
    return a,b*pow(5,-1,p)%p


def W(z):
    return 100*z**4+36*z*z+5


for p,e,m,want in ((11,3,3,[55,55]),(23,6,3,[230,230]),(113,19,2,[7910,9831])):
    assert [W(pell(k,p*p)[1])%(p*p) for k in (e,m*e)]==want
p=2017823
a,b,_=source["data"][2]
tau=-a*pow(b,-1,p)%p
U=tau*pow(2,-1,p)%p
assert pow((U*U-1)*pow(10,-1,p)%p,(p-1)//2,p)==p-1
p=1700375449
a,b,_=source["data"][3]
tau=-a*pow(b,-1,p)%p
U=tau*pow(2,-1,p)%p
V=5*1616970926%p
u,v=power((39480499,12484830),2*E,p)
step=power((39480499,12484830),2*S,p)
k=2473*28649
assert power(step,k,p)==(1,0) and all(power(step,k//q,p)!=(1,0) for q in (2473,28649))
assert [power(mul((u,-v),(U,j),p),k,p) for j in (V,-V)]==[
    (0,5*1009834613%p),(0,5*690540836%p)]
print("independent Sylvester determinants and exact large-prime/off-orbit tests")

# Multiplicative tilt controls, independent of a numeric log library:
# the cubic upper and quadratic lower alternating bounds give strict margins.
upper=Fraction(1,3)-Fraction(1,18)+Fraction(1,81)
lower=Fraction(1,2)-Fraction(1,8)
assert upper==Fraction(47,162) and lower==Fraction(3,8)
assert -Fraction(1,2)+Fraction(3,2)*upper < -Fraction(1,16)
assert Fraction(1,2)-Fraction(3,2)*lower == -Fraction(1,16)
# Single prime powers: W times D uses (j+1)^2/2 for j>=1.
for j in range(1,30):
    w=j+1
    d=Fraction(j+1,2)
    for z in (Fraction(1,2),Fraction(3,4),Fraction(3,2),2):
        assert (z,w*z,w*d)==(z,(j+1)*z,Fraction((j+1)**2,2))
        assert w*z<=4**j and w*d<=4**j

def factors(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p
                e+=1
            out.append((p,e))
        p=3 if p==2 else p+2
    if n>1: out.append((n,1))
    return out

s,t=3**8+5**8,3**16+5**8
for r,n,want in [(71,600000002063,2),(179,600000000227,3)]:
    fs=factors(n-s)+factors(n-t)
    assert n%216==r and len(fs)==want and all(p%4==1 for p,_ in fs)
    assert prod((e+1) for p,e in fs)>=2**want
print("tilt weights, strict L^-1/16 margins, and actual low-K support points")

# Alternative real-integer order index; no Gaussian modular powers used.
T=3**34884
N1=(185*(T*T+1)+306*T)//(26**2*17)
N2=(185*(T*T+1)-306*T)//(8**2*17)
rows=((7,1093,1),(88,353,1),(889,3557,1),(739153723,2956614893,0))
for j,p,k in rows:
    Q=(N1,N2)[k]
    assert pow(T,j,p)==1
    assert all(pow(T,j//q,p)!=1 for q,_ in factors(j))
    v=gcd(Q,pow(T,j,Q)-1)
    bad=prod(gcd(Q,pow(T,j//q,Q)-1) for q,_ in factors(j))
    while (u:=gcd(v,bad))>1: v//=u
    assert v==p and Q%(p*p)
C1=N1//2956614893
C2=N2//(353*1093*3557)
j=lcm(*(j for j,_,_ in rows))
assert j==750980182568
assert all(gcd(Q,pow(T,j,Q)-1)==1 for Q in (C1,C2))
print("independent integer T-power indices recover all four literals and clear union")

