"""Exact independent Wave 264 controls. Reads pinned literals only."""
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"


def literals(path, names):
    out = {}
    for node in parse(path.read_text()).body:
        if isinstance(node, Assign):
            for target in node.targets:
                if isinstance(target, Name) and target.id in names:
                    out[target.id] = literal_eval(node.value)
    assert out.keys() == set(names)
    return out


def pell(n, m=0):
    """Power gamma via multiplication matrices, independent of the ring-power replay."""
    x,z = 39480499,2496966
    left,right = (1,0,0,1),(x,250*z,z,x)
    def mul(a,b):
        c = tuple(a[2*i]*b[j]+a[2*i+1]*b[j+2] for i,j in product(range(2),repeat=2))
        return tuple(x%m for x in c) if m else c
    while n:
        if n & 1:
            left=mul(left,right)
        n>>=1
        if n:
            right=mul(right,right)
    return left[0],left[2]


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def pmul(a,b,m=0):
    if not a or not b:
        return []
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return trim([x%m for x in c] if m else c)


def psub(a,b,m):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a):
        c[i]=x
    for i,y in enumerate(b):
        c[i]=(c[i]-y)%m
    return trim(c)


def pdiv(a,b,m=0):
    a=trim(a[:])
    assert b
    inv=pow(b[-1],-1,m) if m else b[-1]
    assert m or inv in (-1,1)
    q=[0]*max(0,(len(a)-len(b)+1))
    while len(a)>=len(b):
        k=len(a)-len(b)
        x=a[-1]*inv
        q[k]=x%m if m else x
        for j,y in enumerate(b):
            z=a[j+k]-x*y
            a[j+k]=z%m if m else z
        trim(a)
    return trim(q),a


def verify_2222():
    data=literals(SRC/"2222"/"check.py",("E","S"))
    E,S=data["E"],data["S"]
    def w(z):
        return (100*z*z+36)*z*z+5
    x,z=pell(8)
    assert x*x-250*z*z==1
    M=w(z)
    R=M+1
    assert M.bit_length()==827 and gcd(M,10000)==1 and R%6==0
    assert pell(R,M)==(1,0) and gcd(S,R)==390
    assert (8-E)%390==56 and E%3==S%3==0
    assert gcd(S,6567*R)==12870 and (8+4213*R-E)%12870==7466

    # Because R/3 is even, work with Y=T^2 and halve every polynomial degree.
    poly=[1,356,49286,356,1]
    g=[1]
    power=[0,1]
    n=R//6
    for _ in range(n.bit_length()):
        if n&1:
            g=pdiv(pmul(g,power,M),poly,M)[1]
        n>>=1
        power=pdiv(pmul(power,power,M),poly,M)[1]
    h=psub(g,[1],M)
    a,b=poly,h
    x,y=[1],[]
    u,v=[],[1]
    degrees=[len(h)-1]
    while b:
        q,c=pdiv(a,b,M)
        x,u=u,psub(x,pmul(q,u,M),M)
        y,v=v,psub(y,pmul(q,v,M),M)
        a,b=b,c
        if b:
            degrees.append(len(b)-1)
    assert degrees==[3,2,1,0] and len(a)==1 and gcd(a[0],M)==1
    inv=pow(a[0],-1,M)
    x,y=[v*inv%M for v in x],[v*inv%M for v in y]
    assert psub(pmul(x,poly,M),[-v for v in pmul(y,h,M)],M)==[1]
    print("2222: explicit composite-safe Bezout unit rebuilt in Y=T^2, degrees 3,2,1,0.")

    p,r=1621,1439
    for candidate in (p,r):
        assert all(candidate%k for k in range(2,isqrt(candidate)+1))
    seed,step=E+511*S,811*S
    assert pell(step,p*p)==(1,1227*p)
    x,z=pell(seed,p*p)
    derivative=(400*z**3+72*z)*x*1227%p
    assert derivative==1224 and w(z)%p**2==1192*p
    u=0
    depth=10
    hits=[]
    for j in range(1,depth+1):
        q=p**j
        residue=w(pell(seed+step*u,p*q)[1])%(p*q)
        assert residue%q==0
        k=-residue//q*pow(derivative,-1,p)%p
        lifted=u+k*p**(j-1)
        exact=lifted+p**(j-1)
        assert w(pell(seed+step*lifted,p*q)[1])%(p*q)==0
        assert w(pell(seed+step*exact,p*q)[1])%(p*q)==derivative*q
        # Fix the actual frozen exponent within the exact-valuation class and
        # simultaneously in the independent inert bad cofactor class.
        m0,m1=811*q,719*r
        assert gcd(m0,m1)==1 and r%4==3
        t0=511+811*exact
        t=t0+m0*((205-t0)*pow(m0,-1,m1)%m1)
        assert w(pell(E+S*t,p*q)[1])%(p*q)==derivative*q
        assert w(pell(E+S*t,r*r)[1])%(r*r)==276*r
        hits.append(k)
        u=lifted
    assert pell(719*r*S,r*r)==(1,0)
    assert 39*39+10*10==p
    assert w(pell(E+466836*S,p*p)[1])%(p*p)==1478*p
    assert w(pell(E+466836*S,r*r)[1])%(r*r)==1312*r
    print("2222: exact 1621 lift and inert 1439 cofactor at depths 1..10; continuation digits",hits)


