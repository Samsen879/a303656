#!/usr/bin/env python3
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys

pin = "8f55ecc4f4918dd58c170077f5e61442e8c028e9904e857fcc20eb07ac4f87b2"
if len(sys.argv)>1:
    source = Path(sys.argv[1])
    assert sha256(source.read_bytes()).hexdigest() == pin
    with ZipFile(source) as archive:
        raw = archive.read("axes.json")
else:
    raw = Path(__file__).with_name("axes.json").read_bytes()
assert sha256(raw).hexdigest() == "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
fixtures = json.loads(raw)
B, C = 3**92378, 3**22610
A, S = (B-C)//2, (B+C)//2
V = isqrt(2*B*B+25)
E = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
assert A%13==0 and A%169 and S%13
PI, PB = (3,2), (3,-2)

def phi3(n):
    ps = [p for p in range(2,n+1) if n%p==0
          and all(p%d for d in range(2,isqrt(p)+1))]
    num, den = 1,1
    for mask in range(1<<len(ps)):
        d=prod(p for j,p in enumerate(ps) if mask>>j&1)
        val=3**(n//d)-1
        if mask.bit_count()&1:
            den*=val
        else:
            num*=val
    q,r=divmod(num,den)
    assert not r
    return q

def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def sub(x,y):
    return x[0]-y[0],x[1]-y[1]

def N(x):
    return x[0]**2+x[1]**2

def mul2(x,y):
    return tuple(2*t for t in mul(x,y))

def vp(x,p):
    assert x
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v

def divg(x,y):
    n=N(y)
    q=[divmod(t,n) for t in mul(x,(y[0],-y[1]))]
    return tuple(t for t,r in q) if all(r==0 for t,r in q) else None

def strip(x):
    assert divg(x,PB) is None
    e=vp(N(x),13)
    original=x
    for _ in range(e):
        x=divg(x,PI)
        assert x is not None
    assert N(original)==13**e*N(x) and N(x)%13
    g=gcd(*x)
    stock=N(x)//g
    stock//=stock&-stock
    return e,g,stock,x

def depth_cap(b):
    low,high=0,b.bit_length()
    while high-low>1:
        k=(low+high)//2
        if 13**(2*k)+1<=2*b:
            low=k
        else:
            high=k
    assert 13**(2*low)+1<=2*b<13**(2*(low+1))+1
    return low

def zmod(z,m):
    return tuple(v%m for v in z)

records=[]
for f in fixtures:
    a=int(f["a_hex"],16)
    d=f["q"]*3**f["ell"]*prod(phi3(j) for j in f["J"])
    b,rr=divmod(A,a)
    t,ss=divmod(S,d)
    assert not rr and not ss and min(a,b,d,t)>0
    ll,lr=b-13*a,t-13*d
    x,rx=divmod(3*ll+2*lr,26)
    y,ry=divmod(3*lr-2*ll,26)
    assert not rx and not ry
    z0=(x,y)
    z1=add(z0,(3*a,-2*a))
    z2=add(z0,(2*d,3*d))
    z3=add(z1,(2*d,3*d))
    U=B+2*N(z0)
    assert sha256(format(U,"x").encode()).hexdigest()==f["expected_U_hex_sha256"]
    tag=U%2**32
    assert B<U<=V and (U%64,U%3)==(27,2)
    assert (2*N(z1),2*N(z2),2*N(z3))==(U-C,U+C,U+B)
    gm,gp=mul2(z0,z3),mul2(z1,z2)
    assert (N(gm),N(gp))==(U*U-B*B,U*U-C*C)
    assert sub(gp,gm)==(24*a*d,10*a*d)
    for i,e in enumerate(E,1):
        for j,p in enumerate(F,1):
            z=(pow(U,2,p*p)-pow(3,e,p*p))%(p*p)
            assert ((z%p==0,z==0)==(bool((i&j).bit_count()%2),False))
        assert all(pow(U,2,p)!=pow(3,e,p) for p in I)
    assert gcd(N(z0),N(z3))==1
    low,high=strip(z0),strip(z3)
    assert (low[0],high[0])==((1,0) if tag==1694572635 else (0,0))
    strip_caps=(depth_cap(min(low[2],high[2])),depth_cap(min(N(z0),N(z3))))
    down,up=mul((6,4),z0),mul((6,4),z3)
    assert zmod(down,13)==zmod(up,13) and ll%13 and lr%13
    wrong=mul(low[3],PB) if low[0]==1 else None
    if wrong:
        assert N(wrong)==N(z0) and divg(wrong,PB) is not None
        assert zmod(mul((6,4),wrong),13)==(0,0)
    # A real Gaussian integer lower target i*z0. Its unique compatible
    # upper mod 169 is checked by an independent exhaustive one-digit read.
    m=169
    lower=(0,1)
    lo=mul(lower,down)[0]
    norm_upper=[]
    for u in range(0,m,13):
        for v in range(1,m,13):
            if (u*u+v*v)%m==1 and (mul((u,v),up)[0]**2-lo*lo-52*A)%m==0:
                norm_upper.append((u,v))
    assert len(norm_upper)==1 and norm_upper[0]!=(0,1)
    H=mul(norm_upper[0],(0,-1))
    _,n0=mul((0,1),up)
    assert (H[1]//13*n0+2*d)%13==0 and H[1]%169
    data=(tag,U%169,(low[0],high[0]),(N(z0)//low[2],N(z3)//high[2]),
          strip_caps,zmod(z0,13),zmod(z3,13),None if wrong is None else zmod(wrong,13),
          norm_upper[0])
    print("D13_NONUNIT",data)
    records.append(data)
assert [r[0] for r in records]==[1694572635,337744603]
assert sha256(repr(records).encode()).hexdigest()=="9e1b5e33183144c1e29060368fbe7f1ae911337175af1aa22d3d06bd1060b07c"
print("D13_NONUNIT_RECEIPT",sha256(repr(records).encode()).hexdigest())
