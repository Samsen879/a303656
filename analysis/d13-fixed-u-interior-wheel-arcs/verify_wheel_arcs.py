#!/usr/bin/env python3
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile
from bisect import bisect_left, bisect_right
import json
import sys

show_ledger = '--ledger' in sys.argv
if show_ledger:
    sys.argv.remove('--ledger')

pin = "ec4fa01f81cdeedd890f889aea7eb2659d77785cc7c3eecff2aa3b74b6b95684"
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



G=3**22610
assert A%G==0 and S%G==0 and A//G%3 and S//G%3 and A%13==0 and A%169 and S%13
AXES=("a","b","d","t")

def ceil_div(a,b):
    return -((-a)//b)

def root_bounds(n):
    x=isqrt(n)
    return x,x+(x*x!=n)

MODULI=(81,11,23,29,31)
PERIOD=prod(MODULI)

def local_set(sigma,i,q):
    target=A//G if i<2 else S//G
    assert gcd(target,q)==1
    squares={x*x%q for x in range(q)}
    high,g,tmp=(sigma, G%q,52*(S if i<2 else A)%q)
    out=[]
    for k in range(q):
        if gcd(k,q)>1:
            continue
        x=g*k%q
        other=target*pow(k,-1,q)%q
        signed=other-13*x if i%2==0 else x-13*other
        rad=(high-signed*signed)%q
        if rad in squares and (rad+tmp)%q in squares:
            out.append(k)
    return tuple(out)

def make_wheel(sigma,i):
    mod=1
    res=[0]
    checks=[]
    for q in MODULI:
        local=local_set(sigma,i,q)
        checks.append(local)
        inv=pow(mod,-1,q)
        res=[a+mod*((b-a)*inv%q) for a in res for b in local]
        mod*=q
    res=tuple(sorted(res))
    assert mod==PERIOD and len(res)==len(set(res))
    assert len(res)==prod(map(len,checks))
    for q,allowed in zip(MODULI,checks):
        assert all(x%q in allowed for x in res)
    return res,tuple(checks)

def predecessor(res,k):
    z,r=divmod(k,PERIOD)
    j=bisect_right(res,r)
    return z*PERIOD+res[j-1] if j else (z-1)*PERIOD+res[-1]

def successor(res,k):
    z,r=divmod(k,PERIOD)
    j=bisect_left(res,r)
    return z*PERIOD+res[j] if j<len(res) else (z+1)*PERIOD+res[0]

def cmp(a,b):
    return (a>b)-(a<b)

def compare_rad(num,den,sign,rad):
    # Exact sign of num/den - sign*sqrt(rad), denominator positive.
    assert den>0 and rad>0 and sign in (-1,1)
    if num*sign<=0:
        return -sign
    return sign*cmp(num*num,den*den*rad)

def plus_floor(rad,sign,i):
    low,high=root_bounds(rad)
    if sign==-1:
        low,high=-high,-low
    nl,nh=root_bounds(rad+52*S)
    if i==2:
        a,b=(nl-high)//26,(nh-low)//26
    else:
        a,b=(nl+low)//2,(nh+high)//2
    assert 0<a<=b<=a+2
    def le(k):
        if i==2:
            return compare_rad(S-13*k*k,k,sign,rad)>=0
        return compare_rad(k*k-13*S,k,sign,rad)<=0
    assert le(a) and not le(b+1)
    return max(k for k in range(a,b+1) if le(k))

def clock_at(sigma,i,x,sign,center):
    # Exact integer floor/ceiling of the real event, and its side of center.
    assert x>0 and center<0
    if i<2:
        z=A-13*x*x if i==0 else x*x-13*A
        assert z<0 and z*z<sigma*x*x
        return z//x,ceil_div(z,x),cmp(z,center*x)
    y=S-13*x*x if i==2 else x*x-13*S
    u=sigma*x*x-y*y
    assert y*sign>0 and u>0
    a=isqrt(u)//x
    integral=a*a*x*x==u
    return -a-(not integral),-a,-cmp(u,center*center*x*x)

def event_pairs(wheels,sigma,a,b,sign,center):
    rad=sigma-center*center
    assert isqrt(rad)**2!=rad
    floors=(a,b,plus_floor(rad,sign,2),plus_floor(rad,sign,3))
    pairs=[]
    for i,(res,f) in enumerate(zip(wheels,floors)):
        if not res:
            continue
        if i<2:
            assert not (f%G==0 and f//G%PERIOD in res)
        km=(f-(i<2))//G
        kp=ceil_div(f+1,G)
        near0,near1=predecessor(res,km),successor(res,kp)
        far0,far1=predecessor(res,near0-1),successor(res,near1+1)
        for k in (near0,near1,far0,far1):
            assert k>0 and k%PERIOD in res
        assert far0<near0<=km<kp<=near1<far1
        close=[]; distant=[]
        for k,ch in ((near0,close),(near1,close),(far0,distant),(far1,distant)):
            x=G*k
            fl,ce,side=clock_at(sigma,i,x,sign,center)
            assert side
            ch.append((side,fl,ce,sign,i,x))
        close.sort()
        distant.sort()
        assert close[0][0]==distant[0][0]==-1 and close[1][0]==distant[1][0]==1
        pairs.append((close,distant))
    return pairs

def gap(rows):
    return max(fl+1 for side,fl,ce,sign,i,x in rows if side<0),min(
        ce-1 for side,fl,ce,sign,i,x in rows if side>0)

def guard_geometry(receiver,lo,hi):
    a,b,d,t,u,tag=receiver
    s=26*(u-B)
    assert lo<hi<0 and lo*lo<s
    cuts=(0,s,(b-13*a)**2,(t-13*d)**2,(t-13*d)**2+52*C)
    for z in cuts:
        assert 100*(hi*hi-z)>s or 100*(z-lo*lo)>s
    return (1000000*hi*hi//s,1000000*lo*lo//s)

def test_positive(fixture):
    a,b,d,t,u,tag=fixture
    sigma=26*(u-B)
    choices=[(i,x) for i,x in enumerate((a,b,d,t)) if x%G==0]
    assert len(choices)==1
    i,x=choices[0]
    res,checks=make_wheel(sigma,i)
    k=x//G
    assert k%PERIOD in res and all(k%q in rr for q,rr in zip(MODULI,checks))
    assert predecessor(res,k)==successor(res,k)==k
    assert predecessor(res,k-1)<k<successor(res,k+1)
    return tag,AXES[i],k%PERIOD

def hx(a):
    return format(a,"x")

def audit_wheel(receiver,donor,numerator,denominator,show_arrays=False):
    a,b,d,t,u,tag=receiver
    d_a,d_b,_,__,d_u,d_tag=donor
    sigma=26*(u-B)
    assert d_a%denominator==0 and d_b%numerator==0 and gcd(numerator,denominator)==1
    ca,cb=d_a//denominator*numerator,d_b//numerator*denominator
    assert ca*cb==A
    center=cb-13*ca
    center_rad=sigma-center**2
    assert center<0 and 0<center_rad
    rz=vp(center_rad,3)
    assert (rz%2 or center_rad//3**rz%3!=1) and rz<4
    assert 26*(d_u-B)-(d_b-13*d_a)**2>0
    results=[make_wheel(sigma,i) for i in range(4)]
    wheels=[res for res,checks in results]
    tables=tuple(tuple(len(local) for local in checks) for res,checks in results)
    all_lists=[event_pairs(wheels,sigma,ca,cb,sign,center) for sign in (-1,1)]
    close=[row for group in all_lists for c,f in group for row in c]
    distant=[row for group in all_lists for c,f in group for row in f]
    empty=gap(close)
    certified=gap(distant)
    assert certified[0]<empty[0]<=center<=empty[1]<certified[1]
    assert center> b-13*a and center<d_b-13*d_a
    geom=guard_geometry(receiver,*certified)
    assert certified[0]>b-13*a and certified[1]<d_b-13*d_a

    # Removing the first event in each direction of each channel is exact.
    # All of these first keys fail integer divisibility by their axis product.
    deleted={}
    for side,fl,ce,sign,i,x in close:
        prod0=(A if i<2 else S)
        rem=prod0%x
        assert rem
        deleted[i,x]=rem
    # The base wheel alone stops at the maximally close events.
    # These events witness the exact boundary of the continuous wheel gap.
    def boundary(box,rows):
        lo,hi=box
        left=[(sign,AXES[i],x) for side,fl,ce,sign,i,x in rows if side<0 and fl+1==lo]
        right=[(sign,AXES[i],x) for side,fl,ce,sign,i,x in rows if side>0 and ce-1==hi]
        assert left and right
        return tuple(tuple((sg,i,sha256(hx(x).encode()).hexdigest()) for sg,i,x in row)
                     for row in (left,right))

    tuples=[(s,hx(fl),hx(ce),sg,i,hx(x)) for s,fl,ce,sg,i,x in close]
    ties=[(s,hx(fl),hx(ce),sg,i,hx(x)) for s,fl,ce,sg,i,x in distant]
    receipt=(tag,d_tag,(numerator,denominator),rz,center_rad//3**rz%3,PERIOD,
             tables,tuple(map(len,wheels)),geom,len(deleted),
             tuple(((hi-lo)//G,sha256((":".join(map(hx,(lo,hi)))).encode()).hexdigest()) for lo,hi in (empty,certified)),
             boundary(empty,close),boundary(certified,distant),
             sha256(repr((tuples,ties)).encode()).hexdigest())
    print("WHEEL_ARC",receipt,flush=True)
    if show_arrays:
        print("WHEEL_LEDGER",json.dumps((tag,d_tag,(numerator,denominator),hx(center),list(map(hx,empty)),
             list(map(hx,certified)),tuples,ties,
             [(i,hx(x),hx(remainder)) for (i,x),remainder in sorted(deleted.items())])))
    return receipt,certified,distant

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
    records.append((a,b,d,t,U,tag))
assert [r[-1] for r in records]==[1694572635,337744603]
positives=tuple(map(test_positive,records))
print("WHEEL_POSITIVE",positives)
arcs=tuple(audit_wheel(*records,n,d,show_ledger) for n,d in ((30091,28729),(30091,27361)))
left,right=sorted(arcs,key=lambda arc:arc[1][0])
uncovered=(left[1][1]+1,right[1][0]-1)
assert uncovered[0]<uncovered[1]
row=next(row for row in left[2] if row[0]==1 and row[2]==uncovered[0])
side,fl,ce,sign,i,x=row
assert i==3 and sign==1
sigma=26*(records[0][4]-B)
res,_=make_wheel(sigma,i)
k=successor(res,x//G+1)
x=k*G
fl,ce,side=clock_at(sigma,i,x,sign,left[1][1])
assert side>0 and uncovered[0]<=fl<=ce<=uncovered[1]
cut=tuple((q,k%q) for q in MODULI)
assert all(k%q in local_set(sigma,i,q) for q in MODULI)
rem=S%x
assert rem
# Positive R makes t strictly increasing in this entire bridge.
r0,r1=(sigma-y*y for y in uncovered)
assert isqrt(r0)**2!=r0 and isqrt(r1)**2!=r1
klo,khi=ceil_div(plus_floor(r0,1,3)+1,G),plus_floor(r1,1,3)//G
assert klo<=k<=khi
def prefix_count(endpoint):
    q,r=divmod(endpoint,PERIOD)
    return q*len(res)+bisect_right(res,r)
count=prefix_count(khi)-prefix_count(klo-1)
assert count>1
bridge=(AXES[i],sign,cut,sha256(hx(x).encode()).hexdigest(),
        sha256(hx(rem).encode()).hexdigest(),(uncovered[1]-uncovered[0]).bit_length(),
        count.bit_length(),sha256(hx(count).encode()).hexdigest())
print("WHEEL_BRIDGE_CONTROL",bridge)
if show_ledger:
    print("WHEEL_BRIDGE_LEDGER",json.dumps((list(map(hx,uncovered)),(hx(fl),hx(ce)),hx(x),hx(rem),hx(count),bridge)))
digest=sha256(repr((positives,tuple(row[0] for row in arcs),bridge)).encode()).hexdigest()
assert digest=="ecca2616d9d29192b95031be8eb7de55729180f87102ec03a7fcbdf34d00cfa8"
print("WHEEL_RECEIPT",digest)