@cache
def cyclotomic(n):
    f=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            f,r=pdiv(f,cyclotomic(d))
            assert not r
    return f


def verify_2221():
    W,a=695533608,644012603
    s,t=3**10+5**8,3**12+5**8
    delta=t-s
    assert delta==2**3*3**10 and gcd(a-s,W)==gcd(a-t,W)==1
    X,N,u,v=77195976023056,101595151532339,44521297,46714903
    assert gcd(u*v,W)==gcd(u,v)==1
    assert X**550<u**1000<=X**551 and X**552<v**1000<=X**553
    mm=W*u*v
    n0=sum(r*(mm//q)*pow(mm//q,-1,q) for r,q in ((a,W),(s,u),(t,v)))%mm
    assert X<N<=2*X and (N-n0)%mm==0
    assert N==n0
    j0=(a-s)*pow(u,-1,W)%W
    inv=pow(v,-1,W*u)
    diff=[]
    for T in (X,N-1,N,2*X):
        phase=F(T-t,mm)+F(delta*inv,W*u)-F(j0*inv,W)
        diff.append(phase-F(T-n0,mm))
    assert len(set(diff))==1 and diff[0].denominator==1
    j=43*345126
    assert j==14840418
    d=gcd(j,u)
    q=u//d
    assert q==1035379 and q**1000<=X**481 and min(j,u-j)**1000>X**340
    rem=W*j%u
    assert min(rem,u-rem)**1000>X**300 and X<2**10000

    def klost(u,A,B):
        c=[0]*u
        for x in range(u):
            if gcd(x,u)==1:
                c[(A*pow(x,-1,u)+B*x)%u]+=1
        return c
    checks,zeros=0,0
    for u in (25,125,169,325,845):
        assert gcd(u,W)==1
        phi=cyclotomic(u)
        for j in range(1,u):
            d=gcd(j,u)
            q=u//d
            b=j//d
            d0=d
            while gcd(d0,q)>1:
                d0//=gcd(d0,q)
            d1=d//d0
            if d1==1 and d0==1:
                continue
            for k in (1,5,13,65,130,-25):
                A=k*delta*pow(W,-1,u)%u
                lhs=klost(u,A,-j)
                if k%d1:
                    zeros+=1
                else:
                    # c_m(k) computed as the coefficient of the integer
                    # cyclotomic remainder of the exact unit trace.
                    trace=pdiv(klost(d0,k,0),cyclotomic(d0))[1]
                    assert len(trace)<=1
                    ram=trace[0] if trace else 0
                    kq=(k//d1)*delta*pow(W*d0,-1,q)%q
                    for i,z in enumerate(klost(q,kq,-b)):
                        lhs[i*(u//q)]-=d1*ram*z
                assert not pdiv(lhs,phi)[1]
                checks+=1
    B=F(553,1000)
    S=F(481,1000)
    sep=F(1,2000)
    assert B+S/2+sep==F(794,1000)
    assert B/2+3*S/2+sep==F(9985,10000)
    print("2221: literal CRT endpoint jump and q=1035379 separation verified with exact rationals.")
    print("2221: exact cyclotomic composite tests",checks,"including zero branch",zeros,"; exponents .794/.9985.")


@cache
def cyclo3(n):
    a=3**n-1
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            for j in (d,) if d*d==n else (d,n//d):
                if j<n:
                    a,r=divmod(a,cyclo3(j))
                    assert r==0
    return a


def verify_2220():
    path=SRC/"2220-requested"/"widen.py"
    pairs=literals(path,("PAIRS",))["PAIRS"]
    J=(3,12,18,19,24,27,38,51,72,76,108,136,152,153,171,342,408,513,612,646,
       684,969,1368,1836,2052,2907,3672,7752,8721,23256)
    G=((918,1),(1026,-1),(5814,-1),(17442,1))
    a0=2*3**21088*956353*18445783*prod(cyclo3(j) for j in J)
    a0*=prod(gcd(cyclo3(j),3**(j//6)+1+k*3**((j//6+1)//2)) for j,k in G)
    B,C=3**92378,3**22610
    A,S=(B-C)//2,(B+C)//2
    d0,r=divmod(23676985187207678801*prod(cyclo3(j) for j in
        (272,304,816,2448,2736,8208,139536)),1155979998277555969873265235621575441)
    assert r==0 and A%a0==S%d0==0
    parents=(cyclo3(272)//17,cyclo3(2448)//1326817,cyclo3(139536))
    quot=( (23229617,5641553), (4269313,), (5302369,) )
    core=d0//prod(gcd(d0,x) for x in parents)
    assert S%(core*prod(parents))==0 and gcd(core*prod(parents),384)==1
    pools=[]
    for parent,atoms in zip(parents,quot):
        rest,r=divmod(parent,prod(atoms))
        assert r==0
        atoms=(*atoms,rest)
        pools.append([(1,0),(parent,0)]+
                     [(prod(a for a,k in zip(atoms,mask) if k),1)
                      for mask in product((0,1),repeat=len(atoms))])
    pm={}
    for choice in product(*pools):
        d=core*prod(e for e,c in choice)
        cost=sum(c for _,c in choice)
        pm[d]=min(pm.get(d,cost),cost)
    products={d:(c,d*d+(S//d)**2) for d,c in pm.items()}
    records=[]
    pruned,empty=0,0
    by={}
    high=isqrt(2*B*B+25)
    for mask in range(32):
        a=a0
        for i,(p,q) in enumerate(pairs):
            assert a0%p==0 and (A//a0)%q==0
            if mask>>i&1:
                a=a//p*q
        b,r=divmod(A,a)
        assert r==0
        K=a*a+b*b
        if K+2*S>2*high:
            pruned+=1
        else:
            s=K%384
            possible=[z for z in range(384) if gcd(z,384)==1 and
                      (s+z*z+(S*pow(z,-1,384))**2)%384==310]
            if not possible:
                empty+=1
            else:
                offset=(K-s)//2
                by.setdefault(s,[]).append((a,mask,B+1-offset,high-offset))
        # Deliberately test each physical pair independently of the pruning,
        # congruence buckets, and compressed interval union.
        for d,(c,plus_square_sum) in products.items():
            U,rem=divmod(K+plus_square_sum,2)
            if rem or not B<U<=high or U%64!=27 or U%3!=2:
                continue
            records.append((mask,c,d,U,(pow(U,2,73**2)-pow(3,20748,73**2))%73**2))
    assert len(records)==12 and sum(x[1]<=2 for x in records)==8
    alive=[row for row in records if row[-1]%73==0 and row[-1]!=0]
    (m,c,d,U,_),=alive
    assert (m,c,d,U%2**32)==(0,3,d0,2228068315)
    assert (pruned,empty,len(by))==(16,8,2) and min(by[324])[1]==10
    assert sha256(format(U,"x").encode()).hexdigest()=="6e8d3c81ed3106733862a1b2afb3c02e37de4f5694d93ee1cf2a27bf36b78ee3"
    b,e=A//a0,S//d0
    ar=(b*b+d0*d0-a0*a0-e*e)//2
    assert ar*ar+(b*e-a0*d0)**2==U*U-B*B
    assert ar*ar+(b*e+a0*d0)**2==U*U-C*C
    E=(20748,45220,13260,184756,15708,20020,12540)
    P=(73,1181,29,5501,53,956353,5301533)
    for j,p in enumerate(P,1):
        for i,k in enumerate(E,1):
            d=(pow(U,2,p*p)-pow(3,k,p*p))%(p*p)
            assert (d%p==0)==bool((i&j).bit_count()%2) and d
    assert all((pow(U,2,p)-pow(3,k,p))%p for p in (7,11,19,23,31,101399) for k in E)
    print("2220: direct 32-state Cartesian audit, 16 height prunes, 8 empty classes, 2 head groups, 8/12 physical pairs.")
    print("2220: mask 10 fails, mask 0 sole survivor, all seven rows and both Gaussian identities pass.")


if __name__ == "__main__":
    verify_2222()
    verify_2221()
    verify_2220()
