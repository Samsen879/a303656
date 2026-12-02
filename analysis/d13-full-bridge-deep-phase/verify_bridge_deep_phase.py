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

pin = "c066b2e67e2459fd726b01fd9a5a82e39bf6fb8c435d6f24a6c03f9963d07db2"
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
N0=S//G
P=81*11*23*29*31
DEPTH=10000
Q=3**(2*DEPTH)
assert S%G==0 and N0%3 and A%G==0 and (52*A//G)%3==1

def div_up(a,b): return -((-a)//b)

def v3(a):
    e=0
    assert a
    while a%3==0:
        a//=3
        e+=1
    return e

def root3(a,n):
    assert a%3==1 and n>=1
    y,k=1,1
    while k<n:
        k=min(2*k,n)
        q=3**k
        y=(y+a*pow(y,-1,q))*pow(2,-1,q)%q
        assert (y*y-a)%q==0
    return y

def kfloor(L,s):
    r=s-L*L
    assert L<0 and r>0
    k=(isqrt(r)+isqrt(r+52*S))//(2*G)
    def compare(j):
        u=G*j*j-13*N0
        d=u*u-r*j*j
        return -1 if u<=0 else (d>0)-(d<0)
    if compare(k+1)<=0:
        k+=1
    assert compare(k)<=0 and compare(k+1)>0
    return k,k+(compare(k)<0)

def hx(n): return format(n,"x")

def ihash(n): return sha256(hx(n).encode()).hexdigest()

def readings(s,k):
    f=s*k*k-(G*k*k-13*N0)**2
    return f,f+52*A*k*k

def frame(case,target):
    a,b,d,t,U,tag=target
    assert tag==1694572635
    s=26*(U-B)
    old=int(case["k_hex"],16)
    assert ihash(G*old)==case["source_t_sha"]
    assert ihash(S%(G*old))==case["source_remainder_sha"]
    K=old+985*P
    assert K%2 and G*K%(256*13)==t%(256*13)
    assert S*pow(G*K,-1,256*13)%(256*13)==d%(256*13)
    assert ihash(N0%K)=="19c563677105e15097eeb07495ae54aeb1065f405fedb9ccca59cb9aa4a8c7b6"
    bl,bh=(int(x,16) for x in case["bridge"])
    assert bl<bh<0
    lo=kfloor(bl,s)[1]
    hi=kfloor(bh,s)[0]
    assert lo<K<K+(1<<7627)<hi
    assert G%Q==0 and 52*A%Q==0 and s%3==1
    rv=(13*N0)*pow(root3(s,2*DEPTH),-1,Q)%Q
    assert rv%3 and (s*rv*rv-(13*N0)**2)%Q==0
    residues=tuple(sorted((rv,Q-rv)))
    assert residues[0]!=residues[1] and K%Q not in residues
    dp=v3(readings(s,K)[0])
    assert dp==2
    lanes=[]
    for digit in residues:
        lower=lo+(digit-lo)%Q
        upper=hi-(hi-digit)%Q
        assert 0<lower<=upper and (upper-lower)%Q==0
        C=lower+Q*((upper-lower)//(2*Q))
        x,y=(lower-C)//Q,(upper-C)//Q
        rad=max(abs(x),abs(y))
        theta=C*pow(Q,-1,N0)%N0
        assert 128*N0*rad**6<lower**4
        lanes.append((digit,lower,upper,C,x,y,rad,theta))
    return U,tag,lo,hi,(bl,bh),K,dp,lanes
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


def minimum_depth(lo,hi):
    def works(r):
        T=div_up((hi-lo)//3**(2*r),2)
        return 128*N0*T**6<lo**4
    a,b=0,DEPTH
    assert not works(a) and works(b)
    while b-a>1:
        r=(a+b)//2
        if works(r): b=r
        else: a=r
    return b

def verify_lane(cert,lane,s,window,U):
    digit,lo,hi,C,a,b,T,theta=lane
    p,raw=cert
    pairs=[]
    for coeff in raw:
        pol=tuple(int(v,16) for v in coeff)
        assert len(pol)==4 and any(pol) and horner(pol,-theta,N0)==0
        norm=sum(abs(c)*T**i for i,c in enumerate(pol))
        assert norm<lo
        pairs.append((primitive(pol),norm))
    polys=[f for f,_ in pairs]
    if p:
        assert p>1 and all(p%i for i in range(2,isqrt(p)+1))
        assert not any(all(horner(f,x,p)==0 for f in polys) for x in range(p))
    if force_sturm or not p:
        roots,visits=all_integer_roots(polys[0],a,b)
        roots=tuple(x for x in roots if all(horner(f,x)==0 for f in polys[1:]))
        print("DEEP_STURM",digit%3,visits,len(roots))
        if p: assert not roots
    else:
        roots=()
    results=tuple((ihash(C+Q*x),original_candidate(C+Q*x,s,U,window)) for x in roots)
    assert not results
    data=(digit%3,ihash(digit),(b-a+1).bit_length(),T.bit_length(),p,
          tuple(tuple(x%p for x in row) for row in polys) if p else (),
          tuple(v.bit_length() for _,v in pairs),ihash(lo),ihash(hi),ihash(C),results)
    print("DEEP_LANE",data)
    if show_ledger:
        print("DEEP_LANE_LEDGER",json.dumps((list(map(hx,lane)),raw,list(map(hx,roots)),results)))
    return data

def check_square_pair(K,lo,hi,U,e,w):
    s=26*(U-B)
    modulus=3**(e+1)
    assert G*G%modulus==0
    val=(((13*N0)**2+3**e)*pow(s+26*S,-1,modulus))%modulus
    r=root3(val,e+1)
    if r%3!=K%3: r=modulus-r
    other=(256*13)*(11*23*29*31)
    period=modulus*other
    slot=r+modulus*((K-r)*pow(modulus,-1,other)%other)
    c=(lo+hi)//2
    k=slot+period*((c-slot+period//2)//period)
    assert lo<k<hi and abs(k-K)>(1<<7627)
    assert k%other==K%other and k%2
    f,g=readings(s,k)
    assert f%modulus==3**e and g%3**22611==w*G and (s*k*k-(13*N0)**2)%Q==0
    for p in (81,11,23,29,31):
        inv=pow(k,-2,p)
        sq={v*v%p for v in range(p)}
        assert f*inv%p in sq and g*inv%p in sq
    rr=N0%k
    assert rr
    data=(e,w,k%3,abs(k-K).bit_length(),ihash(k),ihash(rr))
    print("DEEP_SQUARE_CONTROL",data)
    if show_ledger: print("DEEP_CONTROL_LEDGER",json.dumps((e,w,*map(hx,(k,rr)))))
    return data

def audit(case,certificates,target):
    U,tag,lo,hi,window,K,dp,lanes=frame(case,target)
    assert len(certificates)==len(lanes)==2
    rmin=minimum_depth(lo,hi)
    tiles=div_up(hi-lo+1,(1<<7627)+1)
    data=(tag,DEPTH,(hi-lo+1).bit_length(),Q.bit_length(),rmin,tiles.bit_length(),
          dp,ihash(lo),ihash(hi),ihash(tiles))
    print("DEEP_BRIDGE",data)
    lc=tuple(verify_lane(cert,lane,26*(U-B),window,U) for cert,lane in zip(certificates,lanes))
    cc=(check_square_pair(K,lo,hi,U,22610,2),check_square_pair(K,lo,hi,U,22612,1))
    return data,lc,cc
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
    data=Path(__file__).with_name("bridge_case.json").read_bytes()
    assert sha256(data).hexdigest()=="a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"
    case=json.loads(data)
if "certificates" not in globals():
    raw=Path(__file__).with_name("deep.json").read_bytes()
    assert sha256(raw).hexdigest()=="ed05f57c0c4af9f6122b461fbeb69a38302a606af347665091ba6eae9a88671a"
    certificates=json.loads(raw)
out=(control_sturm(),audit(case,certificates,records[0]))
digest=sha256(repr(out).encode()).hexdigest()
assert digest=="c61502fd52942d7f3c9c73357e954caffbf6f816bfd259ca066800abce90fc98"
print("DEEP_RECEIPT",digest)
