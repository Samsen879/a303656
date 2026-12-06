#!/usr/bin/env python3
"""Python-only coverage check for the scoped #3460/#3480/#3434 union."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from hashlib import sha256
from json import dumps,loads
from math import gcd,isqrt
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
FIXTURE_PIN = '59ce00f6e214f7eb83ea044e288ffd41a6e1cdf1f29690de9043eab036ab91bd'
P,QMOD,ELL,TAG,CAP = 53,4297,47,1964,6
WIDTH = P*ELL
PMOD = P**CAP
RES_MOD = PMOD*QMOD*ELL
Q_CLASSES = [1141,2107,2190,3156]
CLOSED_3460 = {
    1964: Q_CLASSES,
    1972: [598,1728,2569,3699],
    2333: [685,1841,2456,3612],
    2887: [57,1167,3130,4240],
}
P_CLASSES = [2,13,40,51]
DEEP_ROOTS = [15011514945,18719934231,3444426898,7152846184]
INPUTS = {
    "receipt.json": "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "export_f34.py": "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e",
    "upstream-3337-receipt.json": "0ef84c53bde3ca6b0e13d87ec3c965efa4201e8d5dbea47683494a55a9e8ad5c",
    "pinned-parent.json": "5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c",
}

def encode(obj):
    return (dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode()

def hashint(n):
    return sha256(format(n,"x").encode()).hexdigest()

def pin(raw,digest):
    if sha256(raw).hexdigest() != digest:
        raise ValueError("Incorrect source digest")
    return raw



SOURCE_PINS = {
    "source3434.py": "486171e5296849ffcd46e5031e7ba499592875cebd5f52512c591bef5c8242bd",
    "source3460.py": "9ec81c2a91fdaad5ebaa45e8e7a694d1544486b3fb08909d17e4a3f8e69a6059",
    "suffix3460.cpp": "717a0f36dddefde3a3b7ea20d511cc456d668f361219720a6887f6591ec20ee6",
    "source3480.py": "a517c95dc6d4b33e39306b2dd027aaa09ab66de1d365ef5fe560e677da492aa3",
    "fixture3480.json": "292d6c77e62d7005fd29203481544a854a6176eaeeccab88c9e6b22cdb6ce5b3",
    "receipt3480.json": "0508b180d6deb462cf5fb5b7ba35b85afc54ae9765fc735d6aac522504f7a7aa",
}

def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def square_unit(x,p):
    return pow(x,(p-1)//2,p)==1

def profile(x,p,h):
    r = x%(p**h)
    if not r:
        return h,0
    v = 0
    while r%p==0:
        r//=p
        v+=1
    return v,r%p

def route(x,p,h):
    v,a = profile(x,p,h)
    if v==h:
        return h
    if v>0 and v%2==0 and square_unit(a,p):
        return v
    return None

def exhaust_profiles(p,h):
    assert prime(p) and p%2==1 and h>=2 and h%2==0
    # These are all profiles of squares with p dividing the square.
    possible = {(h,0)}|{(2*v,(a*a)%p) for v in range(1,h//2) for a in range(1,p)}
    seen = {}
    for v in range(1,h+1):
        for a in ([0] if v==h else range(1,p)):
            z = a*p**v
            assert profile(z,p,h)==(v,a)
            r = route(z,p,h)
            assert (r is not None)==((v,a) in possible)
            if r is not None:
                assert r==v
                seen[r] = seen.get(r,0)+1
    assert route(0,p,h)==h and route(1,p,h) is None
    return seen

def poly(f,u,mod):
    return (f["C"]*u*u-(f["V"]-f["K"]*u*u)**2)%mod

def lower(f,u,mod):
    return (f["S"]*u*u-(f["V"]-f["K"]*u*u)**2)%mod

def deriv(f,u):
    return (2*f["C"]*u+4*f["K"]*u*(f["V"]-f["K"]*u*u))%P

def lift_levels(f):
    assert all(map(prime,(P,QMOD,ELL))) and f["K"]%P and f["K"]%QMOD
    assert [deriv(f,r) for r in P_CLASSES]==[10,41,12,43]
    assert all(poly(f,u,P)==0 and square_unit(lower(f,u,P),P) for u in P_CLASSES)
    subgroup={pow(361,j,QMOD) for j in range(12)}
    assert len(subgroup)==12 and pow(361,12,QMOD)==1 and square_unit(361,QMOD)
    admissible={x for x in subgroup if all(square_unit(y,QMOD)
                for y in (f["S"]-x,f["C"]-x,x+4*f["K"]*f["V"]))}
    assert admissible==CLOSED_3460.keys()
    # Each checked quartic has four distinct roots; no scan over q.
    assert len({u for roots in CLOSED_3460.values() for u in roots})==16
    for tag,roots in CLOSED_3460.items():
        assert len(roots)==4 and all(
            0<u<QMOD and ((f["V"]-f["K"]*u*u)**2-tag*u*u)%QMOD==0 for u in roots)
    levels = {1:P_CLASSES}
    for j in range(1,CAP):
        step=P**j
        roots=[]
        for r in levels[j]:
            z=poly(f,r,step*P)
            assert z%step==0
            digit=(-z//step)*pow(deriv(f,r),-1,P)%P
            roots.append(r+step*digit)
        assert all(poly(f,r,step*P)==0 for r in roots)
        levels[j+1]=roots
    assert levels[2]==[2652,2610,199,157] and levels[CAP]==DEEP_ROOTS
    return levels

def first_in(a,step,r,m):
    return a+step*((r-a)*pow(step,-1,m)%m)

def clipped(a,b,step,r,m):
    z=first_in(a,step,r,m)
    d=step*m
    n=(b-z)//d+1
    assert a-d<z<=b and n>0 and z+d*(n-1)<=b<z+d*n
    return z,d,n

def unit47(f):
    values = [r for r in range(1,ELL) if square_unit(poly(f,r,ELL),ELL)
              and square_unit(lower(f,r,ELL),ELL)]
    assert values==[4,10,14,15,32,33,37,43]
    return values

def mask(f,r,depth,a,stride,U47):
    m=P**depth
    assert (a-r)%m==stride%m==0 and gcd(stride,ELL)==1
    z=poly(f,r,m*P)
    assert z%m==0
    b=deriv(f,r)
    lead0=(z//m+b*((a-r)//m))%P
    slope=b*(stride//m)%P
    pinv=pow(slope,-1,P)
    einv=pow(stride,-1,ELL)
    pclasses=[(x-lead0)*pinv%P for x in range(1,P) if square_unit(x,P)]
    eclasses=[(x-a)*einv%ELL for x in U47]
    result=sorted(first_in(x,P,y,ELL) for x in pclasses for y in eclasses)
    assert len(set(result))==len(result)==208 and 0<=result[0]<=result[-1]<WIDTH
    return result

def bounds(mask_,lo,hi):
    starts = [lo+(j-lo)%WIDTH for j in mask_]
    ends = [hi-(hi-j)%WIDTH for j in mask_]
    assert max(starts)<=hi and min(ends)>=lo
    return sum((hi-x)//WIDTH+1 for x in starts),min(starts),max(ends)

def ledgers(f):
    R=lift_levels(f)
    U47=unit47(f)
    two,four,deep={},{},{}
    for r in R[2]:
        a,c,n = clipped(f["L"],f["U"],f["D"],r,P**2)
        step=c*QMOD
        J=mask(f,r,2,a,step,U47)
        inverse=pow(c*WIDTH,-1,QMOD)
        maxmu=max((s-a)*inverse%QMOD for qs in CLOSED_3460.values() for s in qs)
        common=((n-1-WIDTH*maxmu)//QMOD+1)//(16*WIDTH)
        assert common>0
        for s in Q_CLASSES:
            mu=(s-a)*inverse%QMOD
            origin=a+c*WIDTH*mu
            lo,hi=-(WIDTH*mu//QMOD),(n-1-WIDTH*mu)//QMOD
            assert -WIDTH<lo<=0 and origin%QMOD==s
            cnt,_,_=bounds(J,lo,hi)
            end=common*16*WIDTH
            assert end<=hi+1
            leading=sum(j-WIDTH>=lo for j in J)
            trailing=sum(max(0,(hi-j)//WIDTH-common*16+1) for j in J)
            assert cnt==common*16*len(J)+leading+trailing
            two[(r,s)]=(origin,step,lo,hi,J,cnt)
    for r in R[4]:
        a,c,n0 = clipped(f["L"],f["U"],f["D"],r,P**4)
        for s in Q_CLASSES:
            b,step,n=clipped(a,a+c*(n0-1),c,s,QMOD)
            assert f["L"]<=b and f["U"]<b+step*n
            J=mask(f,r,4,b,step,U47)
            cnt,ilo,ihi=bounds(J,0,n-1)
            four[(r,s)]=(b,step,n,J,cnt,b+step*ilo,b+step*ihi)
    for r in R[CAP]:
        a,c,n=clipped(f["L"],f["U"],f["D"],r,PMOD)
        assert n==1072811
        deep[r]=(a,c,n)
    return R,U47,two,four,deep

def admitted(f,u):
    E=f["E"]
    return (f["L"]<=u<=f["U"] and (u-f["L"])%f["D"]==0
            and f["elo"]<=E*u<=f["ehi"] and E*u%32==17)

def locally_routed(f,u,U47):
    if u%QMOD not in Q_CLASSES or u%ELL not in U47:
        return None
    if not square_unit(lower(f,u,P),P):
        return None
    return route(poly(f,u,PMOD),P,CAP)

def locate(f,u,cert):
    R,U47,two,four,deep=cert
    if not admitted(f,u):
        return None
    depth=locally_routed(f,u,U47)
    if depth==2:
        r=u%(P**2)
        a,d,lo,hi,J,_=two[(r,u%QMOD)]
        i,rem=divmod(u-a,d)
        assert rem==0 and lo<=i<=hi and i%WIDTH in J
        return "3460",i
    if depth==4:
        r=u%(P**4)
        a,d,n,J,_,_,_=four[(r,u%QMOD)]
        i,rem=divmod(u-a,d)
        assert rem==0 and 0<=i<n and i%WIDTH in J
        return "3480",i
    if depth==CAP:
        a,d,n=deep[u%PMOD]
        i,rem=divmod(u-a,d)
        assert rem==0 and 0<=i<n
        return "3434",i
    return None

def points(f,cert):
    R,U47,two,four,deep=cert
    a,d,lo,_,J,_=two[(R[2][0],Q_CLASSES[0])]
    lower2=a+d*min(lo+(j-lo)%WIDTH for j in J)
    a,d,n,J,_,_,last4=four[(R[4][0],Q_CLASSES[0])]
    outside4=a+d*min(n+(j-n)%WIDTH for j in J)
    base,step,_=deep[R[CAP][0]]
    base=first_in(base,step,Q_CLASSES[0],QMOD)
    deeper=first_in(base,step*QMOD,U47[0],ELL)
    odds=[]
    for v in (3,5):
        r=R[v][0]
        pp=P**v
        digit=(1-poly(f,r,pp*P)//pp)*pow(deriv(f,r),-1,P)%P
        a=first_in(f["L"],f["D"],r+pp*digit,pp*P)
        d=f["D"]*pp*P
        b=first_in(a,d,Q_CLASSES[0],QMOD)
        odds.append(first_in(b,d*QMOD,U47[0],ELL))
    return dict(depth_two=lower2,depth_four_last=last4,zero_residue=deeper,
                odd_three=odds[0],odd_five=odds[1],outside_depth_four=outside4)

def read_sources():
    return {n:pin((HERE/n).read_bytes(),h) for n,h in SOURCE_PINS.items()}

def match_sources(f,cert,src):
    for name in ("source3434.py","source3460.py","source3480.py"):
        assert all(h.encode() in src[name] for n,h in INPUTS.items()
                   if n!="upstream-3337-receipt.json")
        assert ("RECEIPT_DIGEST".encode() in src[name]
                or INPUTS["upstream-3337-receipt.json"].encode() in src[name])
    prior=loads(src["fixture3480.json"])
    keys=("key","state","owner","phase","stock","L","U","D","E","elo","ehi","quotient_sha256")
    assert all(f[k]==prior[k] for k in keys)
    assert 1<f["L"]<=f["U"]
    assert all(f[k]%(P**5*QMOD*ELL)==prior[k] for k in ("S","C","K","V"))
    _,_,two,four,deep=cert
    assert sum(row[-1] for row in two.values())==2631908423
    assert sum(row[-1] for row in deep.values())==4*1072811
    receipt=loads(src["receipt3480.json"])
    M=int(f["stock"],16)
    assert (receipt["phase"],receipt["depth"],receipt["count"],receipt["gcd"])==(TAG,4,936943,1)
    rows={(r["root"],r["qclass"]):r for r in receipt["rows"]}
    assert len(receipt["rows"])==len(rows)==len(four)==16 and rows.keys()==four.keys()
    total,count=1,0
    for key,(a,d,n,_,cnt,lo,hi) in four.items():
        r=rows[key]
        assert (r["first"],r["step"],r["n"],r["count"],r["physical_u_inclusive"])==(a,d,n,cnt,[lo,hi])
        val=int(r["residue"],16)
        assert r["gcd"]==gcd(val,M)==1
        total=total*val%M
        count+=cnt
    assert count==receipt["count"] and total==int(receipt["residue"],16)
    assert gcd(M,P*QMOD*ELL)==1
    return dict(depth_two_sum=2631908423,depth_four_sum=count,deep_source_sum=4*1072811)

def derive(path):
    if path.is_dir():
        raw={n:(path/n).read_bytes() for n in INPUTS}
    else:
        raw={n:s.encode() for n,s in loads(path.read_bytes()).items()}
    for name,digest in INPUTS.items():
        pin(raw[name],digest)
    r=loads(raw["receipt.json"])
    state,owner,L,U,D=r["unclosed_state_one_arms"][0]
    assert (r["j"],r["partial_key"],state,owner,D)==(1,[443713,17],1,[31],279072)
    M=dict((o,int(h,16)) for o,h in loads(raw["stocks.json"]))[31]
    assert hashint(M)=="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
    arc=b64decode("".join(loads(raw["pinned-parent.json"])["base64"]),validate=True)
    env={"__name__":"pinned_exporter"}
    exec(compile(raw["export_f34.py"],"export_f34.py","exec"),env)
    fields=env["fields"](SimpleNamespace(read_bytes=lambda:arc))
    stock=[int(h,16)**v for h,v in literal_eval(fields["compact_stock.txt"].decode())]
    assert M==stock[31]
    full=env["compute"](fields,loads(raw["upstream-3337-receipt.json"]))
    E=r["denominator"]*443713
    Q,rem=divmod(full["N"],E)
    assert rem==0 and Q%M==0 and gcd(Q//M,M)==1
    elo,ehi=r["height"]
    assert E*(L-D)<elo<=E*L<=E*U<=ehi<E*(U+D) and E*L%32==17 and (U-L)%D==0
    C,K,V=full["sigma"]+52*full["A"],13*full["F"]*full["G"]*E,full["g"]*Q
    f=dict(key=r["partial_key"],state=state,owner=owner,phase=TAG,stock=format(M,"x"),
           L=L,U=U,D=D,E=E,elo=elo,ehi=ehi,quotient_sha256=hashint(Q),
           S=full["sigma"]%RES_MOD,C=C%RES_MOD,K=K%RES_MOD,V=V%RES_MOD)
    cert=ledgers(f)
    u=points(f,cert)["zero_residue"]
    exact=C*u*u-(V-K*u*u)**2
    assert exact!=0 and exact%PMOD==0
    assert full["N"]%(E*u)!=0 and gcd(u,M)==1
    f["zero_control_N_mod_Eu"]=full["N"]%(E*u)
    f["zero_control_P_exact_sha256"]=hashint(exact)
    return f

def replay(f):
    source=read_sources()
    cert=ledgers(f)
    counts=match_sources(f,cert,source)
    route_counts=exhaust_profiles(P,CAP)
    assert route_counts=={2:26,4:26,6:1}
    expected={"depth_two":"3460","depth_four_last":"3480","zero_residue":"3434",
              "odd_three":None,"odd_five":None,"outside_depth_four":None}
    report={}
    for name,u in points(f,cert).items():
        assert u%QMOD in Q_CLASSES and u%ELL in cert[1]
        assert square_unit(lower(f,u,P),P) and (u-f["L"])%f["D"]==0
        assert f["E"]*u%32==17
        local=locally_routed(f,u,cert[1])
        located=locate(f,u,cert)
        branch=located[0] if located is not None else None
        assert branch==expected[name]
        v,lead=profile(poly(f,u,PMOD),P,CAP)
        report[name]=dict(u=u,e=f["E"]*u,valuation_profile=v,lead=lead,
                          local_depth=local,in_signed_window=admitted(f,u),route=branch)
    assert all(report[n]["in_signed_window"] for n in expected if n!="outside_depth_four")
    assert (report["odd_three"]["valuation_profile"],report["odd_three"]["lead"])==(3,1)
    assert (report["odd_five"]["valuation_profile"],report["odd_five"]["lead"])==(5,1)
    assert report["zero_residue"]["valuation_profile"]==CAP and report["zero_residue"]["lead"]==0
    assert report["outside_depth_four"]["local_depth"]==4
    assert report["outside_depth_four"]["e"]>f["ehi"]
    assert not report["outside_depth_four"]["in_signed_window"]
    assert report["depth_four_last"]["in_signed_window"]
    return dict(scope="phase 1964, 47 square units, upper 53 nonunit",
                coverage_counts=counts,profile_counts=route_counts,controls=report,
                zero_residue_nonzero_N_mod_Eu=f["zero_control_N_mod_Eu"],
                replayed_stock_products=0)

def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path)
    p.add_argument("--expect",type=Path)
    p.add_argument("--emit-fixture",action="store_true")
    args=p.parse_args()
    if args.emit_fixture:
        if args.inputs is None:
            p.error("--emit-fixture requires --inputs")
        print(encode(derive(args.inputs)).decode(),end="")
        return
    raw=pin((HERE/"fixture.json").read_bytes(),FIXTURE_PIN)
    if args.inputs and encode(derive(args.inputs))!=raw:
        raise SystemExit("Original scope regeneration differs")
    out=encode(replay(loads(raw)))
    if args.expect and out!=args.expect.read_bytes():
        raise SystemExit("Coverage receipt differs")
    print(out.decode(),end="")

if __name__=="__main__":
    main()
