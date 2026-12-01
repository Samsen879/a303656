"""Exact independent Wave 265 controls, with a fresh continued-fraction scan."""
from ast import Assign, Name, Tuple, literal_eval, parse
from bisect import bisect_left
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod
from pathlib import Path
from random import Random
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources"


def fields(path,names):
    vals={}
    for n in parse(path.read_text()).body:
        if isinstance(n,Assign):
            for target in n.targets:
                if isinstance(target,Name) and target.id in names:
                    vals[target.id]=literal_eval(n.value)
                elif isinstance(target,Tuple) and any(isinstance(t,Name) and t.id in names for t in target.elts):
                    for t,v in zip(target.elts,literal_eval(n.value)):
                        if isinstance(t,Name) and t.id in names:
                            vals[t.id]=v
    assert set(vals)==set(names)
    return vals


def pell(k,m):
    x,z=39480499,2496966
    A=(x,250*z,z,x)
    B=(1,0,0,1)
    def times(P,Q):
        return tuple((P[2*i]*Q[j]+P[2*i+1]*Q[j+2])%m
                     for i,j in product(range(2),repeat=2))
    while k:
        if k&1:
            B=times(B,A)
        A=times(A,A)
        k>>=1
    return B[0],B[2]


def ring_value(f,x,z,p):
    # Ring coordinates use sqrt(250), equivalent to 5 sqrt(10).
    a=b=0
    for c in reversed(f):
        a,b=(a*x+250*b*z+c)%p,(a*z+b*x)%p
    return a,b


