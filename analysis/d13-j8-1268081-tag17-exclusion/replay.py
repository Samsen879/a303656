#!/usr/bin/env python3
"""Rank and replay one signed j=8 key using exact smaller-factor stock products."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path
from subprocess import run

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT / "D13_qp3_lower_phase_transfer"
STREAM = ROOT / "D13_qp3_j8_55777_stream"
SHORTLIST = ((633313,17),(1268081,17),(1260097,17),(1260097,1),
             (166753,17),(951473,17),(1155169,1),(222241,1))
TILE = 65536
PHASE = 8


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(data):
    return (dumps(data,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned(path, pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,"wrong source bytes: "+str(path))
    return raw


def module(path,pin):
    pinned(path,pin)
    return run_path(str(path))


def ordered_slots(G, i, k, u, D):
    base = G["slot"]
    intersect = G["intersect"]
    for x in (1,2,4,5,7,8) if i==31 else (1,):
        y = u*pow(x,-1,9)%9
        if (k!=31 and y!=1) or G["cls32"](x)*G["cls32"](y)%32!=u%32:
            continue
        p,q = base(i,x,{}),base(k,y,{})
        if p is None or q is None:
            continue
        a,m = p
        b,n = q
        need(D%m==D%n==0 and gcd(a,m)==gcd(b,n)==1,"wrong base slot modulus")
        pc = intersect(a,m,u*pow(b,-1,n)%n,n)
        qc = intersect(b,n,u*pow(a,-1,m)%m,m)
        if pc is None or qc is None:
            need(pc is qc is None,"asymmetric incompatible class")
            continue
        c,W = pc
        d,V = qc
        need(W==V==lcm(m,n) and c*d%W==u%W and gcd(c,W)==gcd(d,W)==1,
             "wrong projected CRT classes")
        yield c,d,W


def projection(G, edge, u, D, L, U, B, last30, last31, old_lanes):
    i,k = edge
    for a,b,W in ordered_slots(G,i,k,u,D):
        pmin=G["first"](max(B,G["covered_ceiling"](i,a,W,last30,last31,old_lanes)+1),a,W)
        qmin=G["first"](max(B,G["covered_ceiling"](k,b,W,last30,last31,old_lanes)+1),b,W)
        qmax=G["last"](U//pmin,b,W)
        if qmax<qmin:
            continue
        pmin=G["first"](max(pmin,G["ceil"](L,qmax)),a,W)
        delta=(b-a)%W
        if i!=k and delta==0:
            delta=W
        upper=min(U//qmin,(isqrt(delta*delta+4*U)-delta)//2)
        pmax=G["last"](upper,a,W)
        need(pmax<=upper<pmax+W and pmin-W<max(B,G["covered_ceiling"](i,a,W,last30,last31,old_lanes)+1,
                                                 G["ceil"](L,qmax))<=pmin,
             "noncanonical clipped endpoint")
        if pmin<=pmax:
            yield dict(owners=edge,p_residue=a,q_residue=b,step=W,p_first=pmin,p_last=pmax,
                       q_first=qmin,q_last=qmax,band_first=L,band_last=U)


def union_lanes(records):
    byclass=defaultdict(list)
    for r in records:
        byclass[(r["owners"][0],r["p_residue"],r["step"])].append(r)
    for (owner,residue,step),rows in sorted(byclass.items()):
        part=[]
        end=-1
        for row in sorted(rows,key=lambda r:(r["p_first"],r["p_last"])):
            lo,hi=row["p_first"],row["p_last"]
            if part and lo>end+step:
                yield owner,residue,step,part[0]["p_first"],end,part
                part=[]
            part.append(row)
            end=max(hi,end) if len(part)>1 else hi
        if part:
            yield owner,residue,step,part[0]["p_first"],end,part


def plan(G,A,archive,prior,F,B,EL,EU,floors,last30,last31,old_lanes,key,N):
    w=next(w for w in archive["windows"] if (w["s"],w["phase"])==key)
    saved=next(r for r in prior["phases"][7]["windows"] if tuple(r["key"])==key)
    E=F*key[0]
    L,U=w["physical"]
    Q=3**17
    D=10336*Q
    u3=archive["root"][str(key[1])]*(1+3**16)*pow(E,-1,Q)%Q
    u32=key[1]*pow(E,-1,32)%32
    need([L,U]==[G["ceil"](EL,E),EU//E] and N%E==0 and E<EL and F*B**3>EU,
         "invalid literal signed height")
    rules=A["compatible_rules"](floors)
    rows=[]
    single=[]
    archived=[]
    original=set()
    live=set()
    reason=Counter()
    projected=0
    for z,base,top,_,deep,alpha,gamma,counts in w["states"]:
        u=base+10336*((u3-base)*pow(10336,-1,Q)%Q)
        need(u%323==z and u%32==u32 and top==(U-base)//10336 and
             (alpha+gamma*3**16-u//10336)%Q==0,"wrong literal band phase")
        labels=[]
        band_count=0
        for edge,m,f in rules:
            lower=max(L,f)
            if u%m!=1 or G["ceil"](lower-base,10336)>top:
                continue
            labels.append([list(edge),G["ceil"](lower-base,10336)])
            lo,hi=G["first"](lower,u,D),G["last"](U,u,D)
            if lo>hi:
                continue
            band_count=max(band_count,(hi-lo)//D+1)
            original.add(edge)
            for orient,hits in A["oriented_hits"](edge,U,u3%9,u32,z%17,floors,last30,last31,old_lanes).items():
                if hits:
                    reason["inherited"]+=1
                    continue
                vanish,_=G["pair_status"](orient,u3%9,u32,(u,D),B,lo,hi,last30,last31,old_lanes)
                if vanish:
                    reason["prior_projection"]+=1
                    continue
                archived.append([z,list(orient)])
                live.add(orient)
                if gcd(u,D)!=1:
                    reason["nonunit_product"]+=1
                    continue
                if len(orient)==1:
                    single.append([z,orient[0],lo,hi])
                    continue
                surviving=list(projection(G,orient,u,D,lo,hi,B,last30,last31,old_lanes))
                if not surviving:
                    reason["clipped"]+=1
                for r in surviving:
                    rows.append(dict(state=z,**r))
        need(deep and labels==deep[1] and band_count==counts[PHASE-1],
             "archive allocation/cut or per-band count mismatch")
        projected+=band_count
    need(projected==saved["projected"]==w["counts"][PHASE-1] and
         saved["open_orientation_count"]==len(archived) and
         saved["open_orientation_sha256"]==digest(canonical(archived)),
         "prior live orientation digest mismatch")
    lanes=[]
    for i,r,m,p0,p1,parts in union_lanes(rows):
        lanes.append(dict(id=len(lanes),owner=i,residue=r,step=m,first=p0,last=p1,
                          terms=(p1-p0)//m+1,partner_classes=parts))
    return dict(key=key,E=E,physical=[L,U],native_bands=len(w["states"]),D=D,projected=projected,
                original_allocations=sorted(original),old_live_orientations=sorted(live),
                old_live_band_orientations=len(archived),prior_digest=saved["open_orientation_sha256"],
                singleton_windows=single,removed=dict(reason),lanes=lanes,
                terms=sum(x["terms"] for x in lanes))


def native(inputs,receiver):
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(inputs/"scope-replay.py",G["SCOPE_SHA"])
    archive,F,B,EL,EU,floors,last30,last31,old_lanes=A["authenticate"](inputs)
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    corner=loads(pinned(BASE/"corner.json","7980bb2ce908edbe9190986e5d94b4a51e82bd3e4c7d0ad738c03b4d2d63986b"))
    carry=loads(pinned(STREAM/"receipt.json","096c86140fdd61c8b47b90a7061d0ede74b98a7b9486ccb4c4ef70bedf8f366d"))
    need(corner["key"]==[1,17] and [(p["j"],p["excluded"]) for p in corner["phases"]]==[(7,True),(8,True)]
         and carry["key"]==[55777,1] and carry["phase"]==8 and carry["fold"]["excluded"] is True,
         "wrong earlier signed scope")
    recv=module(receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    g,H,N,minus,sigma,tags=recv["receiver"](inputs,A)
    ordinary=module(inputs/"singleton-replay.py",G["N_SHA"])
    need(N==ordinary["original_N"]() and tags==[1694572635,337744603],"wrong anchors or original N")
    stock={i:int(x,16) for i,x in loads((inputs/"stocks.json").read_bytes())}
    for key in SHORTLIST:
        entry=next(x for x in prior["phases"][7]["windows"] if tuple(x["key"])==key)
        need(entry["refined"]>0 and list(key) not in (corner["key"],carry["key"]),"not a live key")
    plans=[plan(G,A,archive,prior,F,B,EL,EU,floors,last30,last31,old_lanes,key,N)
           for key in SHORTLIST]
    return plans,prior,stock,(g,H,N,minus,sigma),[EL,EU]


def ranking(plans):
    rows=[]
    for p in plans:
        rows.append({k:p[k] for k in ("key","original_allocations","old_live_orientations",
                                     "old_live_band_orientations","terms","removed")} |
                    dict(lanes=len(p["lanes"]),singleton_windows=len(p["singleton_windows"]),
                         scanned_owners=sorted({l["owner"] for l in p["lanes"]})))
    return sorted(rows,key=lambda r:(bool(r["singleton_windows"]),r["terms"],r["key"]))


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    a=p.parse_args()
    plans,*_=native(a.inputs,a.receiver)
    print(dumps(ranking(plans),indent=2))
