#!/usr/bin/env python3
"""Exact independent diagnostics and an optional immutable finite replay."""
import argparse
import csv
from fractions import Fraction as F
from functools import cache
from hashlib import sha1, sha256
import json
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
RECEIPTS = {3701:"replay.out",3702:"receipt.json",3703:"REPLAY.txt",
            3706:"receipt.json",3707:"receipt.txt"}


def gap():
    B,P,G,R,L = F(2,5),F(7,125),F(21,100),F(67,500),F(1,3)
    assert P+G+R==B and R+P/2-L/2==-F(7,1500)
    assert max(F(17,30),B+3*(B-P)/4)==F(329,500)
    assert max(F(17,30),B+3*(B-G)/4)==F(17,30)
    assert max(F(17,30),B+3*(B-P-G)/4)==F(17,30)
    assert F(2,3)-F(329,500)==F(13,1500)

    # Construct a lifted, not necessarily native, determinant row
    # independently. Both sheet representations have the same address.
    p,g,r=7,11,17
    q=p*g*r
    sheets=(36504,5*36504)
    assert all(gcd(w,q)==1 for w in sheets)
    c=1+2*sheets[1]
    while gcd(c,q)>1:
        c+=sheets[1]
    native=(-24*pow(c,-1,q))%q
    for s in (p,g,p*g):
        u=q//s
        for t in range(-s,s+1):
            b=native+t*u
            D=exact(b*c+24,u)*pow(c,-1,s)%s
            assert D==t%s
            for W in sheets:
                b0=b%W
                t_actual=exact(b-b0,W)
                t_q=(-24*pow(c,-1,q)-b0)*pow(W,-1,q)%q
                j=exact(t_q-t_actual,u)%s
                for A in (0,1,s-2):
                    assert (-A*W*r*r*j)%s==(A*r*r*D)%s
    # Inclusion-exclusion in additive exponent space. Each complete
    # nontrivial character sum is zero, including on each proper subgroup.
    for t in range(p*g):
        average=(int(t==0)-F(int(t%p==0),g)-F(int(t%g==0),p)+F(1,p*g))
        # The indicator terms refer to the sums over frequencies divisible
        # by g and by p respectively.
        closed=F((p*int(t%p==0)-1)*(g*int(t%g==0)-1),p*g)
        assert average==closed
    assert F((p-1)*(g-1),p*g)>0
    print("Gap-24: exact lift phases agree across two unit sheets and all tested addresses; the joint-unit native coefficient is nonzero.")


def pell(j,m):
    x,y,a,b=1,0,4,1
    while j:
        if j&1:
            x,y=(x*a+15*y*b)%m,(x*b+y*a)%m
        a,b=(a*a+15*b*b)%m,(2*a*b)%m
        j>>=1
    return x,y


def unit(j,p,s):
    x,y=pell(j,p*p)
    z=(70*(x+3*y)**2+4-s)%(p*p)
    assert z and z%p==0
    return z//p