def check_2225():
    inp=fields(SRC/"2225"/"check.py",("E","S"))
    E,S=inp["E"],inp["S"]
    def w(z):
        return 100*z**4+36*z*z+5
    for p in (1621,1523,1439):
        assert all(p%j for j in range(2,isqrt(p)+1))
    p=1523
    clock=[]
    for t in range(761):
        clock.append(w(pell(E+t*S,p)[1])%p)
    assert pell(761*S,p)==(1,0) and pell(S,p)!=(1,0) and 761>1
    assert all(761%d for d in range(2,isqrt(761)+1))
    assert [t for t,r in enumerate(clock) if r==0]==[92,341]
    def value(t,m=p*p):
        return w(pell(E+S*t,m)[1])%m
    for t,start,slope,digit in ((92,57,1489,584),(341,1417,34,899)):
        assert value(t)==p*start
        assert value(t+761)==p*((start+slope)%p)
        assert value(t+761*digit)==0
        assert value(t+761*(digit+1))==p*slope
    pair=(951483960716575272,1398772157116266209)
    readings=[(value(t,1621**2),value(t,1439**2),value(t)) for t in pair]
    assert all(a==1224*1621 and b==277187 and b%1439 for a,b,_ in readings)
    assert readings[0][2]%p!=0 and readings[1][2]==57*p
    moduli=(761*1523,719*1439,811*1621)
    assert all(gcd(a,b)==1 for a,b in combinations(moduli,2))

    vplus=176**2+40**2*11
    vminus=180**2+40**2*11
    assert (vplus,vminus)==(48576,50000)
    for n in (-11,vplus,vminus,vplus*vminus):
        assert not any(n%u==0 and n//u>=0 and isqrt(n//u)**2==n//u for u in (-10,-1,1,10))
    p=1621
    assert pow(10,(p-1)//2,p)==p-1 and p%4==1
    x,z=pell(E+511*S,p)
    f=(1,0,356,0,49286,0,356,0,1)
    assert ring_value(f,x,z,p)==(0,0)
    a,b=ring_value([j*f[j] for j in range(1,len(f))],x,z,p)
    assert (a*a-250*b*b)%p!=0
    assert pell(E,11)[1]==pell(S,11)[1]==0
    assert all(pell(k,6)[1]%2==0 and w(pell(k,6)[1])%3==2 for k in (E,S,E+S))
    assert 1621%3==1
    print("2225: full 761-step clock, both matched physical controls, field norms and simple unramified 1621 root verified.")


def exact_scan(T,r,rows):
    with TemporaryDirectory(prefix="wave265-gmp-") as tmp:
        exe=Path(tmp)/"frontier"
        run(["g++","-O3","-std=c++17",str(HERE/"frontier.cpp"),"-lgmpxx","-lgmp","-o",str(exe)],check=True)
        raw=f"{T} {r} 729\n"+"".join(f"{D} {R}\n" for _,D,R in rows)
        out=run([str(exe)],input=raw,text=True,capture_output=True,check=True).stdout.splitlines()
    assert out[-1]=="counts 17177783 24 14"
    return [tuple(map(int,l.split())) for l in out[:-1]]


def check_2226():
    C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
    assert rem==0 and C.bit_length()==832 and gcd(C,39929)==1 and isqrt(C)**2!=C
    T=39929*C
    s=isqrt(T)
    assert s*s<T
    f=fields(SRC/"2226"/"check.py",("ps","rs","ids"))
    ps,roots=f["ps"],f["rs"]
    r=prod(ps)
    sectors=[]
    for choices in product((0,1,-1),repeat=6):
        D=prod(p for p,e in zip(ps,choices) if e)
        R=sum((D//p)*pow(D//p,-1,p)*z*e for p,z,e in zip(ps,roots,choices) if e)%D
        assert (R*R-T)%D==0
        j=0
        for i,e in enumerate(choices):
            if e:
                j=3**i+2*j+(e<0)
        sectors.append((j,D,R))
    sectors.sort()
    assert [j for j,_,_ in sectors]==list(range(729))
    lo=set()
    for _,D,R in sectors:
        a=s-(s-R)%D
        assert a<=s<a+D
        lo|={a*a-T,(a+D)**2-T}
    assert len(lo)==1081 and sum(n<0 for n in lo)==545
    scanned=exact_scan(T,r,sectors)
    assert set((j,i) for j,i,_,_,_ in scanned)==set(f["ids"])
    union=sorted(lo|{(-1)**(i+1)*D*Q for _,i,D,Q,_ in scanned})
    assert len(union)==1100 and all(n and gcd(n,C)==1 for n in union)

    # Use per-row gcds against the signed multiset's full absolute product,
    # without the source's product/remainder tree, then saturate by division.
    allprod=prod(map(abs,union))
    core=[]
    for n in union:
        x=abs(n)
        g=gcd(x,allprod//x)
        while (a:=gcd(x,g))>1:
            x//=a
        if isqrt(x)**2==x:
            core.append(n)
    assert len(core)==10 and not lo.intersection(core)
    for bits in product((0,1),repeat=10):
        norm=prod(x for x,k in zip(core,bits) if k)
        assert not (norm<0 and isqrt(-norm)**2==-norm)
    B=set(map(abs,core))-{1}
    while True:
        pairs=[(gcd(a,b),a,b) for a,b in combinations(B,2) if gcd(a,b)>1]
        if not pairs:
            break
        p,a,b=max(pairs)
        B=(B-{a,b})|({p,a//p,b//p}-{1})
    basis=sorted(a for a in B if isqrt(a)**2!=a)
    assert len(basis)==8
    vectors=[]
    for n in core:
        x=abs(n)
        bits=0
        for i,p in enumerate(basis):
            while x%p==0:
                x//=p
                bits^=1<<i
        assert isqrt(x)**2==x and (bits&144).bit_count()%2==int(n<0)
        vectors.append(bits)
    span={0}
    for v in vectors:
        span|={r^v for r in span}
    assert len(span)==32
    coords=((1,1),(4,1),(8,1))
    ns=[x*x-8*y*y for x,y in coords]
    assert ns==[-7,8,56] and prod(ns)==-56**2
    for n in (1,2):
        assert all(isqrt(prod(abs(x) for x in v))**2!=prod(abs(x) for x in v) for v in combinations(ns,n))
    a,b=1,0
    for x,y in coords:
        a,b=a*x+8*b*y,a*y+b*x
    assert (a,b)==(136,52) and Fraction(a,56)**2-8*Fraction(b,56)**2==-1
    print("2226: 17,177,783 convergents, 24 old rows, 1100 signed norms; ten survivors, rank five, dual 144 and positive three-way norm.")

 
def rank_oracle(args):
    A,mn,S,TL,L,TR,R,lo,hi,M,heads,budget=args
    hits={}
    for (a,ca),(x,cx),(v,cv) in product(mn,L,R):
        d=x*v
        total=ca+cx+cv
        z=a*a+(A//a)**2+d*d+(S//d)**2
        if total<=budget and z%2==0 and lo<=z//2<=hi and z//2%M in heads:
            key=(a,d,z//2)
            hits[key]=min(hits.get(key,total),total)
    return hits


def independent_family(k):
    f=factorial(2*k)
    numbers=[1+(4*k+i)*f for i in range(1,2*k+1)]
    assert all(gcd(a,b)==1 for a,b in combinations(numbers,2))
    A=prod(numbers)
    pairs=[numbers[i:i+2] for i in range(2,2*k,2)]
    mid=len(pairs)//2
    rights,lefts=pairs[mid:],pairs[:mid]
    TL=numbers[0]*prod(prod(row) for row in lefts)
    TR=prod(prod(row) for row in rights)
    L=[(numbers[0]*prod(row),0) for row in product(*lefts)]
    R=[(prod(row),0) for row in product(*rights)]
    minus=[(a*b,0) for (a,_),(b,_) in product(L,R)]
    h={a*a+(A//a)**2 for a,_ in minus}
    assert len(h)==len(minus)
    return A,minus,A,TL,L,TR,R,2*A,isqrt(2*(2*A-1)**2+25),3*A,h,0


def check_2227():
    f=run_path(str(SRC/"2227"/"rank_runs.py"))
    share=f["share"]
    hits,proof,counts=share(*independent_family(9))
    c=independent_family(9)
    assert hits==rank_oracle(c)==share(*c,proof)[0]
    assert counts==(8192,32) and len(proof)==16 and len(hits)==256
    assert all(a==d for a,d,U in hits)
    values=sorted(c[-2])
    assert values[0]<sum(values[:2])//2<values[1] and sum(values[:2])//2 not in c[-2]
    A,S,B=10100,96,10500
    c=(A,[(100,0)],S,32,[(32,0)],3,[(1,0),(3,0)],B+1,isqrt(2*B*B+25),8,{1,5},0)
    assert share(*c)[0]==rank_oracle(c)=={(100,32,10617):0,(100,96,14709):0}

    rnd=Random(265)
    def menu(stock):
        ds=[d for d in range(1,stock+1) if stock%d==0]
        return [(rnd.choice(ds),rnd.randrange(5)) for _ in range(8)]
    for _ in range(200):
        A,TL,TR=(rnd.randrange(4,45)*2 for i in range(3))
        S=TL*TR*rnd.randrange(1,4)
        M=rnd.randrange(2,17)*2
        lo=rnd.randrange(0,5*S)
        hi=lo+rnd.randrange(0,20*S)
        heads={h for h in range(M) if rnd.randrange(3)==0}
        c=A,menu(A),S,TL,menu(TL),TR,menu(TR),lo,hi,M,heads,rnd.randrange(1,13)
        got,ranks,_=share(*c)
        assert got==rank_oracle(c)==share(*c,ranks)[0]
    print("2227: independently rebuilt 256 diagonal hits and 8,192->32 rank records; quotient collision and 200 weighted charts pass.")


def check_2223():
    x=fields(SRC/"2223"/"verify.py",("X","N","u","v","r","a0","j","W","a"))
    X,N,u,v,r,a0,j,W,a=(x[k] for k in ("X","N","u","v","r","a0","j","W","a"))
    s,t=3**10+5**8,3**12+5**8
    mm=W*u*v
    n0=sum(z*(mm//p)*pow(mm//p,-1,p) for z,p in ((a,W),(s,u),(t,v)))%mm
    assert X<n0==N<=2*X
    assert r*j-a0*u==1 and gcd(j,u)==gcd(a0,r)==1
    assert X**550<u**1000<=X**551 and X**552<v**1000<=X**553
    assert u**1000>X**500 and r**1000<=X**340
    assert min(j,u-j)**1000>X**340 and min(W*j%u,(-W*j)%u)**1000>X**300
    for U,V in ((551,553),(553,551)):
        for Q,RD in ((500,444),(U,340)):
            assert Fraction(V+RD,1000)+Fraction(1,2000)<=Fraction(999,1000)
            assert Fraction(2*Q+V+RD,2000)+Fraction(1,2000)<=Fraction(999,1000)
    print("2223: independent physical CRT witness outside all earlier cuts and paired exponent bounds .999 verified.")


if __name__=="__main__":
    check_2225()
    check_2226()
    check_2227()
    check_2223()
