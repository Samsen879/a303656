#!/usr/bin/env python3
"""Read back the cap by monotone index bisection rather than quadratic roots."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
M=279072


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def pinned(path,pin):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==pin,f"wrong authenticated input {path}")
    return raw


def top_prefix(n,ok):
    lo,hi=0,n+1
    while hi-lo>1:
        pivot=(lo+hi)//2
        if ok(pivot-1):
            lo=pivot
        else:
            hi=pivot
    return lo


def left_suffix(n,ok):
    lo,hi=-1,n
    while hi-lo>1:
        pivot=(lo+hi)//2
        if ok(pivot):
            hi=pivot
        else:
            lo=pivot
    return n-hi


def cls32(r19):
    return 1+14688*((r19-1)*pow(14688,-1,19)%19)


def cls33(r17):
    return 1+16416*((r17-1)*pow(16416,-1,17)%17)


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,default=HERE.parent/"D13_j9_951473_two_gates"/"replay.py")
    a=p.parse_args()
    root=a.inputs
    aud_path=root/"scope-replay.py"
    pinned(aud_path,"811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
    aud=run_path(str(aud_path))
    proj,F,B,EL,EU,*_=aud["authenticate"](root)
    pinned(a.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    recv=run_path(str(a.receiver))
    g,H,N,A,sigma,tags=recv["receiver"](root,aud)
    x=loads((HERE/"receipt.json").read_bytes())
    E=F*55777
    L,U=-(-EL//E),EU//E
    P=32*3**17
    D=323*P
    t=x["pair_phase_residue"]
    window=next(w for w in proj["windows"] if (w["s"],w["phase"])==(55777,1))
    actual={r[0]:r for r in window["states"] if r[0]%17 in (7,8,9,10)}
    need(x["key"]==[55777,1] and x["phase"]==8 and x["denominator"]==E and
         x["original_e_inclusive"]==[EL,EU] and x["original_u_inclusive"]==[L,U] and
         x["pair_phase_step"]==P and x["signed_band_step"]==D and F*B**3>EU and
         N%E==0 and tags==[1694572635,337744603] and
         t%864==1 and (sigma-(13*H*E*t)**2)%3**17==3**16,
         "wrong original signed record")
    need(len(actual)==len(x["live_bands"])==56 and len(window["states"])==112 and
         set(actual)=={r["r"] for r in x["live_bands"]},
         "wrong signed partition")
    for r in x["live_bands"]:
        z,lo,hi=r["r"],r["first"],r["last"]
        need(L<=lo<L+D and U-D<hi<=U and lo%P==hi%P==t and lo%323==hi%323==z and
             (hi-lo)%D==0 and (hi-lo)//D+1==r["count"]==actual[z][-1][7],
             "incorrect closed band")
    overall=0
    for f,small_is_33 in zip(x["families"],(False,True),strict=True):
        lower=defaultdict(list)
        upper=defaultdict(list)
        for r in x["live_bands"]:
            u=cls33(r["r17"])
            v=cls32(r["r19"])
            if small_is_33:
                small,big=u,v
            else:
                small,big=v,u
            lower[small].append((big,r))
            upper[big].append((small,r))
        gap=(17 if small_is_33 else 19)*P
        sp=(19 if small_is_33 else 17)*P
        need(f["small_crt_step"]==sp and f["large_crt_step"]==gap and
             len(lower)==len(f["small_lanes"]) and len(upper)==len(f["large_lanes"]),
             "wrong exact lane modulus")
        all_small=all_large=0
        for row in f["small_lanes"]:
            c=row["residue"]
            members=lower.pop(c)
            lo=min(r["first"] for _,r in members)
            hi=max(r["last"] for _,r in members)
            d=min((q-c-1)%M+1 for q,_ in members)
            p0=B+(c-B)%M
            need((row["low"],row["high"],row["delta"],row["min_factor"])==(lo,hi,d,p0),
                 "incorrect joint envelope")
            more=(hi-lo)//(p0*gap)
            seq=[]
            n=max(0,(hi-p0)//M+1)
            for j in range(more+1):
                def ok(i):
                    p=p0+M*i
                    return p*j*gap<=hi-lo and p*(p+d+j*gap)<=hi
                seq.append(top_prefix(n,ok))
            need(seq==row["at_least_cumulative_cap"] and sum(seq)==row["cap"],
                 "wrong sum of nested monotone prefix sizes")
            all_small+=sum(seq)
        for row in f["large_lanes"]:
            c=row["residue"]
            members=upper.pop(c)
            lo=min(r["first"] for _,r in members)
            hi=max(r["last"] for _,r in members)
            d=min((c-p-1)%M+1 for p,_ in members)
            p0=min(B+(p-B)%M for p,_ in members)
            q0=B+(c-B)%M
            n=max(0,(hi//p0-q0)//M+1)
            ok=lambda i:(q0+i*M)*(q0+i*M-d)>=lo
            take=left_suffix(n,ok)
            need(take==row["cap"] and take>0 and row["low_q"]==q0+(n-take)*M and
                 row["high_q"]==q0+(n-1)*M and (hi-lo)//row["low_q"]<sp,
                 "wrong all-orientation large-slot count")
            all_large+=take
        need(not lower and not upper and (all_small,all_large)==
             (f["weighted_small_cap"],f["large_column_cap"]) and
             f["cap"]==min(all_small,all_large),"wrong proof sum")
        overall+=min(all_small,all_large)
    need(overall==x["all_numeric_pairs_cap"]==111463108,"wrong all-pairs cap")
    stock={i:int(h,16) for i,h in loads((root/"stocks.json").read_bytes())}
    for c in x["integer_pair_controls"]:
        e,u,p,q=c["e"],c["u"],c["p"],c["q"]
        pair=[c["smaller_block"],c["larger_block"]]
        need(B<=p<q and p*q==u and E*u==e and EL<=e<=EU and e%32==1 and
             u%P==t and u%323==c["r"] and c["r"] in actual and
             p%M==(cls33(c["r"]%17) if pair[0]==33 else cls32(c["r"]%19)) and
             q%M==(cls33(c["r"]%17) if pair[1]==33 else cls32(c["r"]%19)) and
             N%e==c["N_mod_e"]!=0 and [gcd(p,stock[pair[0]]),gcd(q,stock[pair[1]])]==[1,1],
             "orientation control left literal scope")
    ctl=x["old_nondivisor_control"]
    need(EL<=ctl["e"]<=EU and ctl["e"]==E*ctl["u"] and ctl["u"]%P==t and
         N%ctl["e"]==ctl["N_mod_e"]!=0,"lost frozen nondivisor")
    print("both orientation capacities, independent bisection, and literal nondivisor controls verified")


if __name__=="__main__":
    main()
