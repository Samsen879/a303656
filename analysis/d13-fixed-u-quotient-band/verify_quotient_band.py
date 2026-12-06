#!/usr/bin/env python3
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys

show_ledger = '--ledger' in sys.argv
if show_ledger:
    sys.argv.remove('--ledger')

pin = "b7585bfb6e9b78070fb62695892bd50760fd0bc57aef42cbd209965edfed8870"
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

G=3**22610
H=3**34884
JMAX=64
assert S%G==0 and 2*(S//G)==H*H+1 and isqrt(H)**2==H

def hx(n):
    return format(n,"x")

def hash_num(n):
    return sha256(hx(n).encode()).hexdigest()

def ceil_div(a,b):
    return -((-a)//b)

def quotient_remainder(h,k,q):
    # ell is the unsigned quotient. z is the quotient after exact remainder adjustment.
    assert k>0 and h%2==1
    v=h-q*k
    ell,s=divmod(v*v+1,k)
    twice_r=(v*v+1+(q*q*k%2)*k)%(2*k)
    assert twice_r%2==0
    r=twice_r//2
    z=(v*v+1-twice_r)//k
    assert (q*q*k+2*q*v+z)%2==0
    d=(q*q*k+2*q*v+z)//2
    assert v*v+1==z*k+2*r and 0<=r<k
    return d,r,v,ell,z

def discriminant(h,q,j,r=0):
    return j*j+4*h*q*j-4*q*q+8*q*q*r

def quotient_roots(h,q,j,r=0):
    dis=discriminant(h,q,j,r)
    if dis<0:
        return "negative", ()
    root=isqrt(dis)
    if root*root!=dis:
        return "nonsquare", ()
    roots=set()
    for delta in (-root,root):
        k,rest=divmod(2*q*h+j+delta,2*q*q)
        if not rest and k>r and (q*q*k+j)%2==0:
            d,u,v,_,z=quotient_remainder(h,k,q)
            assert u==r and z==j
            roots.add(k)
    return "square",tuple(sorted(roots))

def band(h,q,J):
    assert h>0 and q>0 and J>0
    dis=discriminant(h,q,J)
    if dis<0:
        return None
    root=isqrt(dis)
    lo=ceil_div(2*h*q+J-root,2*q*q)
    hi=(2*h*q+J+root)//(2*q*q)
    if lo>hi or hi<1:
        return None
    lo=max(lo,1)
    assert (h-q*lo)**2+1<=J*lo and (h-q*hi)**2+1<=J*hi
    assert (h-q*(lo-1))**2+1>J*(lo-1) and (h-q*(hi+1))**2+1>J*(hi+1)
    return lo,hi

def small_controls():
    count=0
    for h in range(3,60,2):
        s0=(h*h+1)//2
        for k in range(1,2*h+1):
            q=(2*h+k)//(2*k)
            if q==0:
                continue
            d,r,v,ell,z=quotient_remainder(h,k,q)
            assert (d,r)==divmod(s0,k)
            assert k in quotient_roots(h,q,z,r)[1]
            if r==0:
                lo,hi=band(h,q,z)
                assert lo<=k<=hi
            count+=1
    assert quotient_roots(7,1,1)==("square",(5,))
    return count

def local_wheel_gate(k,sigma):
    residues=[]
    for p in (81,11,23,29,31):
        d=(S//G)*pow(k,-1,p)%p
        r=G*k-13*d
        L2=(sigma-r*r)%p
        M2=(L2+52*A)%p
        squares={i*i%p for i in range(p)}
        assert L2 in squares and M2 in squares
        residues.append((p,k%p))
    return tuple(residues)

def real_clock(k,sigma):
    # R=(G*k^2-13*S_0)/k is rational. It is positive throughout the arc.
    rp=G*k*k-13*(S//G)
    rad=sigma*k*k-rp*rp
    assert rp>0 and rad>0
    z=isqrt(rad)//k
    return -z-((z*k)**2!=rad),-z

def real_native(k,d,j,q,u,box):
    assert k>0 and k%2==1 and d>0 and d*k==S//G
    t=G*k
    R=t-13*d
    assert 2*R==(2*G+13*q*q)*k-26*q*H-13*j
    rad=26*(u-B)-R*R
    if R<=0 or rad<=0:
        return False
    v=isqrt(rad)
    if v*v!=rad or not box[0]<=-v<=box[1]:
        return False
    L=-v
    md=L*L+52*A
    M=isqrt(md)
    return (M*M==md and (M-L)%26==0 and (M+L)%2==0 and
            (3*L+2*R)%26==0 and (3*R-2*L)%26==0)

def quotient_audit(case,target):
    a0,b0,d0,t0,u,tag=target
    assert tag==1694572635
    sigma=26*(u-B)
    k=int(case["k_hex"],16)
    x=G*k
    assert hash_num(x)==case["source_t_sha"]=="8801d2849a255a9288a7afc023a32c447aaea18344dd83c8f43a1565e42e7975"
    assert k%2==0 and k%3 and hash_num(S%x)==case["source_remainder_sha"]=="df7ebdc9a5f975d70826f9bbdfc976bc93d6262e0efcd64672e8c4607884a4c4"
    bridge=tuple(int(z,16) for z in case["bridge"])
    clock=tuple(int(z,16) for z in case["counter_clock"])
    assert clock==real_clock(k,sigma) and bridge[0]<=clock[0]<=clock[1]<=bridge[1]
    congruences=local_wheel_gate(k,sigma)
    assert congruences==((81,73),(11,3),(23,11),(29,28),(31,22))

    qflat,vr=divmod(H,k)
    qnearest=qflat+(2*vr>k)
    d,r,v,ell,z=quotient_remainder(H,k,qnearest)
    assert (d,r*G)==divmod(S,x) and 0<r<k and 2*abs(v)<k
    assert 2*(x-13*d)==(2*G+13*qnearest*qnearest)*k-26*qnearest*H-13*z
    assert ell>JMAX
    # Every integer q has residual square at least that of the nearest q.
    assert abs(H-(qnearest-1)*k)>abs(v) and abs(H-(qnearest+1)*k)>abs(v)

    # Lift the wheel control to the true dyadic and 13-adic plus-axis residues
    # of the receiver. The CRT step retains its prior wheel address.
    period=81*11*23*29*31
    side_mod=256*13
    choice=(t0*pow(G,-1,side_mod)-k)*pow(period,-1,side_mod)%side_mod
    kk=k+choice*period
    xx=G*kk
    assert choice and kk%2 and xx%side_mod==t0%side_mod
    assert S*pow(xx,-1,side_mod)%side_mod==d0%side_mod
    assert local_wheel_gate(kk,sigma)==congruences
    cl,ch=real_clock(kk,sigma)
    assert bridge[0]<=cl<=ch<=bridge[1]
    qf,w=divmod(H,kk)
    qq=qf+(2*w>kk)
    dd,rr,vv,ee,zz=quotient_remainder(H,kk,qq)
    assert (dd,rr*G)==divmod(S,xx) and rr and ee>JMAX and 2*abs(vv)<kk

    q=isqrt(qf)**2
    assert q>0 and q<=qf
    lower,upper=band(H,q,JMAX)
    assert lower<=upper and lower>4*JMAX
    assert not lower<=k<=upper and not lower<=kk<=upper
    L0,L1=real_clock(lower,sigma)[1],real_clock(upper,sigma)[0]
    assert bridge[0]<L0<L1<bridge[1]
    assert 100*L0*L0<99*sigma and 100*L1*L1>sigma
    # For this q, every square j with 0<j<2q has a discriminant strictly
    # between the two squares below and at 4Hqj.
    assert JMAX<2*q
    assert 4*q*q<4*isqrt(H)*isqrt(q)-1
    counts={}
    ledger=[]
    for j in range(1,JMAX+1):
        t=isqrt(j)
        D=discriminant(H,q,j)
        if t*t==j:
            lead=2*isqrt(H)*isqrt(q)*t
            assert (lead-1)**2<D<lead**2
            status="square_leading_gap"
            result=()
        else:
            status,result=quotient_roots(H,q,j)
        s=("native" if any(real_native(k,quotient_remainder(H,k,q)[0],j,q,u,(L0,L1))
                           for k in result if lower<=k<=upper) else status)
        assert s!="native"
        assert not result
        counts[s]=1+counts.get(s,0)
        ledger.append((j,s,hash_num(D)))
    assert counts=={"square_leading_gap":8,"nonsquare":56}

    result=(tag,congruences,k.bit_length(),qnearest.bit_length(),ell.bit_length(),hash_num(ell),
          hash_num(r),(choice,kk%2,ee.bit_length(),hash_num(ee),hash_num(rr)),q.bit_length(),hash_num(q),(upper-lower).bit_length(),
          (L1-L0).bit_length(),hash_num(lower),hash_num(upper),hash_num(L0),hash_num(L1),
          tuple(sorted(counts.items())),sha256(repr(ledger).encode()).hexdigest())
    print("QUOTIENT_CONTROL",result,flush=True)
    if show_ledger:
        print("QUOTIENT_LEDGER",json.dumps((hx(k),hx(qnearest),hx(ell),hx(r),hx(kk),hx(qq),hx(ee),hx(rr),hx(q),hx(lower),
            hx(upper),hx(L0),hx(L1),ledger)))
    return result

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
if "case" not in globals():
    raw_case=Path(__file__).with_name("bridge_case.json").read_bytes()
    assert sha256(raw_case).hexdigest()=="a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"
    case=json.loads(raw_case)
res=(small_controls(),quotient_audit(case,records[0]))
digest=sha256(repr(res).encode()).hexdigest()
assert digest=="c0e10e63a0a1a0d19aabd42d1069708e0f1ce9cecbf535fc422a3419957695b0"
print("QUOTIENT_RECEIPT",digest)