def pell_controls():
    B=27*5*529*29*709
    Q=19*31*15467
    D=[27,5,529,29,709]
    assert B==1468363815 and Q==9110063
    fail=[423,1551,4717,B*Q*53,B*Q*89]
    assert fail==[423,1551,4717,708975003663228285,1190542930679760705]
    assert all(x%y for x in fail for y in fail if x!=y)
    pr=8723387
    h=3*47*15467
    a=1881405
    assert a%47==42 and a%3==0 and h//gcd(h,a)==47*15467
    assert pell(2*h,pr)==(1,0)
    assert all(pell(2*h//d,pr)!=(1,0) for d in (3,47,15467))
    k=lcm(*(2*d for d in D+[19,31,89]))
    j=716863347175685303163047689563390
    assert k==153946199092230 and j%k==0
    assert (j%106,j%h,j%141)==(56,a,42)
    assert [unit(j,p,s) for p,s in ((211,2),(pr,6),(283,10))]==[92,8276120,122]
    bad=36830692343
    old_h=18415346172
    old_a=9403581024
    assert old_h//gcd(old_h,old_a)==47
    assert (old_a%47,(-1-old_a)%47)==(0,46)
    assert unit(106775760469311208666815633609693300,bad,6)==23408662017
    assert [unit(j,59,6) for j in (472,1180,472+3422,1180+3422)]==[21,30,21,30]
    print("Pell: verified exact 47 alignment, older genuine odd-depth 47 obstruction, and p=59 terminal residues.")


def exact(x,y):
    a,b=divmod(x,y)
    assert b==0
    return a


@cache
def cyclo3(n):
    proper={d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i) if d<n}
    return exact(3**n-1,prod(cyclo3(d) for d in proper))


def digest_int(x):
    return sha256(format(x,"x").encode()).hexdigest()


def adjacent_euclid(z,m):
    # Remainders and multipliers of z, generated as vectors with
    # the division steps applied by tuple subtraction.
    first,second=(m,0),(z%m,1)
    cap=2**((m.bit_length()+1)//2)
    while second[0]>cap:
        quotient=first[0]//second[0]
        first,second=second,tuple(x-quotient*y for x,y in zip(first,second))
    assert abs(first[0]*second[1]-first[1]*second[0])==m
    return first,second


def d13(stage):
    anchor=json.loads((stage/"inputs/AXES.json").read_bytes())[1]
    receipt=json.loads((stage/"3706/receipt.json").read_bytes())
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    m=exact(13*A,g)
    a=int(anchor["a_hex"],16)
    b=exact(A,a)
    d=anchor["q"]*3**anchor["ell"]*prod(cyclo3(j) for j in anchor["J"])
    t=exact(S,d)
    K=169*(a*a+d*d)+b*b+t*t
    U=exact(K,26)
    assert U%2**32==337744603 and digest_int(U)==anchor["expected_U_hex_sha256"]
    dg,tg=exact(6529*t,212139),exact(212139*d,6529)
    ag,bg=exact(a,53923)*68477,exact(b,68477)*53923
    UG=exact(169*(ag*ag+dg*dg)+bg*bg+tg*tg,26)
    assert dg*tg==S and ag*bg==A and UG%2**32==555970075 and UG!=U
    W=isqrt(26*(U-B)-1)
    assert -W<=bg-13*ag<0 and 0<tg-13*dg<=W
    wf,wg=K-169*d*d-t*t,K-169*dg*dg-tg*tg
    assert m.bit_length()==110583 and gcd(m,3*S)==1 and m%169==0
    assert wg-26*A>0 and isqrt(wg-26*A)**2!=wg-26*A
    assert gcd(wg,13*A)==4
    assert all(pow((wg+sg*26*A)%p,(p-1)//2,p)==1 for p in (37,109) for sg in (-1,1))

    e=exact(d,3**21179*cyclo3(15504))
    k=exact(t,3**1431*exact(cyclo3(139536),5302369))
    R0,H0=3**1431*k,3**21179*e
    R,H=min(R0,52*H0),min(H0,4*R0//13)
    iv=pow(d*d,-1,m)
    for label, trace, z, f, g0 in (
        ("F_equal_centre",wf,t*t*iv,169,1),
        ("F_adverse_centre",wg,169*dg*dg*iv,212139**2,6529**2),
    ):
        limits=[]
        for u,v in adjacent_euclid(z,m):
            assert (u-v*z)%m==0
            c=(g0*v,-(f*v+g0*u),f*u)
            scale=abs(c[0])*R*R*H*H
            base=sum(abs(ci)*Ri for ci,Ri in zip(c,(R**4,R*R*H*H,H**4),strict=True))
            radius=(m-1-base)//scale
            assert base+scale*radius<m<=base+scale*(radius+1)
            limits.append(radius)
        radius=min(limits)
        row=receipt["bands"][label]
        assert row["trace_residue_sha256"]==digest_int(trace%m)
        assert row["radius_sha256"]==digest_int(radius)
        assert row["address_count_sha256"]==digest_int(2*radius+1)
        if label=="F_equal_centre": first_radius=radius
        else: second_radius=radius
    offset=(wg-wf)*iv%m
    offset=min(offset,m-offset)
    assert offset.bit_length()==110581 and offset>first_radius+second_radius
    assert t%13!=0 and gcd(13,m)==13
    print("D13: regenerated both F-band radii and disjointness; authenticated distinct own-U G control still fails at fixed U.")


def verify(stage):
    with (HERE/"READBACK.tsv").open(newline="") as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    for row in rows:
        raw=(stage/row["stage_path"]).read_bytes()
        assert len(raw)==int(row["bytes"]),row["path"]
        assert sha256(raw).hexdigest()==row["sha256"],row["path"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"],row["path"]
    print(f"{len(rows)} immutable source files matched SHA-256 and Git blob.")
    for n in range(3701,3708):
        d=stage/str(n)
        for line in (d/"SHA256SUMS").read_text().splitlines():
            digest,f=line.split(maxsplit=1)
            assert sha256((d/f.removeprefix("*")).read_bytes()).hexdigest()==digest
        if n not in RECEIPTS: continue
        expected=RECEIPTS[n]
        cmd=[sys.executable,"-I","-B"]+(["-O"] if n==3703 else [])+["replay.py"]
        if n in (3702,3706): cmd += [str(stage/"inputs/AXES.json")]
        r=subprocess.run(cmd,cwd=d,timeout=180,check=True,capture_output=True)
        assert not r.stderr and r.stdout==(d/expected).read_bytes(),n
        print(f"{n} {expected} byte identical sha256={sha256(r.stdout).hexdigest()}")
    for name, count, value in (
        ("CORE_OUTPUT.txt",12,"d3766ecdf4cf50f7f3f82c3044a532e1539c162428ea10f1f4468b32260c94e2"),
        ("NATIVE_OUTPUT.txt",7,"af397d047bf428d0e22f67210c8f75052e01dc891b6cde2be7df05e3c1a11166"),
    ):
        raw=(stage/"3705"/name).read_bytes()
        assert len(raw.splitlines())==count and sha256(raw).hexdigest()==value
    print("Lean receipt bytes matched; kernel build uses pinned replay.sh.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage",type=Path)
    args=parser.parse_args()
    stage=args.stage.resolve() if args.stage is not None else None
    if stage is not None:
        verify(stage)
    gap()
    pell_controls()
    if stage is not None:
        d13(stage)


if __name__=="__main__":
    main()
