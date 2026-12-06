#!/usr/bin/env python3
"""Exact factor-slot ownership and an analytic all-pairs cap on native (8,55777,1)."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BASE=ROOT/"D13_qp3_lower_phase_transfer"
KEY=(55777,1)
J=8
OPEN_LABELS={(29,33),(32,33)}
ALL_LABELS=OPEN_LABELS|{(29,30),(30,32)}


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned(path,pin):
    raw=path.read_bytes()
    need(digest(raw)==pin,f"wrong original input bytes: {path}")
    return raw


def module(path,pin):
    pinned(path,pin)
    return run_path(str(path))


def count(lo,hi,root,step):
    return max(0,(hi-root)//step-(lo-1-root)//step)


def top_small(U,d):
    return (isqrt(d*d+4*U)-d)//2


def bottom_large(L,d):
    b=(isqrt(d*d+4*L)+d)//2
    return b+int(b*(b-d)<L)


def envelopes(geom,B,P,small,big,live):
    """Group by a numeric small-slot residue, preserving admissible partner labels."""
    sclass=defaultdict(list)
    qclass=defaultdict(list)
    for row in live:
        r17,r19=row["r17"],row["r19"]
        a,m=geom["slot"](small,1,{19:r19} if small!=33 else {17:r17})
        b,n=geom["slot"](big,1,{19:r19} if big!=33 else {17:r17})
        need(m==n==279072,"wrong compressed factor modulus")
        sclass[a].append((b,row["first"],row["last"],row["r"]))
        qclass[b].append((a,row["first"],row["last"],row["r"]))
    W=279072
    step_q=lcm(P,lcm(32,geom["ORDERS"][big]))
    step_p=lcm(P,lcm(32,geom["ORDERS"][small]))
    small_rows=[]
    for a,rows in sorted(sclass.items()):
        low=min(x[1] for x in rows)
        high=max(x[2] for x in rows)
        delta=min((b-a-1)%W+1 for b,_,_,_ in rows)
        filt=geom["first"](B,a,W)
        parts=[]
        # A k-th additional partner separated by step_q requires both
        # p*k*step_q<=H-L and p*(p+delta+k*step_q)<=H.
        bound=(high-low)//(filt*step_q)
        for k in range(bound+1):
            upper=top_small(high,delta+k*step_q)
            if k:
                upper=min(upper,(high-low)//(k*step_q))
            parts.append(count(filt,upper,a,W))
        small_rows.append(dict(residue=a,partner_bands=[r for _,_,_,r in rows],
                               low=low,high=high,delta=delta,min_factor=filt,
                               at_least_cumulative_cap=parts,cap=sum(parts)))
    big_rows=[]
    for a,rows in sorted(qclass.items()):
        low=min(x[1] for x in rows)
        high=max(x[2] for x in rows)
        delta=min((a-b-1)%W+1 for b,_,_,_ in rows)
        pmin=min(geom["first"](B,b,W) for b,_,_,_ in rows)
        low_q=max(B,bottom_large(low,delta))
        high_q=high//pmin
        width=(high-low)//low_q
        need(width<step_p,"larger column can have more than one small factor")
        big_rows.append(dict(residue=a,partner_bands=[r for _,_,_,r in rows],
                             low_q=geom["first"](low_q,a,W),high_q=geom["last"](high_q,a,W),
                             max_small_interval_width=width,cap=count(low_q,high_q,a,W)))
    ssum=sum(x["cap"] for x in small_rows)
    qsum=sum(x["cap"] for x in big_rows)
    return dict(smaller=([29,32] if small==32 else [33]),
                larger=([29,32] if big==32 else [33]),
                small_crt_step=step_p,large_crt_step=step_q,
                small_lanes=small_rows,large_lanes=big_rows,
                weighted_small_cap=ssum,large_column_cap=qsum,cap=min(ssum,qsum))


def positive_projection(geom,P,t,D,labels,live,small,big,B,E,N,stock,sigma,H):
    """Construct one ignored-stock control by a single signed CRT."""
    reference=next(row for row in live if row["r"]==7)
    small_num=32 if small==29 else small
    big_num=32 if big==29 else big
    a,m=geom["slot"](small_num,1,{19:reference["r19"]} if small!=33 else {17:reference["r17"]})
    p=geom["first"](B,a,m)
    v=geom["intersect"](1,lcm(32,geom["ORDERS"][big_num]),t*pow(p,-1,P)%P,P)
    need(v is not None,"incompatible control cofactor class")
    c,k=v
    q=geom["first"](max(p+1,geom["ceil"](reference["first"],p)),c,k)
    u=p*q
    e=E*u
    rb=next(row for row in live if row["r"]==u%323)
    need(B<=p<q and rb["first"]<=u<=rb["last"] and
         u%D==labels[rb["r"]]%D and e%32==1 and
         (sigma-(13*H*e)**2)%3**17==3**16 and N%e!=0,
         "wrong real signed integer envelope control")
    return dict(smaller_block=small,larger_block=big,r=rb["r"],p=p,q=q,u=u,e=e,N_mod_e=N%e,
                gcd_with_assigned=[gcd(p,stock[small]),gcd(q,stock[big])])


def replay(root,receiver):
    geom=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    bounds=module(root/"scope-replay.py",geom["SCOPE_SHA"])
    proj,F,B,EL,EU,floors,last30,last31,lanes=bounds["authenticate"](root)
    recv=module(receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    g,H,N,A,sigma,tags=recv["receiver"](root,bounds)
    ar=module(root/"singleton-replay.py",geom["N_SHA"])
    E=F*KEY[0]
    U0=EU//E
    L0=geom["ceil"](EL,E)
    need(N==ar["original_N"]() and N%E==0 and F*B**3>EU and E<EL and B>323 and
         tags==[1694572635,337744603],"wrong original bridge or anchors")
    stock={i:int(h,16) for i,h in loads((root/"stocks.json").read_bytes())}
    M=prod(stock.values())
    need((N//E)%M==0 and gcd(E,M)==1,"wrong literal stock ownership")
    target=next(w for w in proj["windows"] if (w["s"],w["phase"])==KEY)
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    existing=next(x for x in prior["phases"][7]["windows"] if tuple(x["key"])==KEY)
    control=prior["open_control"]
    need(control["e"]==E*control["u"] and EL<=control["e"]<=EU and
         N%control["e"]==control["N_mod_e"]!=0,"lost authentic nondivisor")
    Q=3**17
    P=32*Q
    D=323*P
    u3=proj["root"]["1"]*(1+3**16)*pow(E,-1,Q)%Q
    u32=pow(E,-1,32)%32
    t,step=geom["intersect"](u3,Q,u32,32)
    need(t%27==u32==1 and step==P and g%Q==0 and
         (sigma-(13*H*E*t)**2)%Q==3**16 and [L0,U0]==target["physical"],
         "incorrect original signed phase")
    rules=bounds["compatible_rules"](floors)
    all_bands=[]
    live=[]
    labels={}
    split=[]
    for z,a0,C,shallow,deep,alpha,gamma,counts in target["states"]:
        u=a0+10336*((u3-a0)*pow(10336,-1,Q)%Q)
        need((alpha+gamma*3**16-u//10336)%Q==0 and u%323==z and C==(U0-a0)//10336,
             "original signed band mismatch")
        actual=[(name,m,h) for name,m,h in rules if u%m==1 and max(L0,h)<=U0]
        need({name for name,_,_ in actual}==ALL_LABELS and
             [[list(name),geom["ceil"](max(L0,h)-a0,10336)] for name,_,h in actual]==deep[1],
             "changed exact unordered allocations")
        lo,hi=geom["first"](L0,u,D),geom["last"](U0,u,D)
        need(all(L0>=h for _,_,h in actual) and (hi-lo)//D+1==counts[7],
             "wrong original inclusive address interval")
        good=set()
        for edge,_,_ in actual:
            roles=bounds["oriented_hits"](edge,U0,u3%9,u32,z%17,floors,last30,last31,lanes)
            for role,hit in roles.items():
                if not hit:
                    good.add(role)
        wanted={(a,b) for a,b in OPEN_LABELS}|{(b,a) for a,b in OPEN_LABELS}
        need(good==(wanted if z%17 in (7,8,9,10) else set()),"wrong physical orientations")
        row=dict(r=z,r17=z%17,r19=z%19,first=lo,last=hi,count=counts[7])
        all_bands.append(row)
        if good:
            split.extend([z,list(role)] for name,_,_ in actual
                         for role in bounds["oriented_hits"](name,U0,u3%9,u32,z%17,
                                                           floors,last30,last31,lanes)
                         if role in good)
            live.append(row)
            labels[z]=u
    pairs={(r["r17"],r["r19"]) for r in live}
    need(len(live)==len(pairs)==56 and len(all_bands)==112 and
         pairs=={(i,j) for i in {7,8,9,10} for j in {x[1] for x in pairs}} and
         sum(x["count"] for x in live)==existing["refined"] and
         sum(x["count"] for x in all_bands)==target["counts"][7] and
         digest(canonical(split))==existing["open_orientation_sha256"],
         "wrong entire archived signed coverage")
    # The two numerical labels 29 and 32 have equal projected modulus.
    # Their actual stock membership remains separate.
    order=geom["ORDERS"]
    need(order[32]==3*order[29] and order[33]%27==0 and
         lcm(order[29],32,27)==lcm(order[32],32),"wrong mod-27 slot collapse")
    families=[envelopes(geom,B,P,32,33,live),envelopes(geom,B,P,33,32,live)]
    direct=0
    for row in live:
        r17,r19=row["r17"],row["r19"]
        for small,big in ((29,33),(32,33),(33,29),(33,32)):
            a,m=geom["slot"](small,1,{19:r19} if small!=33 else {17:r17})
            b,n=geom["slot"](big,1,{19:r19} if big!=33 else {17:r17})
            pmin=geom["first"](B,a,m)
            lo=bottom_large(row["first"],(b-a-1)%m+1)
            direct+=count(lo,row["last"]//pmin,b,n)
    examples=[positive_projection(geom,P,t,D,labels,live,small,big,B,E,N,stock,sigma,H)
              for small,big in ((29,33),(33,29))]
    return dict(scope="original fixed-U low-s qp3 (j,s,phi)=(8,55777,1)",
                tag=1694572635,key=KEY,phase=J,denominator=E,F=F,
                original_e_inclusive=[EL,EU],original_u_inclusive=[L0,U0],
                residual_floor=B,pair_phase_residue=t,pair_phase_step=P,signed_band_step=D,
                original_projection=sum(x["count"] for x in all_bands),
                surviving_projection=sum(x["count"] for x in live),
                unordered_allocations=sorted(ALL_LABELS),
                surviving_orientations=[[29,33],[33,29],[32,33],[33,32]],
                live_bands=live,covered_band_count=len(all_bands)-len(live),
                old_nondivisor_control=control,integer_pair_controls=examples,
                separate_band_orientation_larger_columns=direct,
                families=families,all_numeric_pairs_cap=sum(x["cap"] for x in families),
                arithmetic_columns_enumerated=0,original_divisor_search_run=False)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    a=p.parse_args()
    print(canonical(replay(a.inputs,a.receiver)).decode(),end="")
