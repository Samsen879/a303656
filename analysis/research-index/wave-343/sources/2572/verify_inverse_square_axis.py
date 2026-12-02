#!/usr/bin/env python3
"""Reconstruct the one signed deep axis on the frozen D=13 complement bridge."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from math import gcd,isqrt
from hashlib import sha256
import sys

raw25=Path(sys.argv[1]).read_bytes()
assert sha256(raw25).hexdigest()=="317f8863853a4bed1cf3655b26782e73124cd8bffb1c440c074bd1095306cb4f"
with ZipFile(BytesIO(raw25)) as archive:
    src=archive.read("verify_signed_height_phase.py").decode()
    previous_bytes=archive.read("D13_fixed_U_weighted_complement.zip")
z={"previous_bytes":previous_bytes}
prefix=src[:src.index("def phase(")]
assert prefix.count("raw=Path(sys.argv[1]).read_bytes()")==1
exec(prefix.replace("raw=Path(sys.argv[1]).read_bytes()","raw=previous_bytes"),z)
N,H,f,g,A,sigma,lo,hi,ez=(z[k] for k in ("N","H","f","g","A","sigma","lo","hi","ez"))
al,ah,bl,bh=(z[k] for k in ("left","right","lowb","highb"))
anchors=z["x"]["base"]["env"]["env"]["records"]
assert [r[-1] for r in anchors]==[1694572635,337744603]
n=22610
assert g==3**n and gcd(g,N)==1 and gcd(13*A,N)==1
assert H*N==z["x"]["n0"]
EL,EU=ez
U=anchors[0][4]
assert (U%64,U%3)==(27,2)

C=13*A//g
p=f[25]
assert C*g==13*A and C%3 and gcd(p,13*A)==1 and 13*al>bh
def ceil(a,b):return -((-a)//b)
def band(j):
    D=3**(22610-j)
    aa=(ceil(13*al,D),13*ah//D)
    bb=(ceil(bl,D),bh//D)
    assert aa[0]>bb[1]
    lo,hi=23000,25000
    while hi-lo>1:
        h=(hi+lo)//2
        if 3**h>2*aa[1]:hi=h
        else:lo=h
    assert 3**hi>2*aa[1]>=3**(hi-1)
    assert hi<2*22610-4*j and hi+2*j<2*22610
    return D,aa,bb,hi
DS={j:band(j) for j in range(1,50)}
assert tuple(DS[j][3] for j in range(1,50))==tuple(range(23582,23631))
print("FULL_SIGNED_PHASE_RANGE",49,DS[1][3],DS[49][3],flush=True)
def phase_e(e):
    m=3**100
    F=(sigma-(13*H% m * (e%m))**2)%m
    if not F:return None
    v=0
    while F%3==0:
        F//=3
        v+=1
    if v%2 or F%3!=1:return None
    return v//2
def invsqrt(c,h):
    assert c%3==1
    y=1;u=1
    while u<h:
        u=min(2*u,h)
        M=3**u
        y=y*((3-(c%M)*y*y)%M)*((M+1)//2)%M
    assert (c*y*y-1)%3**h==0
    return y
def recover(e,j):
    D,Ia,Ib,h=DS[j]
    m=3**h
    mm=m*3**(2*j)
    c=(26*U-pow(13*H*e,2,mm))%mm
    assert c%3**(2*j)==0
    c//=3**(2*j)
    w=(C*invsqrt(c,h))%m
    w=min(w,m-w)
    place="a" if Ia[0]<=w<=Ia[1] else ("b" if Ib[0]<=w<=Ib[1] else "")
    return w,place
def ih(n):return sha256(format(n,'x').encode()).hexdigest()
def chi(x):
    y=pow(x%p,(p-1)//2,p)
    return -1 if y==p-1 else y


R0=g*N-13*H*EL**2
R1=g*N-13*H*EU**2
width_num=(R0*EU)**2-(R1*EL)**2
width_den=(g*N*EL)**2
assert R0>0 and R1>0 and 0<25*width_num<width_den
assert width_num*10**6//width_den==38562
print("SIGNED_TRACE_WIDTH_PPM_FLOOR",38562,flush=True)

def v_p(n,p):
    assert n
    m=0
    while n%p==0:
        m+=1
        n//=p
    return m,n

def local_square(v,p):
    vv,u=v_p(v,p)
    if vv%2:
        return False
    if p==2:
        return u%8==1
    return pow(u%p,(p-1)//2,p)==1

def quartic(Z,Gamma,m):
    Z2=Z*Z%m
    return (Z2*Z2-(Gamma%m)*Z2+pow(13*A,2,m))%m

def reverse(w,c,j,m):
    w2=w*w%m
    return (pow(3,2*n-4*j,m)*w2*w2-(c%m)*w2+pow(C,2,m))%m

def original_check(e,k,j,w,side):
    """Return the exact oriented data if this uniquely recovered candidate works."""
    assert N==e*k and EL<=e<=EU and lo<=k<=hi and 1<=j<=49
    D,IA,IB,h=DS[j]
    assert w%3
    B0,rem=divmod(C,w)
    if rem:
        return None
    big,small=D*w,3**j*B0
    T,b=(big,small) if side=="a" else (small,big)
    assert T*b==13*A
    a,rr=divmod(T,13)
    if rr or T<=b or not (al<=a<=ah and bl<=b<=bh):
        return None
    Gamma=26*U-(13*H*e)**2
    c,v=divmod(Gamma,3**(2*j))
    assert not v and c%3==1
    if reverse(w,c,j,3**(2*n-2*j-2)) or quartic(big,Gamma,k*k):
        return None
    L,M,R=b-T,b+T,g*k-13*H*e
    # Full trace follows by the CRT and the strict width certificate.
    assert L<0 and L*L==sigma-R*R and M*M==sigma+52*A-R*R
    x,u=divmod(3*L+2*R,26)
    y,v=divmod(3*R-2*L,26)
    if u or v:
        return None
    ops=z["x"]["base"]["env"]["env"]
    add,mul2,norm=ops["add"],ops["mul2"],ops["N"]
    d,t=H*e,g*k
    Z0=(x,y);Z1=add(Z0,(3*a,-2*a));Z2=add(Z0,(2*d,3*d));Z3=add(Z1,(2*d,3*d))
    Bsrc,Csrc=ops["B"],ops["C"]
    assert (2*norm(Z0),2*norm(Z1),2*norm(Z2),2*norm(Z3))==(U-Bsrc,U-Csrc,U+Csrc,U+Bsrc)
    m0,m1=mul2(Z0,Z3),mul2(Z1,Z2)
    assert (norm(m0),norm(m1))==(U*U-Bsrc*Bsrc,U*U-Csrc*Csrc)
    assert ops["sub"](m1,m0)==(24*a*d,10*a*d)
    return a,b,d,t,Z0

# Literal original anchors also validate the inverse-square recovery itself.
# Their actual t^2 is subtracted since these controls have their own plus axes.
positive=(
    (1694572635,0,n,"098188be28d22d6642f2e717e3a2d21cffdca8d171ea1b09897bec2c25445a16"),
    (337744603,n,0,"35c19ea7510dcbe8d502d0a9257d30c8aa484a0c6bc5dd03323925d56c4bfdaf"),
)
for record,expected in zip(anchors,positive):
    a,b,d,t,U0,tag=record
    T=13*a
    u,v=v_p(T,3)[0],v_p(b,3)[0]
    j=min(u,v)
    w=(T if u>v else b)//3**(n-j)
    h=24000
    c=26*U0-(13*d)**2-t*t
    assert c==T*T+b*b and c%3**(2*j)==0
    assert 2*w<3**h and 2*n-4*j>=h
    r=C*invsqrt((c//3**(2*j))%3**h,h)%3**h
    assert min(r,3**h-r)==w
    row=(tag,u,v,ih(w))
    assert row==expected
    print("POSITIVE_NATIVE_AXIS_RECOVERY",row,flush=True)

# In-height literal plus divisors survive simultaneous local square tests at
# every prime of the six orders, the orientation prime 13, and f[25].
# They then fail the correlation of the reconstructed signed axis at f[25].
samples=(
 (6092669545822339474723914585294268441576273833551184352433,289,1,"b",
  "a40a9fd5caf755680dee2fd67ddba01347b905db99cc43db7fa85073d969697e",
  "9a92d1cc756210ffc8301d3c707da1e88e60d17845c943533757e435df6f7a1e",
  18827949343654715871986071112679780161438462574481402314,
  "f24bfdd1d50e7deeb48f9efee1612f52db24152a1e131cee78e4473065d7505d"),
 (6097411582335915437246645249547551310052639384255524095617,593,2,"a",
  "c3194aa0d44f03c4421f35036f1b2b6af96ccc985741e2ab5c5fedd07a39d1af",
  "5a58b4602b01747a8c2f57d2e665f8245ac3479e87c2fa9c11d8c0118bb26ca0",
  5388284762151558490675107539966334067010405845510411483,
  "b40ac6133fcfc4c4a932c7822a89144bcb5d413521886f68bae7015d24fc3de2"),
)
assert p==60766904630267024548278138793713910203082194253185796129
assert all(m%2==0 for m in z["x"]["orders"].values())
for e,phase,j,side,wh,kh,value,divh in samples:
    k,rem=divmod(N,e)
    assert not rem and EL<=e<=EU and lo<=k<=hi and p%2==1 and k%p==0
    assert (k%864,ih(k),phase_e(e))==(phase,kh,j)
    L2=sigma-(g*k-13*H*e)**2
    M2=L2+52*A
    assert L2>0 and M2>0 and g*k>13*H*e
    for prime in (2,3,13,17,19,p):
        assert local_square(L2,prime) and local_square(M2,prime)
    assert all(isqrt(v)**2!=v for v in (L2,M2))
    w,a=recover(e,j)
    assert (a,ih(w),ih(C%w))==(side,wh,divh) and C%w
    G=26*U-(13*H*e)**2
    dd=DS[j][0]
    assert quartic(dd*w,G,p)==value and value!=0
    assert original_check(e,k,j,w,side) is None
    print("LITERAL_LOCAL_POSITIVE_AXIS_NEGATIVE",e,j,side,wh,value,divh,flush=True)
