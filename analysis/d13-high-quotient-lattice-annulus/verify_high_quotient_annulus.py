#!/usr/bin/env python3
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys

force_sturm = '--sturm' in sys.argv
if force_sturm:
    sys.argv.remove('--sturm')
show_ledger = '--ledger' in sys.argv
if show_ledger:
    sys.argv.remove('--ledger')

pin = "33e621eed7abf17c53b2b4f157bb9c28c7bf75642de47a3ec78663d3f431173a"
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
N0=S//G
PERIOD=81*11*23*29*31
assert S%G==0 and 2*N0==H*H+1

def hx(x):
    return format(x,"x")

def ihash(value):
    return sha256(hx(value).encode()).hexdigest()

def real_clock(k,sigma):
    rp=G*k*k-13*N0
    rad=sigma*k*k-rp*rp
    assert rp>0 and rad>0
    z=isqrt(rad)//k
    return -z-((z*k)**2!=rad),-z

def horner(coeff,x,mod=None):
    z=0
    for c in reversed(coeff):
        z=z*x+c
        if mod is not None:
            z%=mod
    return z

def primitive(poly):
    pt=list(poly)
    while pt and pt[-1]==0:
        pt.pop()
    c=gcd(*pt)
    return tuple(x//c for x in pt) if c else ()

def differentiate(poly):
    return tuple(i*c for i,c in enumerate(poly) if i)

def prem_positive(a,b):
    # An integer positive multiple of the ordinary rational remainder.
    a=tuple(a)
    lead=abs(b[-1])
    s=1 if b[-1]>0 else -1
    while a and len(a)>=len(b):
        j=len(a)-len(b)
        c=s*a[-1]
        coeffs=[x*lead for x in a]
        for i,d in enumerate(b):
            coeffs[i+j]-=c*d
        a=primitive(coeffs)
    return a

def sturm_seq(poly):
    seq=[primitive(poly)]
    d=primitive(differentiate(seq[0]))
    if not d:
        return seq
    seq.append(d)
    while True:
        r=prem_positive(seq[-2],seq[-1])
        if not r:
            return seq
        seq.append(tuple(-x for x in r))

def limit_sign(poly,num,side):
    # Sign immediately on the indicated side of num/2.
    scale=1
    while poly:
        z,e=0,1
        for c in reversed(poly):
            z=z*num+c*e
            e <<= 1
        if z:
            return scale*(1 if z>0 else -1)
        poly=differentiate(poly)
        scale*=side
    raise AssertionError("zero polynomial in Sturm sequence")

def all_integer_roots(poly,lo,hi):
    seq=sturm_seq(poly)
    roots=[]
    seen=0
    stack=[(lo,hi)]
    def variation(num,side):
        values=[limit_sign(p,num,side) for p in seq]
        return sum(a!=b for a,b in zip(values,values[1:]))
    while stack:
        a,b=stack.pop()
        seen+=1
        count=variation(2*a-1,1)-variation(2*b+1,-1)
        assert 0<=count<=len(poly)-1
        if not count:
            continue
        if a==b:
            if horner(poly,a)==0:
                roots.append(a)
        else:
            m=(a+b)//2
            stack.extend(((m+1,b),(a,m)))
    assert seen<=1+2*(len(poly)-1)*(hi-lo).bit_length()
    return roots,seen

def convolve(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def control_sturm():
    # Both half-integer boundaries and a multiple integer root are explicit.
    poly=(1,)
    for fac in ((5,1),(2,2),(2,2),(-1,2),(-1,1)):
        poly=convolve(poly,fac)
    roots,seen=all_integer_roots(poly,-3,5)
    assert roots==[-1,1]
    return seen

def original_candidate(k,sigma,U,window):
    d,rr=divmod(N0,k)
    if rr:
        return ("not_divisor",ihash(rr))
    t=G*k
    R=t-13*d
    if R<=0 or R*R>=sigma:
        return ("not_in_height_arc",)
    r1=sigma-R*R
    r2=r1+52*A
    L0,M=isqrt(r1),isqrt(r2)
    squares=(L0*L0==r1,M*M==r2)
    if not all(squares):
        return ("square_pair_failure",squares,ihash(r1),ihash(r2))
    L=-L0
    if not window[0]<=L<=window[1]:
        return ("outside_projected_interval",)
    a,ar=divmod(M-L,26)
    b,br=divmod(M+L,2)
    x,xr=divmod(3*L+2*R,26)
    y,yr=divmod(3*R-2*L,26)
    if ar or br or xr or yr or min(a,b,d,t)<=0 or a*b!=A:
        return ("wrong_native_factors",)
    z0=(x,y)
    z1=add(z0,(3*a,-2*a))
    z2=add(z0,(2*d,3*d))
    z3=add(z1,(2*d,3*d))
    assert B<U<=V and (U%64,U%3)==(27,2)
    assert B+2*N(z0)==U and (2*N(z1),2*N(z2),2*N(z3))==(U-C,U+C,U+B)
    gm,gp=mul2(z0,z3),mul2(z1,z2)
    assert (N(gm),N(gp))==(U*U-B*B,U*U-C*C)
    assert sub(gp,gm)==(24*a*d,10*a*d)
    # All 49+42 checks are determined by this same verified literal U.
    return ("native",tuple(map(hx,(a,b,d,t,x,y))))

def audit_next(bridge_case,certificate,target):
    a,b,d,t,U,tag=target
    assert tag==1694572635
    kc=int(bridge_case["k_hex"],16)
    assert ihash(G*kc)==bridge_case["source_t_sha"]
    assert ihash(S%(G*kc))==bridge_case["source_remainder_sha"]
    bridge=tuple(int(v,16) for v in bridge_case["bridge"])
    K=kc+985*PERIOD
    assert K%2 and G*K%(256*13)==t%(256*13)
    assert S*pow(G*K,-1,256*13)%(256*13)==d%(256*13)
    rem=N0%K
    assert rem and ihash(rem)=="19c563677105e15097eeb07495ae54aeb1065f405fedb9ccca59cb9aa4a8c7b6"
    lo=K+(1<<5500)+1
    hi=K+(1<<7627)
    center=(lo+hi)//2
    radius=hi-center
    assert 20**5*(N0*radius**10)**2<lo**10
    swaps_cap=3*(N0**8*radius**20).bit_length()
    q=(2*H+K)//(2*K)
    assert (2*q-1)*hi<2*H<(2*q+1)*lo
    vlo,vhi=H-q*lo,H-q*hi
    assert vlo*vhi>0
    Jmin=(min(abs(vlo),abs(vhi))**2+1)//hi
    assert Jmin.bit_length()==37371
    sigma=26*(U-B)
    window=(real_clock(lo,sigma)[1],real_clock(hi,sigma)[0])
    assert bridge[0]<window[0]<window[1]<bridge[1]

    p,raw=certificate
    polys=[tuple(int(c,16) for c in row) for row in raw]
    small=[]
    for poly in polys:
        assert len(poly)==5 and any(poly)
        assert horner(poly,-center,N0)==0
        bnd=sum(abs(c)*radius**i for i,c in enumerate(poly))
        assert bnd<lo
        small.append(bnd)
    pp=[primitive(poly) for poly in polys]
    if p:
        assert p>1 and all(p%d for d in range(2,isqrt(p)+1))
        root_residues=[x for x in range(p) if all(horner(poly,x,p)==0 for poly in pp)]
        assert not root_residues
    else:
        root_residues=None
    if force_sturm or not p:
        rt,visits=all_integer_roots(pp[0],lo-center,hi-center)
        roots=tuple(r for r in rt if all(horner(poly,r)==0 for poly in pp[1:]))
        if p:
            assert not roots
        print("ANNULUS_STURM",visits,len(roots),flush=True)
    else:
        roots=()
    status=tuple((ihash(center+r),original_candidate(center+r,sigma,U,window)) for r in roots)
    table=tuple(tuple(c%p for c in poly) for poly in pp) if p else ()
    data=(tag,p,table,tuple(x.bit_length() for x in small),swaps_cap,
          Jmin.bit_length(),ihash(Jmin),len(roots),status,(window[1]-window[0]).bit_length(),
          ihash(window[0]),ihash(window[1]),ihash(center),ihash(radius))
    print("ANNULUS_CERTIFICATE",data,flush=True)
    if show_ledger:
        print("ANNULUS_LEDGER",json.dumps((list(map(hx,(K,lo,hi,center,radius,Jmin,*window))),
                    [list(map(hx,poly)) for poly in polys],list(map(hx,roots)),status)))
    return data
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
if "certificate" not in globals():
    raw_certificate=Path(__file__).with_name("annulus.json").read_bytes()
    assert sha256(raw_certificate).hexdigest()=="c18e0056e13e39ea123e95cdf166dc310ee2bf4ddaa236a48f649f85989428d2"
    certificate=json.loads(raw_certificate)
data=(control_sturm(),audit_next(case,certificate,records[0]))
digest=sha256(repr(data).encode()).hexdigest()
assert digest=="5e760d01744ca8bda3e2196609d5b7111d18b2e859d20fedf05b76c1ce01e47d"
print("ANNULUS_RECEIPT",digest)
