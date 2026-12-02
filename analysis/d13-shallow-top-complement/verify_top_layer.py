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

pin = "e945a28b48d4d03b30ab639a7484b75581682cab548b3ad5d9142a5b65f1a804"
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






g=3**22610
G=g
N0=S//g
P=81*11*23*29*31
H=3**34884
X=3**23256
C2=(X+1)//2
D3=X*X-X+1
assert C2*D3==N0 and gcd(C2,D3)==1 and isqrt(X)**2==X
LANE_TERMS=64
STEP=864

def discr(x,q,j):
    return j*j+2*j*q*(2*x-1)-3*q*q

def z_band(x,q,J):
    assert q>0 and J>0
    D=discr(x,q,J)
    if D<0:
        return None
    r=isqrt(D)
    t=q*(2*x-1)+J
    lo,hi=ceil_div(t-r,2*q*q),(t+r)//(2*q*q)
    if hi<max(1,lo):
        return None
    lo=max(1,lo)
    def inner(z):
        v=x-q*z
        return v*v-v+1<=J*z
    assert inner(lo) and inner(hi) and not inner(lo-1) and not inner(hi+1)
    return lo,hi

def extract_z(x,q,j):
    D=discr(x,q,j)
    if D<0:
        return ()
    r=isqrt(D)
    if r*r!=D:
        return ()
    roots=set()
    t=q*(2*x-1)+j
    for numerator in (t-r,t+r):
        z,rem=divmod(numerator,2*q*q)
        if z>0 and not rem:
            v=x-q*z
            assert v*v-v+1==j*z and (x*x-x+1)%z==0
            roots.add(z)
    return tuple(sorted(roots))

def regression():
    num=0
    for x in range(2,30):
        n=x*x-x+1
        for z in range(1,x+1):
            if n%z: continue
            q=x//z
            v=x-q*z
            j,rem=divmod(v*v-v+1,z)
            assert not rem and j>=1
            assert z in extract_z(x,q,j)
            lo,hi=z_band(x,q,j)
            assert lo<=z<=hi
            num+=1
    return num

