#!/usr/bin/env python3
"""Independent arithmetic checks, plus optional immutable finite replay."""
import argparse
from collections import Counter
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
CORE = "347815bd66cdde555b50af53ff0e4001898827fdb225c257ba46e68072db9eea"
NATIVE = "eab38edd63ae6d931ac3d3273ee91f11880e18be18015c675d5bdc55d4e8ba3b"


def pell_power(j, mod=None):
    """Use the norm ring directly, with no imports from the checked proofs."""
    def mul(z,w):
        x,y = z
        u,v = w
        out = x*u+15*y*v, x*v+y*u
        return out if mod is None else tuple(t%mod for t in out)

    z,w = (1,0),(4,1)
    while j:
        if j % 2:
            z = mul(z,w)
        w = mul(w,w)
        j //= 2
    return z


def unit(j,p,shift):
    x,y = pell_power(j,p*p)
    z = (70*(x+3*y)**2+4-shift) % (p*p)
    assert z > 0 and z % p == 0
    return z//p


def native_53_diagnostic():
    y2,y3 = (pell_power(d)[1] for d in (2,3))
    assert (y2,y3) == (8,63)
    assert pell_power(6,y3) == (1,0)
    assert pell_power(4,y2) == (1,0)
    m = lcm(y2,y3)
    assert pell_power(12,m) == (1,0) and pell_power(6,m) != (1,0)
    assert all(pell_power(j,m) != (1,0) for j in range(1,12))

    p,lam,beta = 4446926947,1424420907,180423872
    h,a = 2223463473,1982023284
    k = lcm(*(2*d for d in (3,47,89,709)))
    J,L = 21303273738657963871406136,58648119272133496437784914
    assert k == 17794482 and J%k == L%k == 0
    assert L%(p*h) == L%(1187*297) == 0
    assert (unit(J,p,6),unit(J,1187,10)) == (1194898582,20)
    assert (unit(J+L,p,6),unit(J+L,1187,10)) == (1194898582,20)
    assert (lam-4)**2 % p == 15 and (7*beta*beta+12*beta+7)%p == 0
    mate = pow(beta,-1,p)
    roots = tuple(pow(lam,2*r+1,p) for r in (a,h-1-a))
    assert roots == (beta,mate)
    E = (p-1)//53
    assert E*53 == p-1
    lamE = pow(lam,E,p)
    assert pow(lamE,53,p) == 1
    assert pow(lamE,7,p) == 3154329335
    assert {pow(b,E,p) for b in roots} == {3062194118,1422630214}
    assert a%27 == 21 and a%11 == 10 and a%53 == 39
    assert (56%53,(h-1-a)%53) == (3,13)
    print("Native #3676: true root meets the 27/11 phase but fails 53; two real depth-one units match.")
    print("LCM adverse: local orders 4 and 6 give 12, and the combined modulus rejects 6.")


