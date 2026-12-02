import ast
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1,sha256
from itertools import product
from json import loads
from math import gcd,isqrt,lcm,prod
from pathlib import Path

ROOT=Path(__file__).resolve().parent
BETA=(39480499,12484830)  # Use sqrt(10), not the frozen sqrt(250) coordinates.
I=(1,0)
BAD={2,3,5,31,43}


def mul(a,b,q):
    return ((a[0]*b[0]+10*a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)


def power(x,e,q):
    # Left-to-right exponentiation, independent of the source's update loop.
    r=I
    for bit in bin(e)[2:]:
        r=mul(r,r,q)
        if bit=="1":
            r=mul(r,x,q)
    return r


def factor(n):
    out=Counter()
    q=2
    while q*q<=n:
        while n%q==0:
            n//=q
            out[q]+=1
        q+=1 if q==2 else 2
    if n>1:
        out[n]+=1
    return out


def legendre(a,p):
    v=pow(a%p,(p-1)//2,p)
    assert v in (0,1,p-1)
    return -1 if v==p-1 else v


def order(x,p):
    maxorder=p-legendre(10,p)
    assert power(x,maxorder,p)==I
    order=maxorder
    for q in factor(maxorder):
        while order%q==0 and power(x,order//q,p)==I:
            order//=q
    return order


def saturated(x,m,p):
    e=0
    while e<m and x%p==0:
        x//=p
        e+=1
    return e


def g(t):
    return t*t+356*t+19284


def value(x,q):
    return g(2*x[0])*pow(2000,-1,q)%q


def constants():
    tree=ast.parse((ROOT/"sources/213/verify_nine.py").read_text())
    rows=next(ast.literal_eval(s.value) for s in tree.body
              if isinstance(s,ast.Assign) and any(
                  isinstance(t,ast.Name) and t.id=="ROWS" for t in s.targets))
    R,M=0,25034856
    for c,d,p,b,N in rows:
        n=lcm(M,N)
        t=gcd(M,N)
        assert (b-R)%t==0 and power(BETA,N,p*p)==I
        y,w=power(BETA,2*b,p*p)
        z=w*pow(5,-1,p*p)%(p*p)
        raw=500*z**4+180*z*z
        assert saturated(c*raw+d,2,p)==1
        R=(b+N*((R-b)//t*pow(N//t,-1,M//t)%(M//t)))%n
        M=n
        assert R%N==b%N
    assert len(rows)==len({r[2] for r in rows})==24
    return rows,R,M,R+20487*M,27532*M


def crt_control():
    # Independently count an abstract normal two-lock panel at finite depth.
    A,B=4,3
    full=3**A*7**B
    yes,maybe=0,0
    for j in range(full):
        a=saturated(j,A,3)
        b=saturated(j,B,7)
        s3=None if a==A else a%2==1
        s7=(None if b==B else b%2==1) if j%3==0 else True
        yes+=s3 is True and s7 is True
        maybe+=s3 is not False and s7 is not False
    assert F(yes,full)<=F(1,32)<=F(maybe,full)<F(17,96)
    # Enumerate the normalized valuation parity weights and compare finite brackets.
    for p in (3,7,11,55171):
        for parity in (0,1):
            weight=sum(F(p-1,p**(j+1)) for j in range(12) if (j+parity)%2)
            target=F(p if parity else 1,p+1)
            assert weight<=target<=weight+F(1,p**12)
    print("CRT correlated 1/32; finite-depth enclosure excludes naive 17/96")


def safe_primes(rows,R,M,W,V):
    factors=factor(V)
    assert len(factors)==54 and prod(q**e for q,e in factors.items())==V
    assert {q:e for q,e in factors.items() if e!=1}=={2:7,3:4,5:2}
    assert all(isqrt(q)<2 or all(q%k for k in range(2,isqrt(q)+1)) for q in factors)
    assert set(factor(356**2-4*19284))|set(factor(g(2)))|set(factor(g(-2)))==BAD
    assert BAD<=set(factors)
    inert={q for q in factors if q%4==3}
    fixed={3,7,11,19,23,31}
    locks={r[2] for r in rows}
    assert locks.isdisjoint(fixed)
    for c,d,q,_,N in rows:
        assert V%N==0 and 0<abs(10*c-d)<q
        f=value(power(BETA,4*W,q),q)
        assert (c*(f-10)+d)%q==0
    for q in fixed:
        assert power(BETA,R,q*q)==power(BETA,M,q*q)==I
        assert value(power(BETA,4*W,q),q)==10%q
    residual=inert-fixed-locks
    veto={q for q in residual if legendre(31,q)==-1}
    assert veto=={47,67,71,107,131,6883}
    assert residual-veto=={43,83,179,239,263} and len(inert)==41
    for q in sorted(inert):
        x=power(BETA,4*W,q)
        step=power(BETA,4*V,q)
        h=order(step,q)
        rs=[]
        for _ in range(h):
            rs.append(value(x,q))
            x=mul(x,step,q)
        assert all(rs)
        if q==83:
            assert h==41
            roots=[t for t in range(q) if g(t)%q==0]
            def trace(n,S):
                a,b=2,S
                for _ in range(n): a,b=b,(S*b-a)%q
                return a%q
            assert roots==[26,33] and [trace(41,S) for S in roots]==[26,50]
            assert 2*power(BETA,4*W*41,q)[0]%q==2
        if q in (43,179,239,263):
            assert h==1 and rs==[{43:10,179:10,239:212,263:10}[q]]
    print("54 exact multiplier factors, 41 complete inert phase cycles, 30+6+5 partition")


def native(W,V):
    p=55171
    assert factor(p)=={p:1} and gcd(V,p)==1
    rho=power(BETA,4,p)
    L=order(rho,p)
    h=order(power(rho,V,p),p)
    assert (L,h)==(13793,1061) and h==L//gcd(L,V)
    base=power(BETA,4*W,p)
    move=power(rho,V,p)
    roots=[]
    for t in range(h):
        if not value(base,p): roots.append(t)
        base=mul(base,move,p)
    assert roots==[351]
    B=p-legendre(10,p)
    for e in (4*V*h,4*L,4*B):
        b=power(BETA,e,p*p)
        assert b!=I and tuple(x%p for x in b)==I
    assert power(BETA,4*V*h,p*p)==(1,p*39919)
    assert power(BETA,4*V*h*p,p**3)==(1,p*p*39919)
    def raw(j,q):
        return value(power(BETA,4*(W+V*j),q),q)
    a=351
    b=a+h*17834
    c=b+h*p*1160
    assert raw(a,p*p)==p*54646
    assert raw(b,p**3)==p*p*39440
    assert raw(c,p**4)==p**3*36474
    assert (2*raw(c,4259**2)+53)%4259**2==4017*4259
    for d in (1,2):
        for r in range(3):
            m=p**(d+r+1)
            for t in (0,2,19):
                j=a+t*h
                for u in (1,7):
                    D=(raw(j+h*p**(d+r-1)*u,m)-raw(j,m))%m
                    assert D==p**(d+r)*(55137*u%p)
    assert F(p,h*(p+1))==F(55171,58537492)
    print("55171 all 1061 classes; exact orders, slope 55137, valuations 1,2,3; strict example uses changed step")


def fixed_parent_control():
    # Independent evaluations of the three homogeneous parents and the fixed
    # real 16-coordinate lattice basis (10 lower monomials and 6 padding slots).
    for x,u,v,y,z,w in product((-2,0,3),repeat=6):
        h=(u*u+z*z,v*v+w*w)
        r=h[1]-h[0]
        q=2*sum(h)-v*v
        p=2*sum(h)+v*v
        F=((y*q+v*r,x*p),(4*x*v*y-x*q,y*q+v*r+4*x*x*v),
           (4*x*v*y+x*q,y*q+v*r-4*x*x*v))
        n=lambda a:a[0]**2+a[1]**2
        for j in (1,2):
            assert n(F[j])-n(F[0])==16*x*x*v*v*(y*y+x*x-h[j-1])
    C,U,W=20186395111860173428050,696150,156026934144900
    K=C-U*((127*103*131*151+1)//2)
    E=(0,C//2,(K+U)//2,K//2)
    lower=[E[i]+E[j] for i in range(4) for j in range(i,4)]
    pad=[E[i]+E[j]+K for i in range(1,4) for j in range(i,4)]
    assert len(lower)==10 and len(pad)==6 and len(set(lower+pad))==16
    assert E[1]+E[3] in lower
    assert U//2>280000 and (U+W)//2>U//2
    assert 4*(4*84**2*2**37962)<2**38020<2**40000
    print("1204 fixed-parent identity, real 10+6 basis and 280000/348075 depth margin")


def source_pins():
    src=loads((ROOT/"source-map.json").read_text())["sources"]
    for row in src:
        b=(ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
    basis=ROOT/"manifest.json"
    if basis.exists():
        for row in loads(basis.read_text())["files"]:
            b=(ROOT/row["path"]).read_bytes()
            assert len(b)==row["bytes"] and sha256(b).hexdigest()==row["sha256"]
    print("frozen Git blobs",len(src))


if __name__=="__main__":
    source_pins()
    crt_control()
    rows,R,M,W,V=constants()
    safe_primes(rows,R,M,W,V)
    native(W,V)
    fixed_parent_control()
