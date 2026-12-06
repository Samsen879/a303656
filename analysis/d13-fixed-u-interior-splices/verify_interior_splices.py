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

pin = "7158a5274d530e5a0582303ecfcc20ea840c247036c2e5546e631509b2abca7b"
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
PALETTE=(3,5,7,11,13,17,19,23,29,31)

def ceil_div(a,b):
    return -((-a)//b)

def root_bounds(n):
    x=isqrt(n)
    return x,x+(x*x!=n)

def factor_enclosure(sigma,lower,upper,sign):
    def at(l):
        rlo,rhi=root_bounds(sigma-l*l)
        if sign<0:
            rlo,rhi=-rhi,-rlo
        mlo,mhi=root_bounds(l*l+52*A)
        nlo,nhi=root_bounds(sigma-l*l+52*S)
        return ((mlo-l,mhi-l,26),(mlo+l,mhi+l,2),
                (nlo-rhi,nhi-rlo,26),(nlo+rlo,nhi+rhi,2))
    bounds=[]
    for x,y in zip(at(lower),at(upper)):
        assert x[2]==y[2]
        bounds.append((ceil_div(min(x[0],y[0]),x[2]),max(x[1],y[1])//x[2]))
    return bounds

def grids(sigma):
    roots=[r for r in range(9) if r%3 and r*r%9==sigma%9]
    assert len(roots)==2
    return tuple(tuple(sorted({c*pow(r,-1,9)%9 for r in roots}))
                 for c in (A//G,-13*A//G,S//G,-13*S//G))

def exact_interior(i,x,sigma,lower,upper,sign):
    if i<2:
        num=(A-13*x*x) if i==0 else (x*x-13*A)
        return lower*x<=num<=upper*x
    num=(S-13*x*x) if i==2 else (x*x-13*S)
    return num*sign>0 and (sigma-lower*lower)*x*x<=num*num<=(sigma-upper*upper)*x*x

def decode(i,x,u,l,h,sign):
    if i<2:
        y,rr=divmod(A,x)
        if rr:
            return ("nondivisor",)
        a,b=(x,y) if i==0 else (y,x)
        L=b-13*a
        r2=26*(u-B)-L*L
        rt=isqrt(r2)
        if rt*rt!=r2:
            v=vp(r2,3)
            obs=next(((p,r2%p) for p in PALETTE
                      if pow(r2%p,(p-1)//2,p)==p-1),None)
            return "R_nonsquare",v,(r2//3**v)%3,obs
        R=sign*rt
        n,nn=root_bounds(R*R+52*S)
        if n!=nn or (n-R)%26 or (n+R)%2:
            return ("plus_not_integral",)
        d,t=(n-R)//26,(n+R)//2
    else:
        y,rr=divmod(S,x)
        if rr:
            return ("nondivisor",)
        d,t=(x,y) if i==2 else (y,x)
        R=t-13*d
        l2=26*(u-B)-R*R
        rt=isqrt(l2)
        if rt*rt!=l2:
            v=vp(l2,3)
            obs=next(((p,l2%p) for p in PALETTE
                      if pow(l2%p,(p-1)//2,p)==p-1),None)
            return "L_nonsquare",v,(l2//3**v)%3,obs
        L=-rt
        m,mm=root_bounds(L*L+52*A)
        if m!=mm or (m-L)%26 or (m+L)%2:
            return ("minus_not_integral",)
        a,b=(m-L)//26,(m+L)//2
    assert l<=L<=h and R*sign>0 and a*b==A and d*t==S
    x1,y1=(3*L+2*R),(3*R-2*L)
    if x1%26 or y1%26:
        return ("wrong_native_direction",)
    z=(x1//26,y1//26)
    assert u==B+2*N(z)
    return "native",a,b,d,t

def scan_arc(sigma,lower,upper,sign):
    options=[]
    for i,((lo,hi),residues) in enumerate(zip(factor_enclosure(sigma,lower,upper,sign),grids(sigma))):
        assert lo>0
        for residue in residues:
            kmin,kmax=ceil_div(lo,G),hi//G
            first=kmin+(residue-kmin)%9
            for k in range(first,kmax+1,9):
                x=G*k
                if exact_interior(i,x,sigma,lower,upper,sign):
                    options.append((i,x))
    return sorted(options)

def digest_rows(rows):
    return sha256(repr(rows).encode()).hexdigest()

def verify_splice(receiver,donor,num,den,width):
    a,b,d,t,u,tag=receiver
    a0,b0,d0,t0,u0,tag0=donor
    assert gcd(num,den)==1 and a0%den==0 and b0%num==0
    ca,cb=a0//den*num,b0//num*den
    assert ca*cb==A
    L=cb-13*ca
    R0=t-13*d
    L0=b-13*a
    sigma=26*(u-B)
    lower,upper=L-width,L+width
    assert lower<upper<0 and lower*lower<sigma
    left,right=upper*upper,lower*lower
    cuts=(0,sigma,L0*L0,R0*R0,R0*R0+52*C)
    for cut in cuts:
        assert 100*(left-cut)>sigma or 100*(cut-right)>sigma
    assert vp(ca,3)+vp(cb,3)==22610
    key=(0,ca) if ca%G==0 else (1,cb)
    counts=[]
    ledger=[]
    for sign in (-1,1):
        options=scan_arc(sigma,lower,upper,sign)
        assert key in options
        items=[(AXES[i],format(z,"x"),decode(i,z,u,lower,upper,sign)) for i,z in options]
        assert all(result[0]!="native" for _,_,result in items)
        center=decode(*key,u,lower,upper,sign)
        assert center[0]=="R_nonsquare"
        count=tuple(sum(i==j for i,_ in options) for j in range(4))
        counts.append((sign,count,center,tuple(sorted(set(result[0] for _,_,result in items)))))
        ledger.append((sign,items))
    info=(tag,tag0,(num,den),1000000*left//sigma,1000000*right//sigma,
          grids(sigma),counts,sha256((":".join(format(z,"x") for z in (lower,upper))).encode()).hexdigest(),
          digest_rows(ledger))
    print("SPLICE_INTERVAL",info,flush=True)
    if show_ledger:
        print("SPLICE_LEDGER",json.dumps((tag,format(lower,"x"),format(upper,"x"),ledger)))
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
assert [r[-1] for r in records]==[1694572635,337744603]
result=[verify_splice(a,b,n,d,9*G) for (a,b),(n,d) in zip(zip(records,records[::-1]),((3673,3877),(7753,8209)))]
assert digest_rows(result)=="804e9c609f840de69c903ee09bef6bc241e81864c8510072ed19fa7582145d7e"
print("SPLICE_RECEIPT",digest_rows(result))
