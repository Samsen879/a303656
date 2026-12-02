#!/usr/bin/env python3
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys

pin = "3eb143f33ea11e3b15cf0fc358e10247618df886e4b1bda0b61935f3a2b5c7d7"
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


KNOWN = (5,17,53,5501,956353,5301533)

def c(z):
    return z[0],-z[1]

def gaussian_power(z,n):
    out=(1,0)
    for _ in range(n):
        out=mul(out,z)
    return out

def gaussian(p):
    for x in range(1,isqrt(p)+1):
        y=isqrt(p-x*x)
        if y and x*x+y*y==p:
            return x,y
    raise ValueError(p)

def mod(z,q):
    return z[0]%q,z[1]%q

def inverse(z,q):
    return mod(tuple(a*pow(N(z),-1,q) for a in c(z)),q)

def split_root(p,h,root,target):
    modulus=p
    assert (root*root-target)%modulus==0 and root%p
    for _ in range(1,h):
        root+=modulus*((target-root*root)//modulus*pow(2*root,-1,p)%p)
        modulus*=p
    assert (root*root-target)%modulus==0
    return root

def ev(z,p,h,root):
    return vp((z[0]+z[1]*root)%p**h or p**h,p)

def native_at(zlo,zhi,modulus,nlo,nhi):
    l,r=zlo
    m,n=zhi
    assert (N(zlo)-52*nlo)%modulus==0
    assert (N(zhi)-52*nhi)%modulus==0
    assert (m*m-l*l-52*A)%modulus==0
    assert (n*n-r*r-52*S)%modulus==0
    if modulus%13:
        assert (m-l)*(m+l)*pow(52,-1,modulus)%modulus==A%modulus
        assert (n-r)*(n+r)*pow(52,-1,modulus)%modulus==S%modulus

def orientations(w,p,h):
    x,y=gaussian(p)
    root=split_root(p,h,-x*pow(y,-1,p)%p,-1)
    return ev(w,p,h,root),ev(w,p,h,-root)

def known_prime_control(p,side,exponent,old,norms):
    h=exponent+3
    m=p**h
    T=(6,4)
    TT=inverse(T,m)
    old=tuple(mod(mul(T,w),m) for w in old)
    possibilities=[old,(c(old[0]),c(old[1]))]
    if p==17:
        rr=2 if side==1 else 1
        v=split_root(17,h,4*rr%17,52*norms[side]-rr**2)
        w=(rr,v)
        sq=(rr**2+52*A if side==0 else rr**2-52*A)
        q0=next(x for x in range(1,17) if (x*x-sq)%17==0)
        q1=next(x for x in range(1,17) if (x*x-52*norms[1-side]+sq)%17==0)
        other=(split_root(17,h,q0,sq),split_root(17,h,q1,52*norms[1-side]-sq))
        extremes=(w,other) if side==0 else (other,w)
        possibilities += [extremes,(c(extremes[0]),c(extremes[1]))]
    witnessed=set()
    for lo,hi in possibilities:
        native_at(lo,hi,m,*norms)
        pair=(lo,hi)
        zz=mod(mul(TT,pair[side]),m)
        assert orientations(mod(mul(TT,pair[1-side]),m),p,h)==(0,0)
        witnessed.add(orientations(zz,p,h))
    assert witnessed=={(j,exponent-j) for j in range(exponent+1)}
    return tuple(sorted(witnessed))

def local_graph(old,norms,k):
    q=13**k
    i=split_root(13,k,5,-1)
    iv=pow(2*i,-1,q)
    half=pow(2,-1,q)
    units=[]
    buckets={}
    for t in range(1,q):
        if t%13:
            ti=pow(t,-1,q)
            z=((t+ti)*half%q,(t-ti)*iv%q)
            assert N(z)%q==1
            units.append(z)
            buckets.setdefault(mod(z,13),[]).append(z)
    low,up=(mod(mul((6,4),w),q) for w in old)
    target=52*(A%q)
    graph=[]
    for lam in units:
        scratch=mod(mul(lam,low),q)
        valid=[]
        for rho in buckets[mod(lam,13)]:
            uh=mod(mul(rho,up),q)
            if (uh[0]**2-scratch[0]**2-target)%q==0:
                native_at(scratch,uh,q,*norms)
                valid.append(rho)
        assert len(valid)==1
        graph.append((lam,valid[0]))
    assert len(graph)==12*13**(k-1)
    return graph

def dot(x,y):
    return x[0]*y[0]+x[1]*y[1]

def tangent_min(z,q):
    if z[0]%13==0:
        z=z[::-1]
    r=-z[1]*pow(z[0],-1,q)%q
    if r%2==0:
        r+=q
    v,w=(r,1),(2*q,0)
    # Gauss reduction in dimension two.
    while True:
        if N(w)<N(v):
            v,w=w,v
        b=dot(v,w)
        if abs(2*b)<=N(v):
            return N(v)
        shift=(2*b+N(v))//(2*N(v))
        w=sub(w,(shift*v[0],shift*v[1]))

def ceil_root6(x):
    w=1<<((x.bit_length()+5)//6)
    while True:
        new=(5*w+x//w**5)//6
        if new>=w:
            assert w**6<=x<(w+1)**6
            return w+(w**6<x)
        w=new

def ceil_root2(x):
    w=isqrt(x)
    return w+(w*w<x)

def floor_log10(x):
    a,b=0,x.bit_length()
    while b-a>1:
        m=(a+b)//2
        if x>=10**m:
            a=m
        else:
            b=m
    return a

def audit(old,tag):
    norms=tuple(map(N,old))
    alloc=[]
    branches=[]
    powers=[]
    c13=[vp(n,13) for n in norms]
    c2=[vp(n,2) for n in norms]
    core=[divg(w,gaussian_power(PI,e)) for w,e in zip(old,c13)]
    assert all(x is not None for x in core)
    fixed=[gaussian_power((1,1),e) for e in c2]
    for p in KNOWN:
        assert all(p%d for d in range(2,isqrt(p)+1))
        e=[vp(n,p) for n in norms]
        side=int(bool(e[1]))
        assert sum(e)==(2 if p==17 else 1) and e[1-side]==0
        branches.append((p,side,e[side],known_prime_control(p,side,e[side],old,norms)))
        g=gaussian(p)
        alloc.append(tuple((side,mul(gaussian_power(g,j),gaussian_power(c(g),e[side]-j)))
                           for j in range(e[side]+1)))
    stock=[]
    for choice in product(*alloc):
        factors=fixed[:]
        for idx,g in choice:
            factors[idx]=mul(factors[idx],g)
        stock.append((factors[0],factors[1]))
    assert len(stock)==len(set(stock))==96
    actual=[i for i,pair in enumerate(stock) if all(divg(w,g) is not None for w,g in zip(core,pair))]
    assert len(actual)==1
    inventory=tuple(N(g)*13**e for g,e in zip(stock[0],c13))
    assert all(tuple(N(g)*13**e for g,e in zip(pair,c13))==inventory for pair in stock)
    assert all(n%p==0 for n,p in zip(norms,inventory))
    ns=tuple(n//p for n,p in zip(norms,inventory))
    assert all(n%2 and n%13 for n in ns)
    proj=tuple(isqrt(n//2) for n in ns)
    sz=tuple(ceil_root6(32*n) for n in ns)
    ratio=min(w//h for w,h in zip(proj,sz))
    lo,hi=0,ratio.bit_length()
    while hi-lo>1:
        k=(lo+hi)//2
        if 13**k<=ratio:
            lo=k
        else:
            hi=k
    kcap=lo+1
    print("BLOCK_STOCK",tag,[(p,side,e) for p,side,e,_ in branches],inventory,
          "actual_mask",actual[0],"full_circle_cap_16_depth",kcap)
    records=[]
    for k in (1,2):
        q=13**k
        graph=local_graph(old,norms,k)
        capmin=tuple(16*(w//(q*h)+1) for w,h in zip(proj,sz))
        cap=min(capmin)
        coeffs=[[],[]]
        checked=0
        for factors in stock:
            adjusted=[mod(mul(w,inverse(g,q)),q) for w,g in zip(core,factors)]
            for roots in graph:
                for j,(w,z) in enumerate(zip(adjusted,roots)):
                    residue=mod(mul(w,z),q)
                    assert N(residue)%q==ns[j]%q
                    cnt=tangent_min(residue,q)
                    if checked==0:
                        bound=isqrt(cnt)
                        brute=min(x*x+y*y for x in range(-bound,bound+1)
                                  for y in range(-bound,bound+1)
                                  if (x or y) and (x-y)%2==0 and dot((x,y),residue)%q==0)
                        assert cnt==brute
                    coeffs[j].append(cnt)
                checked+=1
        assert checked==96*12*13**(k-1)
        assert all(8*(proj[j]//(q*ceil_root2((max(coeffs[j])+1)//2))+1)>=cap for j in range(2))
        info=(q,checked,tuple((min(v),max(v)) for v in coeffs),
              floor_log10(cap)+1,cap.bit_length(),
              sha256(format(cap,"x").encode()).hexdigest(),
              sha256(repr(tuple(tuple(v) for v in coeffs)).encode()).hexdigest())
        print("BLOCK_CAP",tag,info,flush=True)
        records.append(info)
    return tag,inventory,actual[0],kcap,tuple(branches),tuple(records)

# A small exact three-point control for the tangent determinant.
eta=(200,-13)
toy=[mul((4,1),mul(gaussian_power(eta,2-i),gaussian_power(c(eta),i))) for i in range(3)]
assert len(set(map(N,toy)))==1 and len({mod(w,13) for w in toy})==1
assert all(0<y<x for x,y in toy)
n=N(toy[0])
ds=[sub(w,toy[0]) for w in toy[1:]]
det=abs(ds[0][0]*ds[1][1]-ds[0][1]*ds[1][0])
h=max(y for x,y in toy)-min(y for x,y in toy)
assert det and det%(2*13**3)==0 and h**6>=32*n*13**6
print("BLOCK_GEOMETRY_CONTROL",toy,det,h)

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
    records.append(audit((z0,z3),tag))
assert [r[0] for r in records]==[1694572635,337744603]
assert sha256(repr(records).encode()).hexdigest()=="b81d689167421e8ffec6c0e6e56910c34ab63ea9a24a8b5d0e961c7c9488f931"
print("BLOCK_RECEIPT",sha256(repr(records).encode()).hexdigest())
