#!/usr/bin/env python3
"""Verify the exact Wave 292 s=76 and s=75 joint-head rows."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import ceil, floor, isqrt, prod
from pathlib import Path
from runpy import run_path
import re

args = ArgumentParser(description=__doc__)
args.add_argument("root", nargs="?", type=Path, default=Path.cwd())
args.add_argument("--scores", type=Path, help="Optional pinned #2060 base slice JSON")
ROOT = args.parse_args().root.resolve()
WAVES = ROOT/"a303656-codex-audit/updates"
FAMILY = WAVES/"wave-292"
PREVIOUS = ROOT/"A303656_Wave461_joint_head.py"
HEAD_OLD, HEAD_NEW = 224201585006408, 224201493278458
EXPECTED = {
    76: (18889465931478580854784,137438508529,41231333025,31,18,
         9915079,9801061,224201594807471,224201503079521),
    75: (9444732965739290427392,97183698049,29154879504,31,17,
         16999450,12980616,224201597987026,224201506259076),
}
SEED = (7,19,31,11,71)
REFUND = (43,127,883,211,631,271,379)


def pinned(path,digest):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==digest,path
    return raw.decode()


def log_bounds(x):
    """Independent rational interval, unit atanh expansion and power of two."""
    x=F(x)
    k=x.numerator.bit_length()-x.denominator.bit_length()
    u=x/F(2)**k
    if u<1:
        k-=1
        u*=2
    assert 1<=u<2

    def unit(y):
        t=(y-1)/(y+1)
        low=sum((2*t**j/j for j in range(1,64,2)),F())
        return low,low+2*t**65/(65*(1-t*t))

    l,h=unit(u)
    l2,h2=unit(F(2))
    return l+min(k*l2,k*h2),h+max(k*l2,k*h2)


def nth_upper(n,k):
    lo,hi=0,1<<((n.bit_length()+k-1)//k)
    while lo+1<hi:
        m=(lo+hi)//2
        if m**k>=n:
            hi=m
        else:
            lo=m
    assert (hi-1)**k<n<=hi**k
    return hi


def raw_power_depth(p,Z,H3,H5):
    power,e=1,0
    while power*p<=Z:
        power*=p
        e+=1
    assert power<=Z<power*p and e>=1
    # Check exact first-omitted order by prime factors of its Euler group.
    modulus=power*p
    phi=(p-1)*power
    assert p in (5,17)
    for b in ((3,) if p==5 else (3,5)):
        assert pow(b,phi,modulus)==1
        assert pow(b,phi//2,modulus)!=1 and pow(b,phi//p,modulus)!=1
    assert phi>F(4,5)*Z>max(H3,H5)
    return e


def exact_guards(s,previous):
    Z,H3,H5,d5,d17,bt,_,_,_=EXPECTED[s]
    assert Z==2**(s-2) and Z>=max(40000,3**31,2**55)
    assert H3==isqrt(isqrt(Z))**2 and H5==isqrt(isqrt(9*Z//100))**2
    assert H3**2*10**6>=999**2*Z and H5**2*10**6>=299**2*Z
    assert H3**2<=Z and H5**2<=F(9,100)*Z
    assert (raw_power_depth(5,Z,H3,H5),raw_power_depth(17,Z,H3,H5))==(d5,d17)
    low=[p for p in range(7,35802,4) if all(p%k for k in range(2,isqrt(p)+1))]
    assert len(low)==1913 and set(SEED+REFUND)<=set(low)
    m0=216*prod(low)
    assert prod(SEED)*216==695533608 and m0%(216*prod(SEED+REFUND))==0
    # q_Z contains m0, and the enlarged signed projection has precisely
    # these extra small parts. The raw modulus contains all retained powers.
    assert (64//8)*5*17==680 and (2*680*m0).bit_length()==25820
    assert s-2>=7 and Z>=216

    L,U=log_bounds(Z)
    l2,u2=log_bounds(2)
    K=F(167,500)*H3**2+F(49,100)*H5**2
    C0=F(693147,10**6)*2**s
    assert 38<L<=U<52 and l2>F(693147,10**6)
    assert F(1,420*38)+F(1,2**55)<F(1,10**4)
    assert F(10001,10000)+F(51,50)*(F(1,2**27)+F(76,2**36))<F(1001,1000)
    slack=C0/2-F(1001,1000)*Z-K-230*u2
    inflation=K/((Z-1)*L)
    assert slack>0 and 0<inflation<F(1,100)
    c0=F(99,100)*C0
    ap=2**(s-13)-(4*60011+400)
    assert ap>0 and c0>Z/2 and c0>2*U+140 and c0*c0>9*Z
    assert F(3,4)+F(1003,4004)*F(99,100)+F(2,4096)+F(2,16384)<F(8191,8192)
    assert 2**s>256                  # a symbolic onset exceeds 2^256
    assert 2**128> (10**18+1)        # ample normalization room
    # At every real onset obeying the guards, Q/sqrt(X)<2^-230. A
    # bounded periodic head costs at most Q/N_X <= 2Q/X; this is
    # below 2^-220. The count-to-length error is <= 1/(2N_X).
    assert 2*F(1,2**230)<F(1,2**220)
    assert 2*F(1,2**128)<F(1,10**18)

    a,b=F(91,100)*c0,F(621,1000)*c0
    assert b/(a-3)<=F(137,200) and (a-3)/b>F(35,24)
    assert (b/(b-1))**6<F(101,100)
    assert F(1,5)*b/(b-1)<F(9,20) and F(141,1700)*b/(b-1)<F(27,40)
    lf,hf=log_bounds(4)
    act=[]
    for base,lo in ((3,a),(5,b)):
        pl,pu=log_bounds(base)
        assert (c0-hf)/pu>lo+4
        aa=floor((F(99,100)*2**s*l2-hf)/pu)
        bb=floor((F(99,100)*2**s*u2-lf)/pl)
        assert aa==bb
        act.append(aa+1)

    A=previous["A"]
    beta=previous["BETA"]
    w=F(13,100)
    assert 0<beta<w and A>1
    for kappa in (1,2):
        # Exercise both branches at this exact floor multiplier, with
        # extremizers of the same conditional second-moment cone.
        for mass in (F(1,100),F(1)):
            B=A*mass+beta
            z=max(w/kappa,B)
            p0=1-mass/B
            loss=p0+(mass/B)*max(0,1-B/z)**2
            assert loss==p0+(mass/B)*max(0,1-kappa*B/w)**2
    tail_upper=nth_upper(ceil(F(10**270,Z**7)),9)
    assert (tail_upper-1)**9*Z**7<10**270<=tail_upper**9*Z**7
    BQ=ceil((F(21,10)*F(tail_upper,10**30)+F(11,Z))*10**24)
    assert BQ==bt
    print("direct guards",s,"retained depths",(d5,d17),
          "log slack floor",floor(slack),"AP spare bits",ap,
          "inflation ceiling x10^12",ceil(inflation*10**12))
    print("literal onset exponent lengths",s,*act,"tail ceiling x10^24",BQ)


def phase_normalization():
    # Endpoint identity is valid at any integer part m; two copies
    # of shift 28 are literal exponent labels and each keeps its floors.
    shifts=(2,28,28,81)
    assert 3**3+5**0==3**1+5**2==28
    for m,tau in product((100,401),(F(0),F(1,4),F(1,2),F(3,4))):
        X=m+tau
        N=floor(2*X)-floor(X)
        assert N==m+floor(2*tau) and abs(N-X)<=F(1,2)
        assert all(floor(2*X-h)-floor(X-h)==N and
                   (2*X-h)-(X-h)==X for h in shifts)
    print("two shifted endpoints and unchanged integer denominator, including duplicate 28")


def scalar_rows():
    file=FAMILY/"window_family.py"
    source=pinned(file,"e0554461d2ae9f709543a3c8f5cd8ae65e32e2b260c52bef70091f9567039dc3")
    receipt=pinned(FAMILY/"receipts/windows.txt",
        "aa5d935c2138b19eff5ca8bb3cad8072ed8fb7ca5784770481d85d95497494bd")
    rows={int(z[0]):tuple(z[1:]) for row in receipt.splitlines() if (z:=row.split())}
    for s,(Z,H3,H5,_,_,bt,p,old,new) in EXPECTED.items():
        assert rows[s]==tuple(map(str,(Z,H3,H5,F(bt,10**24),p,old)))
        assert new<old and old-new==91_727_950
    old="for s in range(57,78):"
    assert source.count(old)==1
    source=source.replace(old,"for s in (76,75):")
    old='''        if s in checks: assert other["cap"]==checks[s], (s,other["cap"],checks[s])
        print(s,Z,H3,H5,bh,value,other["cap"],flush=True)'''
    new='''        z0,h30,h50,d5,d17,bt,pay,baseline,target=EXPECTED[s]
        assert (Z,H3,H5,bh,value,other["cap"])==(z0,h30,h50,F(bt,10**24),pay,baseline)
        def rows_from(log):
            return [int(x) for x in re.search(r"\\[([0-9, ]+)\\]",log).group(1).split(",")]
        assert rows_from(sink.getvalue())==other["ticks"]
        assert int(sink.getvalue().split()[-1])==baseline
        assert ns["BASE"]==nt["BASE"]==HEAD_OLD
        ns["BASE"]=nt["BASE"]=HEAD_NEW
        with contextlib.redirect_stdout(io.StringIO()) as smoke:
            p=ns["gate"](s,Z,j3,j5)
        with contextlib.redirect_stdout(io.StringIO()):
            q=nt["run"](s,Z,H3,H5,BH=bh,assert_default=False)
        ns["BASE"]=nt["BASE"]=HEAD_OLD
        assert p==q["payment"]==pay and q["ledger"]==other["ledger"]
        assert (q["cs"],q["t"])==(other["cs"],other["t"])
        assert q["t"]==F(8,225)*F(13,100)/q["cs"]
        assert rows_from(smoke.getvalue())==q["ticks"]==other["ticks"]
        assert int(smoke.getvalue().split()[-1])==q["cap"]==target
        print("both original ledgers, s",s,"row ceilings",q["ticks"],"one payment",pay,
              "two reserves",2,"strict numerator",target,"old",baseline,
              "split constant",q["cs"],"absolute floor",q["t"])'''
    assert source.count(old)==1
    env={"__name__":"audit","__file__":str(file),"EXPECTED":EXPECTED,
         "HEAD_OLD":HEAD_OLD,"HEAD_NEW":HEAD_NEW,"re":re}
    exec(compile(source.replace(old,new),str(file),"exec"),env)
    env["gates"]()


if __name__=="__main__":
    pinned(PREVIOUS,"63b805e31b18014465d7efd0281799b9f8b471ca603cb18689d3ab60c3042ab3")
    previous=run_path(str(PREVIOUS))
    assert (previous["OLD_HEAD"],previous["NEW_HEAD"])==(HEAD_OLD,HEAD_NEW)
    previous["seed_control"]()
    previous["head_and_cone"]()
    for s in (76,75):
        exact_guards(s,previous)
    phase_normalization()
    scalar_rows()
