#!/usr/bin/env python3
"""Independent exact arithmetic and optional replay of staged immutable sources."""
import argparse
from ast import literal_eval
import csv
from fractions import Fraction as F
from functools import cache
from hashlib import sha1, sha256
import json
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent


def exact(x,y):
    q,r=divmod(x,y)
    assert r==0
    return q


def trace(a,j,p,product=1):
    x,y=2,a
    for _ in range(j):
        x,y=y,(a*y-product*x)%p
    return x%p


def mix_trace():
    p,m,S=24379,53,(47,53)
    assert pow(15,(p-1)//2,p)==pow(-13,(p-1)//2,p)==p-1
    D=p+1
    for r in S:
        while D%r==0:
            D//=r
    E=D*m//53
    assert D==E==460
    cases={1593:(0,7506,21308),1499:(0,0,0),2157:(0,0,8890)}
    for A,expected in cases.items():
        L=(2*A+1)*E
        z=(trace(-12*pow(7,-1,p),m,p)-trace(8,m,p),
           trace(-12*pow(7,-1,p),E,p)-trace(8,L,p),
           trace(-12*pow(7,-1,p),m+E,p)-trace(8,m+L,p))
        assert tuple(x%p for x in z)==expected

    def add(x,y): return x[0]+y[0], x[1]+y[1]
    def scale(x,k): return x[0]*k,x[1]*k
    def mul(x,y):
        a,b=x; c,d=y
        return a*c-3084*b*d,a*d+b*c-96*b*d
    def reduced(x,n): return tuple(t%n for t in x)
    W=(0,1)
    U,V=(2,0),W
    f=(7**26,0)
    for j in range(1,27):
        f=add(f,scale(V,7**(26-j)))
        U,V=V,add(mul(W,V),scale(U,-49))
    wf=mul(W,f)
    N=abs(f[0]*wf[1]-f[1]*wf[0])
    assert gcd(N,7)==1
    roots=[w for w in range(p) if (w*w+96*w+3084)%p==0]
    f_roots={w for w in roots if (f[0]+f[1]*w)%p==0}
    assert f_roots=={15471}
    for A,idx,g_roots in ((1593,1,set()),(1499,p,{15471}),(2157,1,{8812})):
        u,v=W,(96,63)
        for _ in range(1,A):
            u,v=v,reduced(add(scale(v,62),scale(u,-1)),N)
        k=v
        u,v=(2,0),k
        for _ in range(E):
            u,v=v,reduced(add(mul(k,v),scale(u,-49)),N)
        g=reduced(add(u,(-2*pow(7,E,N),0)),N)
        cols=(f,wf,g,mul(W,g))
        assert gcd(*(a*d-b*c for (a,b),(c,d) in combinations(cols,2)))==idx
        observed={w for w in roots if (g[0]+g[1]*w)%p==0}
        if A!=1593:
            assert observed==g_roots
        else:
            assert not observed.intersection(f_roots)

    q=8723387
    m=47*15467
    assert pow(15,(q-1)//2,q)==pow(-13,(q-1)//2,q)==q-1
    assert q+1==12*m
    w=6420172
    A=427507
    a,b=w,63*w+96
    for _ in range(1,A):
        a,b=b,(62*b-a)%q
    t=b*pow(7,-1,q)%q
    assert trace(t,12,q)==2 and (t-2)%q==8723384
    print("Pell: genuine E=460 gives indices 1,24379,1; the opposite-root control stays excluded.")
    print("Pell: replacing actual E=12 by 1 loses the exterior-clock equality on the real 8723387 control.")


def lift59():
    p=59
    m=p**3
    root=115728
    assert root**2%m==15 and root%p**2==855
    lam=4+root
    a=pow(lam,58,m)
    assert a==1+8*p and pow(a,p,m)==1+8*p*p
    assert (3**2-1)%8==0 and (3**2-1)%16!=0
    assert ((4-1)**2//3)%3==0
    print("Lean native arithmetic cross-check: 59-adic depth rises from one to two; p=2 and the double-root controls differ.")


def chart_and_sieve():
    M=216*13**2
    for b0,t,v,phase in ((255727,146239,1,73),(401581,219085,2,181)):
        x,n=0,1
        for y,d in ((1,M),(v,5),(24*pow(t,-1,b0)%b0,b0)):
            assert gcd(n,d)==1
            x+=n*((y-x)*pow(n,-1,d)%d)
            n*=d
        q=x+2*n
        c=exact(t*q-24,b0)
        assert q%M==c%M==1 and q<=2*c and 5*c<=3*q
        for sign in (-1,1):
            a=t+sign*5*M*c
            b=b0+sign*5*M*q
            r=(a-q)**2+(b+c)**2
            s=(a+q)**2+(b-c)**2
            assert a*q-b*c==24 and s-r==96
            z=exact(r,4)
            assert z%216==phase and z%13==0 and z%169!=0
            assert r%5 and s%5
    # If the bottom norm is zero in a split residue field, the
    # determinant identity forces a nonzero linear coefficient.
    p,a,b,c,q=17,6,0,1,4
    assert (c*c+q*q)%p==0 and a*q-b*c==24
    assert ((a*c+b*q)**2+24**2)%p==0 and (a*c+b*q)%p!=0
    values=[((a+j*c-q)**2+(b+j*q+c)**2)%p for j in range(p)]
    assert len(set(values))==p
    assert F(9,100)*128==F(288,25)>F(90723,10000)
    assert F(9,100)<F(1,10)
    assert -F(7,125)+max(0,F(1,6)-F(67,500))==-F(7,300)
    print("Gap-24: separate CRT chart samples, nonconstant degenerate quadratics, and exact sieve margin; rowwise only.")


@cache
def cyclo3(n):
    proper={d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i) if d<n}
    return exact(3**n-1,prod(cyclo3(d) for d in proper))


def hash_int(n):
    return sha256(format(n,"x").encode()).hexdigest()


def compare_donors(stage):
    raw=(stage/"inputs/AXES.json").read_bytes()
    anchor=json.loads(raw)[1]
    receipt=json.loads((stage/"3710/receipt.json").read_bytes())
    stock=[int(x,16)**k for x,k in literal_eval((stage/"inputs/COMPACT_STOCK.txt").read_text())]
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    C=13*A
    m=exact(C,g)
    a=int(anchor["a_hex"],16)
    b=exact(A,a)
    d=anchor["q"]*3**anchor["ell"]*prod(cyclo3(j) for j in anchor["J"])
    t=exact(S,d)
    def energy(a,b,d,t):
        return exact(169*(a*a+d*d)+b*b+t*t,26)
    U=energy(a,b,d,t)
    assert hash_int(U)==anchor["expected_U_hex_sha256"]
    F0,G=cyclo3(15504),exact(cyclo3(139536),5302369)
    e,k=exact(d,3**21179*F0),exact(t,3**1431*G)
    r1,r2=stock[21]*stock[25],stock[11]*stock[16]
    eF,kF=exact(e,r1)*r2,exact(k,r2)*r1
    dF,tF=F0*eF*3**21303,G*kF*3**1307
    U_F=energy(a,b,dF,tF)
    u,v=stock[3],stock[8]*stock[11]
    r=3**20*u
    dG,tG=exact(tF*v,r),exact(dF*r,v)
    aG,bG=exact(a,13339)*12853,exact(b,12853)*13339
    assert dF*tF==dG*tG==S and aG*bG==A
    U_G=energy(aG,bG,dG,tG)
    assert [x%2**32 for x in (U,U_F,U_G)]==[337744603,4254315355,4014114203]
    assert len({U,U_F,U_G})==3
    W0=isqrt(26*(U-B)-1)
    assert -W0<=b-13*a<0 and -W0<=bG-13*aG<0
    assert 0<tF-13*dF<=W0 and -W0<=tG-13*dG<0
    WG=26*U-169*dG*dG-tG*tG
    assert gcd(WG,C)==436 and C%109==0 and C%109**2!=0
    assert (WG+dF*dF*2317)%4033==1

    z=169*tF*tF*pow(dF*dF,-1,m)%m
    assert hash_int(z)==receipt["intrinsic_z_sha256"]
    pair=((m,0),(z,1))
    cap=2**((m.bit_length()+1)//2)
    while pair[1][0]>cap:
        v1,v2=pair
        quotient=v1[0]//v2[0]
        pair=v2,tuple(a-quotient*b for a,b in zip(v1,v2))
    assert abs(pair[0][0]*pair[1][1]-pair[0][1]*pair[1][0])==m
    R0,H0=3**1307*kF,3**21303*eF
    R,H=min(R0,52*H0),min(H0,4*R0//13)
    L=2**4096
    RA,HB=R*R,H*H
    alpha,beta,gamma=HB*(RA+HB),RA*(RA+HB),RA*HB
    V=min((m-1-L**2*(alpha*abs(aa)+beta*abs(bb)))//(L**2*gamma*abs(bb))
          for aa,bb in pair)
    assert hash_int(V)==receipt["safe_lift_radius_sha256"]
    assert hash_int(V//2)==receipt["disjoint_band_radius_sha256"]
    assert hash_int(WG%m)==receipt["native_centre_sha256"]
    print("D13: regenerated donor lattice radius and distinguished the fixed receiver from both own energies.")
    print("D13: offset 2317 passes both local square gates but is not a zero-offset literal mate.")


def staged(stage):
    with (HERE/"READBACK.tsv").open(newline="") as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    for row in rows:
        raw=(stage/row["stage_path"]).read_bytes()
        assert len(raw)==int(row["bytes"]),row["path"]
        assert sha256(raw).hexdigest()==row["sha256"],row["path"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"],row["path"]
    print(f"{len(rows)} immutable files matched SHA-256 and Git blob.")
    for n in range(3708,3714):
        d=stage/str(n)
        for line in (d/"SHA256SUMS").read_text().splitlines():
            digest,f=line.split(maxsplit=1)
            assert sha256((d/f.removeprefix("*")).read_bytes()).hexdigest()==digest
        if n in (3709,3712):
            continue
        expected="receipt.json" if n==3710 else "receipt.txt"
        cmd=[sys.executable,"-I","-B","replay.py"]
        if n==3710:
            cmd += [str(stage/"inputs/AXES.json"),str(stage/"inputs/COMPACT_STOCK.txt")]
        r=subprocess.run(cmd,cwd=d,timeout=180,check=True,capture_output=True)
        assert not r.stderr and r.stdout==(d/expected).read_bytes(),n
        print(f"{n} {expected} byte identical sha256={sha256(r.stdout).hexdigest()}")
        extras={3708:"check_small_primes.py",3713:"check_charts.py"}
        if n in extras:
            op=subprocess.run([sys.executable,"-I","-B",extras[n]],cwd=d,timeout=180,check=True,capture_output=True)
            assert not op.stderr
            print(f"{n} supplemental sha256={sha256(op.stdout).hexdigest()} {op.stdout.decode().strip()}")
    for name,count,value in (
        ("CORE_OUTPUT.txt",11,"4f66cdb3271299168b3bf10aa93f25789eb93c3b5a83a25de4884b5fa9d2801d"),
        ("NATIVE_OUTPUT.txt",4,"b1845f68b739dd07c81496a1b8b5e8b21bafc5b5794721aad231275b767a2e10"),
    ):
        raw=(stage/"3709"/name).read_bytes()
        assert len(raw.splitlines())==count and sha256(raw).hexdigest()==value
    assert (stage/"3709/prior/TerminalParity.lean").read_bytes()==(stage/"external/3705/TerminalParity.lean").read_bytes()
    print("Lean logs and bundled prerequisite bytes matched; the fresh kernel build uses pinned replay.sh.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage",type=Path)
    args=parser.parse_args()
    stage=args.stage.resolve() if args.stage is not None else None
    if stage is not None:
        staged(stage)
    mix_trace()
    lift59()
    chart_and_sieve()
    if stage is not None:
        compare_donors(stage)


if __name__=="__main__":
    main()