def crt(rows):
    x,mod = 0,1
    for a,n in rows:
        common = gcd(mod,n)
        if (a-x)%common:
            return None
        new = n//common
        x += mod*((a-x)//common*pow(mod//common,-1,new)%new)
        mod *= new
    return x


def basis(xs):
    out = []
    for x in sorted(set(xs)):
        if all(x%y for y in out):
            out.append(x)
    return out


def pell_repairs():
    old = [423,1551,4717,95715,26491785,349127236995]
    k0 = lcm(*(2*d for d in (3,5,47,89,709,698471)))
    P = 2107047203
    a23,h23 = 22902687,175587267
    assert (h23//gcd(h23,a23),h23//gcd(h23,h23-1-a23)) == (23,h23)
    assert h23%529 == 0 and a23%23 == 0 and a23%529 != 0

    # Derive rational primitive depth separately by the two trace recurrences.
    def trace(n,s):
        a,b = 2,s
        for _ in range(n):
            a,b = b,s*b-49*a
        return a

    value,rem = divmod(trace(29,56)-trace(29,-12),68)
    assert rem==0 and value%59**2==0 and value%59**3!=0
    assert pell_power(58,59)==(1,0) and pell_power(58,59**2)!=(1,0)
    assert (unit(crt(((8,29),(0,59))),59,6),unit(crt(((20,29),(0,59))),59,6))==(21,30)

    cases = (
        (lcm(k0,46),23,h23,a23,P,207637349933719443449612143817570609040,1897042743),
        (lcm(k0,1058),29,29,8,59,72278574520603742910360000390,21),
    )
    for k,bad,h,a,p,j,u in cases:
        locks = [(56,106),(21,297),(0,211),(0,p),(0,1187)]
        assert crt([(0,k),(a,h),*locks])==j
        assert all(crt([(0,bad*k),(phase,h),*locks]) is None
                   for phase in (a,(-1-a)%h))
        assert (unit(j,211,2),unit(j,p,6),unit(j,1187,10))==(92,u,236)
        print(f"Pell k={k}: depth-one units 92,{u},236; multiplying k by {bad} rejects both new phases.")
    assert tuple(c[0] for c in cases)==(1429326908257530,32874518889923190)

    new = basis(lcm(x,y) for x in old for y in (529,423,1551,4717))
    last = basis(lcm(x,y) for x in new for y in (29,423,1551,4717))
    assert new==[423,1551,4717,50633235,14014154265,184688308370355]
    assert last==[423,1551,4717,1468363815,406410473685,5355960942740295]
    print("Pell panel intersections reproduced; at p=59 rational depth 2 splits into two odd native depths.")


@cache
def cyclo3(n):
    proper = {d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i) if d<n}
    f,r = divmod(3**n-1,prod(cyclo3(d) for d in proper))
    assert r==0
    return f


def d13_diagnostic(stage):
    B,g = 3**92378,3**22610
    A,S = (B-g)//2,(B+g)//2
    C0 = 13*A//g
    m = 37*109
    K = 1097
    if stage is not None:
        row = json.loads((stage/"inputs/AXES.json").read_bytes())[1]
        a = int(row["a_hex"],16)
        d = row["q"]*3**row["ell"]*prod(cyclo3(j) for j in row["J"])
        b,r = divmod(A,a)
        t,s = divmod(S,d)
        full_K = 169*(a*a+d*d)+b*b+t*t
        U,u = divmod(full_K,26)
        assert r==s==u==0 and U%2**32 ==337744603 and full_K%m==K
        assert sha256(format(U,"x").encode()).hexdigest()==row["expected_U_hex_sha256"]
    assert gcd(S,m)==1 and all(C0%p==0 and C0%p**2 for p in (37,109))

    def trace(t):
        return (K-t*t-169*(S*pow(t,-1,m))**2)%m

    source = [t for t in range(m) if gcd(t,m)==1 and trace(t)%109==0]
    assert len(source)==144
    squares = {p:{j*j%p for j in range(1,p)} for p in (37,109)}
    live = {}
    for multiplier in (9,27):
        live[multiplier] = sum(all(trace(multiplier*S*pow(t,-1,m)%m)%p in squares[p]
                                   for p in (37,109)) for t in source)
    assert live=={9:32,27:64}
    assert gcd(C0,9**2-169)==8 and C0%32==16
    assert gcd(C0,27**2-169)==560 and gcd(C0//560,560)==1
    t = next(t for t in source if (t%37,t%109)==(15,103))
    mate = 9*S*pow(t,-1,m)%m
    assert (mate%37,mate%109)==(35,76)
    assert trace(mate)%109==54 and 54 not in squares[109]
    print("D13 independent CRT address counts 32/144 and 64/144 live; unit trace 54 is a signed veto.")
    print("D13 saturation adverse: raw 8 is only part of the complete 2^4 stock.")


def conductor_diagnostic():
    B,P,Y,A=F(2,5),F(7,125),F(1,2),F(1,300)
    N,Yp=B-P,Y-P
    K=(3*N-Yp)/7
    S=2*K
    assert 0<K<S<N
    assert N-K == N-S/2 == 3*N/4+(K+Yp+S-2*N)/4
    assert B+A+N-K==F(199,300) and F(2,3)-F(199,300)==F(1,300)
    assert B+A+F(2,3)-P-Y<F(199,300)
    p,v,c,h = 17,23,233,1
    q=p*v
    a,j = c%p,c//p
    cp = pow(p,-1,v)
    x = -24*h*pow(v*a,-1,p)%p
    y = -24*h*cp*cp*pow(j+a*cp,-1,v)%v
    actual = -24*h*pow(c,-1,q)%q
    assert (x*v+y*p)%q==actual and (x,y)==(11,9)
    assert y*p%q!=actual
    assert (x*v+y*p*p)%q!=actual
    print("Squarefree CRT adverse: dropping the constant mod-p phase or one inverse p at v changes the phase.")


def verify(stage):
    with (HERE/"READBACK.tsv").open(newline="") as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    for row in rows:
        raw=(stage/row["stage_path"]).read_bytes()
        assert len(raw)==int(row["bytes"]),row["path"]
        assert sha256(raw).hexdigest()==row["sha256"],row["path"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"],row["path"]
    print(f"{len(rows)} immutable source files matched SHA-256 and Git blob.")
    for n in range(3688,3694):
        d=stage/str(n)
        for line in (d/"SHA256SUMS").read_text().splitlines():
            dig,name=line.split(maxsplit=1)
            assert sha256((d/name.removeprefix("*")).read_bytes()).hexdigest()==dig
        if n in (3688,3692):
            continue
        cmd=[sys.executable,"-I","-B"]+(["-O"] if n in (3689,3693) else [])+["replay.py"]
        expected="REPLAY.txt" if n in (3689,3693) else "replay.out"
        if n==3690:
            expected="receipt.json"
            cmd += [str(stage/"inputs/AXES.json"),str(stage/"inputs/COMPACT_STOCK.txt")]
        run=subprocess.run(cmd,cwd=d,check=True,capture_output=True,timeout=180)
        assert run.stderr==b"" and run.stdout==(d/expected).read_bytes(),n
        print(f"{n} {expected} byte identical sha256={sha256(run.stdout).hexdigest()}")
    for name,count,hash_ in (("CORE_OUTPUT.txt",9,CORE),("NATIVE_OUTPUT.txt",15,NATIVE)):
        log=(stage/"3688"/name).read_bytes()
        assert len(log.splitlines())==count and sha256(log).hexdigest()==hash_
    for tag,name in (("FAMILY","MatrixPowerLift.lean"),("NATIVE","NativePellOrder.lean")):
        assert (stage/"3688"/"prior"/name).read_bytes()==(stage/"lean"/tag/name).read_bytes()
    print("Lean log bytes and both vendored source files checked; kernel replay uses pinned replay.sh.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage",type=Path,help="verified sources at READBACK.tsv stage_path locations")
    args=parser.parse_args()
    stage=args.stage.resolve() if args.stage is not None else None
    if stage is not None:
        verify(stage)
    native_53_diagnostic()
    pell_repairs()
    d13_diagnostic(stage)
    conductor_diagnostic()


if __name__=="__main__":
    main()
