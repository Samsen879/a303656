#!/usr/bin/env python3
"""Exact standalone diagnostics. With --stage, check pinned bytes and rerun finite certificates."""
import argparse
from ast import literal_eval
from collections import Counter
import csv
from fractions import Fraction as F
from functools import cache
from hashlib import sha1, sha256
import json
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def w_basis(gates):
    out = []
    for x in sorted(set(gates)):
        if all(x % y for y in out):
            out.append(x)
    return out


def pell(j, m):
    x,y,a,b = 1,0,4,1
    while j:
        if j&1:
            x,y = (x*a+15*y*b)%m, (x*b+y*a)%m
        a,b = (a*a+15*b*b)%m, (2*a*b)%m
        j >>= 1
    return x,y


def unit(j,p,s):
    x,y = pell(j,p*p)
    z = (70*(x+3*y)**2+4-s) % (p*p)
    assert z and z%p==0
    return z//p


def crt(rows):
    x,m=0,1
    for y,n in rows:
        g=gcd(m,n)
        if (x-y)%g:
            return None
        d=n//g
        x += m*((y-x)//g*pow(m//g,-1,d)%d)
        m *= d
    return x


def pell_diagnostics():
    previous=[423,1551,4717,1468363815,406410473685,5355960942740295]
    r=30870457
    next_basis=w_basis(lcm(x,y) for x in previous for y in (9,1551,4717,11*47*r))
    assert next_basis==[423,1551,4717,1468363815]
    cylinder=next_basis[-1]
    assert cylinder==27*5*529*29*709 and all(cylinder % x for x in next_basis[:-1])
    assert lcm(*(2*d for d in (27,5,529,29,709)))==2*cylinder
    p,h,a=30006084203,7501521051,1759616049
    assert h==243*r and all(r%d for d in range(2,isqrt(r)+1))
    assert pell(2*h,p)==(1,0)
    assert all(pell(2*h//d,p)!=(1,0) for d in (3,r))
    assert h//gcd(h,a)==81 and a%27==21 and a%9==3
    k=lcm(*(2*d for d in (3,5,19,29,31,47,89,529,709,698471)))
    locks=[(56,106),(21,297),(0,211),(0,p),(0,1187)]
    j=crt([(0,k),(a,h),*locks])
    assert k==561529657158778008390 and j==3279130681565408613073639942881179923469685167430
    assert [unit(j,q,s) for q,s in ((211,2),(p,6),(1187,10))]==[92,8539524829,236]
    assert all(crt([(0,3*k),(t,h),*locks]) is None for t in (a,(-1-a)%h))
    # The selected mark works on a genuine return including one 3, but
    # the address never pays two 3s. The residual panel cylinder is even-realizable.
    print(f"Order 81, three depth-one units, and failure at 3k verified; high-3 panel gate {cylinder}.")

    p,q,h,a=65967792067,698471,32983896033,13230173604
    n=47223
    lam=4+42014377112
    assert (lam-4)**2%p==15 and h==n*q
    assert pow(lam,2*h,p)==1
    b=(-1-a)%h
    values=[pow(lam,2*n*t,p) for t in (a,b)]
    assert values==[59546265497,40606047864] and 1 not in values
    k=lcm(*(2*d for d in (3,47,89,709)))
    assert k==17794482 and lcm(k,2*q)==12428929637022
    locks=[(56,106),(21,297),(0,211),(0,p),(0,1187)]
    j=crt([(0,k),(a,h),*locks])
    assert j==2653350205575810265335659678911410
    assert unit(j,p,6)==78060293
    assert all(crt([(0,k*q),(t,h),*locks]) is None for t in (a,b))
    print("Expanded native order: both true exterior phases fail after adjoining y_698471.")


def gap_diagnostics():
    # Work in Z[zeta_p]: count each additive phase as a monomial and
    # reduce using 1+zeta+...+zeta^(p-1)=0. No complex approximation.
    p=19
    inv={x:pow(x,-1,p) for x in range(1,p)}
    for lam in (1,6,18):
        for mu in (1,6,18):
            values=Counter((x+lam*l*inv[x]-y-mu*l*inv[y])%p
                           for l in range(1,p) for x in inv for y in inv)
            assert len({values[r] for r in range(1,p)})==1
            assert values[0]-values[1]==(p*p if lam==mu else 0)-(p+1)
    assert 128*(F(199,300)-(F(606,1000)+F(662,1000))/2)>F(18,5)
    assert F(18,5)>2+F(1,25)
    assert 64*F(2,125)>F(7,125)+F(1,25)
    # A balanced parity subset of the p-local addresses cannot simply
    # be replaced by its mean for a nonzero character.
    left=Counter(range(2,p,2))
    right=Counter({a:F(1,2) for a in range(1,p)})
    difference=[left[t]-right[t] for t in range(p)]
    assert len(set(difference))>1
    print("Exact p=19 nonzero-frequency Gram verified; balanced parity is not uniform in the inverse phase.")


@cache
def cyclo3(n):
    ds={d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i) if d<n}
    v,r=divmod(3**n-1,prod(cyclo3(d) for d in ds))
    assert r==0
    return v


def exact(x,y):
    a,b=divmod(x,y)
    assert b==0
    return a


def d13_diagnostics(stage):
    assert comb(16,1)*comb(10,1)+comb(16,1)*comb(10,2)+comb(16,2)*comb(10,1)==2080
    if stage is None:
        return
    row=json.loads((stage/"inputs/AXES.json").read_bytes())[1]
    stock=[int(x,16)**e for x,e in literal_eval((stage/"inputs/COMPACT_STOCK.txt").read_text())]
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    F0,G=cyclo3(15504),exact(cyclo3(139536),5302369)
    N=exact(S,g*F0*G)
    a=int(row["a_hex"],16)
    b=exact(A,a)
    d=row["q"]*3**row["ell"]*prod(cyclo3(i) for i in row["J"])
    t=exact(S,d)
    K=169*(a*a+d*d)+b*b+t*t
    U=exact(K,26)
    assert U%2**32==337744603 and sha256(format(U,"x").encode()).hexdigest()==row["expected_U_hex_sha256"]
    e,k=exact(d,3**21179*F0),exact(t,3**1431*G)
    assert e*k==N
    e2=exact(e,stock[21]*stock[25])*stock[11]*stock[16]
    k2=exact(N,e2)
    for ee,kk in ((e,k),(e2,k2)):
        E=K0=0
        for f in stock[1:27]:
            sides=(ee%f==0,kk%f==0)
            assert sum(sides)==1
            E+=sides[0]
            K0+=sides[1]
        assert (E,K0)==(16,10)
    assert stock[1]==97 and stock[5]==6529
    r,s=3**7*97,6529
    dd,tt=exact(s*t,r),exact(r*d,s)
    assert dd*tt==S
    W0=isqrt(26*(U-B)-1)
    assert -W0<=b-13*a<=-1 and 1<=tt-13*dd<=W0
    W=K-169*dd**2-tt**2
    assert W-26*A==26*(U-B)-(tt-13*dd)**2>0
    assert all(pow(W,(p-1)//2,p)==1 for p in (37,109)) and gcd(W,13*A)==4
    assert isqrt(W-26*A)**2!=W-26*A
    Q=cyclo3(69768)*cyclo3(11628)
    assert Q.bit_length()==38344 and Q>65*N and gcd(Q,3*S)==1
    # Independently reconstruct in a conservative rectangle even without
    # using the producer's Gauss routine. Recover a residue by Euclid.
    discr=W0**2+52*S
    floor_root=isqrt(discr)
    ceil_root=floor_root+(floor_root**2!=discr)
    dlo=(ceil_root-W0+25)//26
    dhi=(isqrt(1+52*S)-1)//26
    assert dlo<=dd<=dhi
    assert 13*(dlo-1)**2+W0*(dlo-1)<S<=13*dlo**2+W0*dlo
    assert 13*dhi**2+dhi<=S<13*(dhi+1)**2+dhi+1
    R0,H0=3**1431*k,3**21179*e
    R,H=min(R0,t*H0//dlo),min(H0,R0*dhi//t)
    assert 2*R*H<Q
    z=r*pow(s,-1,Q)%Q
    a0,a1,t0,t1=Q,z,0,1
    while a1>R:
        q,a2=divmod(a0,a1)
        a0,a1=a1,a2
        t0,t1=t1,t0-q*t1
    assert (a1,t1)==(r,s) and t1<=H
    assert gcd(Q,r*r-169*s*s)<Q
    print("D13 exact 10/16 owner split for both donors; Euclidean recovery gives the native L² adverse at its unique address.")


def verify(stage):
    with (HERE/"READBACK.tsv").open(newline="") as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    for row in rows:
        raw=(stage/row["stage_path"]).read_bytes()
        assert len(raw)==int(row["bytes"]),row["path"]
        assert sha256(raw).hexdigest()==row["sha256"],row["path"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"],row["path"]
    print(f"{len(rows)} immutable source files matched SHA-256 and Git blob.")
    for n in range(3694,3701):
        d=stage/str(n)
        for line in (d/"SHA256SUMS").read_text().splitlines():
            digest,f=line.split(maxsplit=1)
            assert sha256((d/f.removeprefix("*")).read_bytes()).hexdigest()==digest
        if n in (3697,3700): continue
        receipt="REPLAY.txt" if n==3696 else "receipt.json" if n in (3695,3699) else "replay.out"
        cmd=[sys.executable,"-I","-B"]+(["-O"] if n==3696 else [])+["replay.py"]
        if n in (3695,3699):cmd += [str(stage/"inputs/AXES.json")]
        if n==3695:cmd += [str(stage/"inputs/COMPACT_STOCK.txt")]
        r=subprocess.run(cmd,cwd=d,timeout=180,check=True,capture_output=True)
        assert not r.stderr and r.stdout==(d/receipt).read_bytes(),n
        print(f"{n} {receipt} byte identical sha256={sha256(r.stdout).hexdigest()}")
        if n==3696:
            r=subprocess.run([sys.executable,"-I","-B","independent.py"],cwd=d,timeout=180,check=True,capture_output=True)
            assert not r.stderr
            print(f"{n} published supplemental sha256={sha256(r.stdout).hexdigest()} {r.stdout.decode().strip()}")
    logs=[
        ("CORE_OUTPUT.txt",12,"df21ea771ce45c20bb05fdfc32c321c7c61cced8d78f1c7763c0f9768176ce54"),
        ("NATIVE_OUTPUT.txt",8,"6bfa9b0bc0a42b95be69ef27a4ffaaf95d64af534ca423df13f99d81d433f13f"),
    ]
    for name,count,digest in logs:
        raw=(stage/"3697"/name).read_bytes()
        assert len(raw.splitlines())==count and sha256(raw).hexdigest()==digest
    assert (stage/"3697/prior/CongruenceJoin.lean").read_bytes()==(stage/"lean/UNIFORM/CongruenceJoin.lean").read_bytes()
    print("Lean logs and vendored congruence source matched; kernel replay uses pinned replay.sh.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage",type=Path)
    args=parser.parse_args()
    stage=args.stage.resolve() if args.stage is not None else None
    if stage is not None:
        verify(stage)
    pell_diagnostics()
    gap_diagnostics()
    d13_diagnostics(stage)


if __name__=="__main__":
    main()
