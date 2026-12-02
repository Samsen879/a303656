#!/usr/bin/env python3
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys

pin = "3853ed7c97f6faf9e8b26a890c4f06795d4cd9d60886ddb5ec03de7f217bf508"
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


def floor_nth(n,k):
    x=1<<((n.bit_length()+k-1)//k)
    while True:
        y=((k-1)*x+n//x**(k-1))//k
        if y>=x:
            assert x**k<=n<(x+1)**k
            return x
        x=y

def decimal_digits(x):
    lo,hi=0,x.bit_length()
    while hi-lo>1:
        m=(lo+hi)//2
        if 10**m<=x:
            lo=m
        else:
            hi=m
    return lo+1

PERMS=tuple((v, (-1)**sum(v[i]>v[j] for j in range(5) for i in range(j)))
            for v in permutations(range(5)))

def det(rows):
    return sum(sign*prod(row[j] for row,j in zip(rows,v))
               for v,sign in PERMS)


PHASE_M=22610

def v3(x):
    assert x
    lo,hi=0,x.bit_length()
    while hi-lo>1:
        mid=(lo+hi)//2
        if x%3**mid:
            hi=mid
        else:
            lo=mid
    return lo

def root_near_one(x,depth,lower_order):
    q=3**depth
    inv2=pow(2,-1,q)
    assert x%3**lower_order==0
    value,power,cat=1,1,1
    for j in range(1,(depth-1)//lower_order+1):
        power=power*x%q
        value=(value+(-1)**(j-1)*cat*pow(inv2,2*j-1,q)*power)%q
        cat=cat*2*(2*j-1)//(j+1)
    assert value%3==1 and (value*value-1-x)%q==0
    return value

def local_unbalanced(sigma,alpha,beta,r,which):
    m=PHASE_M
    v=2*m+6*r+4
    q=3**(v+1)
    k=3**r
    shift,other=(alpha,beta) if which==0 else (beta,alpha)
    unit_constants=(sigma,sigma+shift)
    invs=[pow(z,-1,q) for z in unit_constants]
    assert other%3**m==0 and v3(other)==m
    eps=other//(k*k)
    rows=[]
    for y in (1,4,2,5,8):
        ys=k*k*y*y
        rs=[root_near_one(-ys*z%q,v+1,2*r) for z in invs]
        n=k*y*root_near_one(eps*pow(y*y,-1,q)%q,v+1,m-2*r)%q
        assert (n*n-ys-other)%q==0
        assert all((a*b*b-a+ys)%q==0 for a,b in zip(unit_constants,rs))
        rows.append((1,*rs,k*y,n))
    residue=det(rows)%q
    assert residue in (3**v,2*3**v)
    return residue//3**v

def small_lift_3(target,precision,sign):
    q=3
    s=1
    assert target%3==1
    for _ in range(1,precision):
        assert (target-s*s)%q==0
        s+=q*((target-s*s)//q*pow(2*s,-1,3)%3)
        q*=3
    assert (target-s*s)%q==0
    return sign*s%q

def local_balanced(alpha,beta,which):
    # The two Newton divided differences in the unit-root shifts are
    # t/2 and -t^2/8 mod 3^9, since those shifts have order PHASE_M.
    depth=9
    q=3**depth
    c0=(-beta if which==0 else alpha)//3**PHASE_M
    rows=[]
    for z,sgn in ((0,1),(1,1),(2,1),(4,1),(0,-1)):
        t=c0+9*z*z
        y=small_lift_3(t,depth,sgn)
        rows.append((1,t*pow(2,-1,q)%q,-t*t*pow(8,-1,q)%q,y,3*z))
    residue=det(rows)%q
    assert residue in (3**8,2*3**8)
    return residue//3**8

def phase_e(r):
    m=PHASE_M
    assert 1<=r<=m//2
    return 2*m+6*r+(8 if 2*r==m else 4)

def height_gap(sigma,e13,e3):
    rhs=13**e13*3**e3*sigma**3
    h=floor_nth(rhs//5,10)+1
    assert 5*(h-1)**10<=rhs<5*h**10
    return h

def audit_phase(a,b,d,t,z0,z3,U,tag):
    m=PHASE_M
    p=13
    e13=7+sum(vp(U-e,p) for e in (B,-B,C,-C))
    alpha,beta=52*A,52*S
    sigma=26*(U-B)
    assert v3(alpha)==v3(beta)==m and sigma%3==1
    assert (alpha//3**m%3,beta//3**m%3)==(1,2)
    assert sigma==52*N(z0) and 0<sigma<min(alpha,beta)
    L,R=b-13*a,t-13*d
    M,N_=b+13*a,t+13*d
    assert mul((6,4),z0)==(L,R) and mul((6,4),z3)==(M,N_)
    assert (M*M-L*L,N_*N_-R*R)==(alpha,beta)
    assert bool(L%3)!=bool(R%3)
    v=tuple(v3(z) for z in (a,b,d,t))
    assert v[0]+v[1]==m==v[2]+v[3]
    side=int(not L%3)
    r=min(v[2:]) if side==0 else min(v[:2])
    assert 1<=r<m//2
    assert (v3(R),v3(N_))==(r,r) if side==0 else (v3(L),v3(M))==(r,r)
    controls=tuple(local_unbalanced(sigma,alpha,beta,r,j) for j in (0,1))
    balanced=tuple(local_balanced(alpha,beta,j) for j in (0,1))
    old_h=height_gap(sigma,e13,0)
    h=height_gap(sigma,e13,phase_e(r))
    W=isqrt(sigma//2)
    old_cap=32*(W//old_h+1)
    same_sign_cap=32*(W//h+1)
    h1=height_gap(sigma,e13,phase_e(1))
    all_cap=512*((5*W+2*(h1-1)-1)//(2*(h1-1))+m//2)
    info=(tag,v,r,e13,phase_e(r),phase_e(m//2),controls,balanced,
          tuple(map(decimal_digits,(old_cap,same_sign_cap,all_cap))),
          sha256(format(same_sign_cap,"x").encode()).hexdigest(),
          sha256(format(all_cap,"x").encode()).hexdigest())
    print("PHASE3_JOINT",info,flush=True)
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
    records.append(audit_phase(a,b,d,t,z0,z3,U,tag))
assert [r[0] for r in records]==[1694572635,337744603]
assert sha256(repr(records).encode()).hexdigest()=="6eba41898d184fafdad507dfafa923cdc7d0b2a0d9538c680758949c0f6b10a8"
print("PHASE3_RECEIPT",sha256(repr(records).encode()).hexdigest())