def native_candidate(z,c,U,Llow,Lhigh):
    h,rem=divmod(D3,z)
    assert not rem and C2%c==0
    k=c*h
    d=C2//c*z
    t=g*k
    assert d*t==S
    R=t-13*d
    s=26*(U-B)
    a0=s-R*R
    rp=g*c*D3-13*(C2//c)*z*z
    assert z*R==rp and z*z*a0==s*z*z-rp*rp
    if R<=0 or a0<=0:
        return "not_on_positive_R"
    l=isqrt(a0)
    m=isqrt(a0+52*A)
    if l*l!=a0 or m*m!=a0+52*A:
        return "joint_square_failure"
    L=-l
    if not Llow<=L<=Lhigh:
        return "outside_L_window"
    a,r=divmod(m-L,26)
    b,s=divmod(m+L,2)
    x,rx=divmod(3*L+2*R,26)
    y,ry=divmod(3*R-2*L,26)
    if r or s or rx or ry or min(a,b,d,t)<=0 or a*b!=A:
        return "wrong_native_axes"
    z0=(x,y)
    z1=add(z0,(3*a,-2*a))
    z2=add(z0,(2*d,3*d))
    z3=add(z1,(2*d,3*d))
    assert B<U<=V and (U%64,U%3)==(27,2) and B+2*N(z0)==U
    assert (2*N(z1),2*N(z2),2*N(z3))==(U-C,U+C,U+B)
    gm,gp=mul2(z0,z3),mul2(z1,z2)
    assert (N(gm),N(gp))==(U*U-B*B,U*U-C*C) and sub(gp,gm)==(24*a*d,10*a*d)
    return "native"

def projected_L(k,sigma):
    num=G*k*k-13*N0
    r=sigma*k*k-num*num
    assert num>0 and r>0
    z=isqrt(r)//k
    return -z-(z*z*k*k!=r),-z

def audit_top(case,ref,target):
    a,b,d,t,U,tag=target
    K,lo,hi,sigma=source_data(case,target)
    ctl=int(ref["rk"],16)
    assert ihash(ctl)=="4d217568f93bf55921c0515d937ce2865d5b055caac702de11eb45ea5b1a0fbb"
    assert ihash(N0%ctl)=="3dc40b9585e8e83a17c4f800b8791395be4385f65ff1a165b987203d531230a2"
    assert lo<ctl<hi and ctl%96==1 and reading(sigma,ctl)[0]%27==9
    assert K%96==73 and lo<K<K+(1<<7627)<hi
    assert v3(reading(sigma,K)[0])==2

    # The two allowed low residues mod 864 and the first cutoff above 289.
    low_options=tuple(x for x in range(1,864) if x%96 in (1,17)
                      and (sigma*x*x-(13*N0)**2)%27==9)
    assert low_options==(289,305)
    cutoff=min(low_options)+864
    assert cutoff==1153 and max(low_options)+864>cutoff
    assert tuple(x for x in low_options if C2%x==0)==(289,)
    c=289
    assert gcd(ctl,C2)==c
    min_h=ceil_div(lo,c)
    max_h=hi//c
    assert min_h>isqrt(D3) and max_h<D3
    Bstar=gcd(d,D3)
    assert gcd(ctl,D3)==Bstar and gcd(Bstar,D3//Bstar)==1
    outside=ceil_div(min_h,Bstar)
    assert outside>Bstar
    # Keep the q coordinate tied to the literal shallow-support control.
    qflat=X*ctl//(c*D3)
    # Top-order divisors are 1 mod 864. A square q divisible by 864
    # therefore forces the normalized quotient j into the 1 mod 864 lane.
    q=(72*(isqrt(qflat)//72))**2
    assert 0<q<=qflat and q%STEP==0 and D3%STEP==1
    Jlimit=1+(LANE_TERMS-1)*STEP
    zl,zh=z_band(X,q,Jlimit)
    kl,kh=ceil_div(c*D3,zh),c*D3//zl
    bl,bh=(int(z,16) for z in case["bridge"])
    Llow,Lhigh=projected_L(kl,sigma)[1],projected_L(kh,sigma)[0]
    assert lo<kl<kh<hi and bl<Llow<Lhigh<bh
    assert kl>K+(1<<7627) and zh*zh<D3
    assert 4*q*q<4*isqrt(X)*isqrt(q)-1
    center=(kl+kh)//2
    qold=(2*H+center)//(2*center)
    assert (2*qold-1)*kh<2*H<(2*qold+1)*kl
    first,last=H-qold*kl,H-qold*kh
    assert first*last>0
    oldj=(min(abs(first),abs(last))**2+1)//kh
    assert oldj>64
    counts={}
    cert=[]
    for j in range(1,Jlimit+1,STEP):
        dj=discr(X,q,j)
        v=isqrt(j)
        if v*v==j:
            lead=2*isqrt(X)*isqrt(q)*v
            assert (lead-1)**2<dj<lead**2
            status="square-leading-gap"
        else:
            r=isqrt(dj)
            if r*r!=dj:
                status="nonsquare"
            else:
                roots=extract_z(X,q,j)
                native=[native_candidate(z,c,U,Llow,Lhigh) for z in roots
                        if zl<=z<=zh and z%864==1]
                assert "native" not in native
                status="no_native_root"
        counts[status]=counts.get(status,0)+1
        cert.append((j,status,ihash(dj)))
    data=(tag,cutoff,c,lo.bit_length(),min_h.bit_length(),Bstar.bit_length(),outside.bit_length(),
          q.bit_length(),qflat==q,Jlimit,oldj.bit_length(),(zh-zl).bit_length(),(kh-kl).bit_length(),
          (Lhigh-Llow).bit_length(),ihash(q),ihash(zl),ihash(zh),
          ihash(kl),ihash(kh),ihash(Llow),ihash(Lhigh),
          tuple(sorted(counts.items())),sha256(repr(cert).encode()).hexdigest())
    assert sum(counts.values())==LANE_TERMS
    print("TOP_LAYER",data)
    if show_ledger:
        print("TOP_LEDGER",json.dumps((list(map(hx,(ctl,q,zl,zh,kl,kh,Llow,Lhigh))),cert)))
    return data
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


def ceil_div(x,y): return -((-x)//y)

def v3(n):
    e=0
    assert n
    while n%3==0:
        n//=3
        e+=1
    return e

def reading(s,k):
    F=s*k*k-(G*k*k-13*N0)**2
    return F,F+52*A*k*k

def crt(x,m,y,n):
    assert gcd(m,n)==1
    return x+m*((y-x)*pow(m,-1,n)%n),m*n

def source_data(case,target):
    a,b,d,t,U,tag=target
    assert tag==1694572635
    sigma=26*(U-B)
    base=int(case["k_hex"],16)
    K=base+985*P
    assert sha256(hx(G*base).encode()).hexdigest()==case["source_t_sha"]
    assert sha256(hx(S%(G*base)).encode()).hexdigest()==case["source_remainder_sha"]
    assert K%2 and G*K%(256*13)==t%(256*13) and N0%K
    assert sha256(hx(N0%K).encode()).hexdigest()=="19c563677105e15097eeb07495ae54aeb1065f405fedb9ccca59cb9aa4a8c7b6"
    le,ri=(int(x,16) for x in case["bridge"])
    lo=kfloor(le,sigma)[1]
    hi=kfloor(ri,sigma)[0]
    assert lo<K<K+2**7627<hi
    assert reading(sigma,K)[0]%27==9
    assert reading(sigma,K)[1]%27==9
    assert K%96==73 and K%27==19
    assert tuple(x for x in range(27) if (sigma*x*x-(13*N0)**2)%27==9)==(8,19)
    return K,lo,hi,sigma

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
    raw=Path(__file__).with_name("bridge_case.json").read_bytes()
    assert sha256(raw).hexdigest()=="a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"
    case=json.loads(raw)
if "reference" not in globals():
    raw=Path(__file__).with_name("shallow_case.json").read_bytes()
    assert sha256(raw).hexdigest()=="97a1a3291a8654d040e9718834e568912f3827c97cd428b5e2cc7861d343110c"
    reference=json.loads(raw)
out=(regression(),audit_top(case,reference,records[0]))
digest=sha256(repr(out).encode()).hexdigest()
assert digest=="78f06560706006304ad694f5423e852ff326e369e64c600c12fc17f1ff0c5036"
print("TOP_RECEIPT",digest)
