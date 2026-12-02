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

pin = "8bcf4cb647329f2cadfa266b4a67be93f4b553b88bc7ae519f5e4c7897959e28"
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

def audit(case,target):
    a,b,d,t,U,tag=target
    K,lo,hi,sigma=source_data(case,target)
    H=[(3**(8*17*19*3**i)+1)//2 for i in range(4)]
    assert H[-1]==N0
    layer=[H[0]]
    for h,l in zip(H[1:],H):
        q,r=divmod(h,l)
        assert not r and gcd(q,l)==1
        layer.append(q)
    assert prod(layer)==N0
    C2,D3=H[2],layer[3]
    min_high=ceil_div(lo,C2)
    alpha=K%27
    u=17**2
    assert u%27==alpha and C2%u==0 and N0%17**3==u
    u3=gcd(d,D3)
    assert u3>=min_high and u3%864==1 and gcd(u3,N0//u3)==1
    assert gcd(u,u3)==1
    D=u*u3
    n0=N0//D
    assert N0%D==0 and gcd(D,n0)==1
    assert N0%96==17 and D%96==1 and G%32==9
    assert sigma%32==20 and 52*A%32==0
    R0=t-13*d
    L0=b-13*a
    M0=b+13*a
    assert R0%13 and gcd(L0*M0,u3)==1 and t%u3
    assert gcd(t,u3)==1 and d%u3==0
    # The minus-13 d residue makes R agree with the actual R0 on the block.
    dB=-t*pow(13,-1,u3)%u3
    assert gcd(dB,u3)==1
    sr17={x*x%17 for x in range(1,17)}
    d17=next(x for x in range(1,17) if (sigma-169*x*x)%17 in sr17
                     and (sigma+52*A-169*x*x)%17 in sr17)
    assert all(N0%p for p in (11,23,29,31,13))
    r,mod=crt(alpha,27,1,32)
    extra=13*11*23*29*31
    r,mod=crt(r,mod,K%extra,extra)
    assert gcd(D,mod)==1
    j0=r*pow(D,-1,mod)%mod
    j0,mod=crt(j0,mod,n0*pow(dB,-1,u3)%u3,u3)
    j0,mod=crt(j0,mod,n0*pow(d17,-1,17)%17,17)
    assert gcd(n0,mod)==1
    jlo=ceil_div(lo,D)
    jhi=hi//D
    v,w=ceil_div(jlo-j0,mod),(jhi-j0)//mod
    W=w-v+1
    assert W>0
    mid=(v+w)//2
    options=(mid+i*s for i in range(17) for s in (1,-1) if v<=mid+i*s<=w)
    hit=next(c for c in options if gcd(j0+mod*c,n0)==1)
    j=j0+mod*hit
    k=D*j
    assert abs(k-K)>1<<7627 and lo<=k<=hi and k%96==1 and k%27==alpha
    assert gcd(k,N0)==D and gcd(k,C2)==u and gcd(k,D3)==u3 and N0%k
    assert k//u3>u
    F,U1=reading(sigma,k)
    assert F%27==U1%27==9
    assert v3(F)==v3(U1)==2
    t1=G*k
    delta17=n0*pow(j,-1,17)%17
    assert delta17==d17 and t1%17==0
    deltaB=n0*pow(j,-1,u3)%u3
    assert deltaB==dB and (t1-13*deltaB-R0)%u3==0
    for p in (81,11,23,29,31,13):
        d1=N0*pow(k,-1,p)%p
        rr=(t1-13*d1)%p
        sq={x*x%p for x in range(p)}
        assert (sigma-rr*rr)%p in sq and (sigma+52*A-rr*rr)%p in sq
        if p==13:
            assert rr==R0%13
    dyad=G*k-13*N0*pow(k,-1,32)
    assert dyad%32==12
    assert (sigma-dyad*dyad)%32==4 and (sigma+52*A-dyad*dyad)%32==4
    assert (3*L0+2*R0)%13==0 and L0%13 and M0%13==L0%13
    assert G*k*k-13*N0>0 and F>0
    # A robust lower bound after even imposing gcd(j,Nstar)=1.
    power=1
    tot=1
    omega=0
    while power*(16*(omega+1)+1)<=n0:
        omega+=1
        power*=16*omega+1
        tot*=16*omega
    assert 2*tot>power and n0<power*(16*(omega+1)+1)
    lower=W//2-2**omega
    assert lower>0
    period=D*mod
    target_width=(1<<7627)+1
    tiling=ceil_div(lower,target_width)
    refinements,parts=0,1
    while ceil_div(W,parts)>target_width:
        refinements+=1
        parts*=3
    assert refinements and ceil_div(W,parts//3)>target_width
    per_lane=(W//parts)//2-2**omega
    assert per_lane>0 and v3(period)==3
    info=(tag,K%96,alpha,k%96,v3(F),len(layer),(C2.bit_length(),D3.bit_length(),
       min_high.bit_length(),u3.bit_length()),d17,ihash(u3),D.bit_length(),D%864,
       period.bit_length(),W.bit_length(),omega,lower.bit_length(),tiling.bit_length(),
       abs(k-K).bit_length(),ihash(k),ihash(N0%k),ihash(W),ihash(lower),
       refinements,parts.bit_length(),per_lane.bit_length(),ihash(per_lane))
    print("SHALLOW",info)
    if show_ledger:
        print("SHALLOW_LEDGER",json.dumps(list(map(hx,(K,lo,hi,C2,D3,min_high,u,u3,D,j0,mod,v,w,k,N0%k,W,lower,parts,per_lane)))))
    return info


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

if "case" not in globals():
    raw_case=Path(__file__).with_name("bridge_case.json").read_bytes()
    assert sha256(raw_case).hexdigest()=="a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"
    case=json.loads(raw_case)
summ=audit(case,records[0])
digest=sha256(repr(summ).encode()).hexdigest()
assert digest=="135a105b4743b59717ea87a84adcfc8911ed7490af86cd9d8934f38481b85ece"
print("SHALLOW_RECEIPT",digest)
