#!/usr/bin/env python3
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys

pin = "639db3ca4a9635ed121a94fa4c0fa92628c3da1a98f154e28aeb9fd027e31ef9"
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

def positive_interval_det(rows):
    lo,hi=0,0
    for v,sign in PERMS:
        terms=[row[j] for row,j in zip(rows,v)]
        lower=prod(x for x,y in terms)
        upper=prod(y for x,y in terms)
        if sign==1:
            lo+=lower
            hi+=upper
        else:
            lo-=upper
            hi-=lower
    assert lo<=hi
    return lo,hi

def analytic_interval(sigma,alpha,beta):
    # Evaluate both normalized real charts at five specified clocks.
    q=10**28
    out=[]
    for a,b in ((alpha,beta),(beta,alpha)):
        data=[]
        for j in range(1,6):
            x=(j*q//10,)*2
            vals=((100-j*j,100),(100*a+j*j*sigma,100*sigma),
                  (100*b+(100-j*j)*sigma,100*sigma))
            roots=[isqrt(q*q*n//d) for n,d in vals]
            data.append([(q,q),x,*[(r,r+1) for r in roots]])
        lo,hi=positive_interval_det(data)
        assert lo*hi>0
        out.append((1 if lo>0 else -1,
                    decimal_digits(min(abs(lo),abs(hi))),
                    decimal_digits(max(abs(lo),abs(hi)))))
    return tuple(out)

def sqrt_lift(p,k,n,r):
    q=p
    assert (r*r-n)%p==0 and r%p
    for _ in range(1,k):
        r+=q*(((n-r*r)//q)*pow(2*r,-1,p)%p)
        q*=p
    assert (r*r-n)%q==0
    return r

def lattice_control(sigma,alpha,beta):
    p=13
    shifts=(0,alpha,-sigma,-(sigma+beta))
    diff=[y-x for i,x in enumerate(shifts) for y in shifts[i+1:]]
    E0=sum(vp(n,p) for n in diff)
    unit=prod(n//p**vp(n,p)%p for n in diff)%p
    k=E0+1
    q=p**k
    rows=[]
    for l in range(1,6):
        r=sqrt_lift(p,k,sigma-l*l,5*l%p)
        m=sqrt_lift(p,k,alpha+l*l,l)
        n=sqrt_lift(p,k,beta+sigma-l*l,5*l%p)
        # Include even representatives to check the dyadic factor as well.
        l,r,m,n=(v+q*(v%2) for v in (l,r,m,n))
        assert (r-5*l)%p==0 and (m-l)%(2*p*p)==0 and (n-r)%(2*p)==0
        rows.append((1,l,r,m,n))
    d=det(rows)
    assert d%(16*p**E0)==0
    mod_rows=[(1,l,*[pow(l,-v,p) for v in (1,3,5)]) for _,l,*_ in rows]
    lift_digit=d//p**E0*pow(unit,-1,p)%p
    assert lift_digit==-pow(256,-1,p)*det(mod_rows)%p and lift_digit
    return E0,lift_digit

def joint_audit(a,b,d,t,z0,z3,U,tag):
    s,alpha,beta=52*N(z0),52*A,52*S
    assert s==26*(U-B) and 0<s<=min(alpha,beta)
    L,R=b-13*a,t-13*d
    M,N_=b+13*a,t+13*d
    assert (L,R)==mul((6,4),z0) and (M,N_)==mul((6,4),z3)
    assert L*L+R*R==s and M*M-L*L==alpha and N_*N_-R*R==beta
    assert 0<M and 0<N_ and not ((L|R|M|N_)&1)
    assert (R-5*L)%13==0 and L%13 and a%13==0 and a%169
    p=13
    local=lattice_control(s,alpha,beta)
    vv=tuple(vp(U-e,p) for e in (B,-B,C,-C))
    k=7+sum(vv)
    assert local[0]==k
    H=floor_nth(p**k*s**3//5,10)+1
    assert 5*(H-1)**10<=p**k*s**3<5*H**10
    W=isqrt(s//2)
    clock=min(abs(L),abs(R))
    assert clock<=W
    cap=32*(W//H+1)
    real=analytic_interval(s,alpha,beta)
    values=(tag,("L" if abs(L)<=abs(R) else "R"),(L>0,R>0),
            decimal_digits(H),decimal_digits(cap),
            sha256(format(cap,"x").encode()).hexdigest(),vv,local,real)
    print("JOINT_DET",values,flush=True)
    return values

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
    records.append(joint_audit(a,b,d,t,z0,z3,U,tag))
assert [r[0] for r in records]==[1694572635,337744603]
assert sha256(repr(records).encode()).hexdigest()=="44697b3408d4659bb6485c891ed96bbe729888112b1f52a61cf46ae1550f9f99"
print("JOINT_DET_RECEIPT",sha256(repr(records).encode()).hexdigest())
