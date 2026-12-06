from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

old = run_path(str(Path(__file__).with_name("verify.py")))
p,G,C,Q,v,z,diff = (old[k] for k in ("p","G","C","Q","v0","z0","diff"))
N,mul,add,sc = (old[k] for k in ("N","mul","add","sc"))

def crt(x,M,y,q):
    return x+M*((y-x)*pow(M,-1,q)%q)

def ratio(w,q):
    x,y=v
    t=pow(N(v),-1,q)
    return tuple(c*t%q for c in mul(w,(x,-y)))

a,b=0,0
M=1
for q in (256,27,103,127,131,151):
    D,E=diff(4*q)
    if q==256:
        Z=((D//4-N(v)-v[1]*z[1])*pow(v[0],-1,q)%q,z[1])
        assert all((i-j)%8==0 for i,j in zip(Z,z))
        Y=next((0,y) for y in range(q) if (y*y-N(Z)-E)%q==0)
    else:
        Z=z
        Y=next((x,y) for x in range(q) for y in range(q)
               if (x*x+y*y-N(Z)-E)%q==0
               and ratio(add((x,y),sc(-1,Z)),q)[1]% (3 if q==27 else q))
    assert (N(add(Z,sc(2,v)))-N(Z)-D)%q==0
    assert (N(Y)-N(Z)-E)%q==0
    r,s=ratio(add(Y,sc(-1,Z)),q)
    if q==256: assert s%2
    a,b=crt(a,M,r,q),crt(b,M,s,q)
    M*=q

Dp,Ep=diff(p*p)
T=(Ep-Dp)%(p*p)
nv=N(v)%(p*p)
assert (Dp+4*nv)%(p*p)==0
rows=[]
for c in (309273781,309293208):
    r,s=crt(a,M,c,p*p),crt(b,M,2,p*p)
    E=(T-nv*((r-2)**2+s*s))%(p*p)
    assert E%p==0
    digit=(E//p)*pow(2*s*nv,-1,p)%p
    rows.append((r,s,digit))
M*=p*p
assert [t for _,_,t in rows]==[0,11744]
J=lcm(M,*(abs(r-2) for r,s,t in rows))
assert max(M,J)<2**300 and C>5000
for r,s,t in rows:
    m=1+100*J
    R,S=2*m+r-2,m+s-1
    assert gcd(m,R)==1
    assert (R-r)%M==(S-s)%M==(m-1)%M==0
    assert abs(R-2*m)*100<m and abs(S-m)*100<m
print("DEPTH",M,J,rows)

from fractions import Fraction as F

def construct(D,E,t,row):
    r0,s0,_=row
    m=1+J*t
    r,s=2*m+r0-2,m+s0-1
    step=M*m
    vr=[m*(c*pow(m,-1,M)%M) for c in v]
    cx=isqrt(D//4)
    x=vr[0]+step*((cx-vr[0])//step)
    y=vr[1]-step*((2*vr[1]+step)//(2*step))
    V=(x,y)
    n=N(V)
    A=F(D,4*n)-1
    B=(F(E,n)-2*F(r,m)*A-F(r*r+s*s,m*m))/(2*F(s,m))
    Z=mul((A,B),V)
    W=mul((F(r,m),F(s,m)),V)
    assert all(w.denominator==1 for w in W)
    return V,Z,W

def red(x,q):
    return x.numerator*pow(x.denominator,-1,q)%q

D,E=[4*M*2**1000+r for r in diff(4*M)]
for row in rows:
    V,Z,W=construct(D,E,100,row)
    assert N(add(Z,sc(2,V)))-N(Z)==D
    assert N(add(Z,W))-N(Z)==E
    assert 0<N(Z)<D
    assert [red(N(Z),q) for q in (64,27,103,127,131,151)]==[16,2,0,73,0,0]
    U=add(Z,sc(2,V))
    assert red(N(U),p*p)==0
    assert (red(N(U),p**4)==0)==(row[-1]==0)
    assert any(z.denominator!=1 for z in Z)
print("PASS_DEPTH rational reconstruction and six marks")
