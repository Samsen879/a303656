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

pin = "76958abb0306e380992f18a69245893f4e376e1050a2f439d8bd6c23b5ee33a2"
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

def hx(n):
    return format(n,"x")

def sig(n):
    return sha256(hx(n).encode()).hexdigest()

def polyval(coeffs,x):
    out=0
    for y in reversed(coeffs):
        out=out*x+y
    return out

def real_clock(k,sigma):
    rp=G*k*k-13*N0
    rad=sigma*k*k-rp*rp
    assert rp>0 and rad>0
    z=isqrt(rad)//k
    return -z-((z*k)**2!=rad),-z

def geometry(K,X,target,bridge):
    a,b,d,t,U,tag=target
    s=26*(U-B)
    lower,upper=K,K+X
    L0,L1=real_clock(lower,s)[1],real_clock(upper,s)[0]
    assert 0<lower<upper and bridge[0]<L0<L1<bridge[1]
    q=(2*H+K)//(2*K)
    assert (2*q-1)*upper<2*H<(2*q+1)*lower
    residue=abs(H-q*K)-q*X
    assert residue>0
    j_lower=(residue*residue+1)//upper
    assert j_lower.bit_length()==37371
    return q,j_lower,L0,L1

def coefficient_product(K,X,n):
    L=K-X
    assert L>1
    return prod((L-1)//(n*X**i)+1 for i in range(n))

def largest_power_of_two(K,n):
    lo,hi=0,K.bit_length()-1
    while hi-lo>1:
        m=(lo+hi)//2
        ok=coefficient_product(K,1<<m,n)>N0
        if ok:
            lo=m
        else:
            hi=m
    assert coefficient_product(K,1<<lo,n)>N0
    assert coefficient_product(K,1<<hi,n)<=N0 and lo+1==hi
    return lo

def audit_factor(case,certificate,target):
    a,b,d,t,u,tag=target
    assert tag==1694572635
    k=int(case["k_hex"],16)
    assert sig(G*k)==case["source_t_sha"]
    assert sig(S%(G*k))==case["source_remainder_sha"]
    bridge=tuple(int(v,16) for v in case["bridge"])
    K=k+985*PERIOD
    assert K%2 and G*K%(256*13)==t%(256*13) and N0%K
    assert S*pow(G*K,-1,256*13)%(256*13)==d%(256*13)
    p,rows=certificate
    assert p==13 and len(rows)==1 and len(rows[0])==4
    P=tuple(int(x,16) for x in rows[0])
    assert P[-1]!=0 and polyval(P,-K)%N0==0
    X=1<<5500
    bound=sum(abs(c)*X**j for j,c in enumerate(P))
    assert bound<K-X
    content=gcd(*P)
    primitive=tuple(c//content for c in P)
    modpoly=tuple(c%p for c in primitive)
    values=tuple(polyval(modpoly,x)%p for x in range(p))
    assert all(values)
    q,j_lower,L0,L1=geometry(K,X,target,bridge)
    mx=largest_power_of_two(K,5)
    Y=1<<mx
    cardinal=coefficient_product(K,Y,5)
    ratio=cardinal//N0
    q2,j2,L2,L3=geometry(K,Y,target,bridge)
    assert q2==q and mx>5500 and L2==L0<L1<L3
    data=(tag,P[-1].bit_length(),tuple(c.bit_length() for c in P),bound.bit_length(),
          (K-X-bound).bit_length(),hash_num_piece(P),modpoly,values,X.bit_length(),
          (L1-L0).bit_length(),sig(L0),sig(L1),j_lower.bit_length(),sig(j_lower),
          mx,ratio,(L3-L2).bit_length(),sig(L2),sig(L3),sig(j2))
    print("LATTICE_DIVISOR",data)
    if show_ledger:
        print("LATTICE_LEDGER",json.dumps((hx(K),hx(q),hx(j_lower),hx(L0),hx(L1),
               hx(L2),hx(L3),hx(j2),hx(bound),[hx(c) for c in P])))
    return data

def hash_num_piece(coeffs):
    return sha256(":".join(map(hx,coeffs)).encode()).hexdigest()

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
    raw_cubic=Path(__file__).with_name("cubic.json").read_bytes()
    assert sha256(raw_cubic).hexdigest()=="ff268ef2d35ba029c862c817f8f3f12dbe223c1c83b8f763333fa9a37b17b5d5"
    certificate=json.loads(raw_cubic)
out=audit_factor(case,certificate,records[0])
digest=sha256(repr(out).encode()).hexdigest()
assert digest=="7022c3e335c5790703db2827eb13bfd2c40a346d42c666f30f78ac6a9c97e930"
print("LATTICE_RECEIPT",digest)
