#!/usr/bin/env python3
"""Map pinned j=9 stock support, then certify only the (1268081,17) key."""
from argparse import ArgumentParser
from bisect import bisect_left
from collections import Counter
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

PINS={
    "scope-replay.py":"811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7",
    "scope.json":"0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1",
    "pair-receipt.json":"83216a7732a4b89cec4f450cb6ae1ea772e8d914e6df3b0fb1ddaffa5590a929",
    "singleton-replay.py":"4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386",
    "signed-route.json":"761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
}
TARGET=(1268081,17)
PRIOR_COMMIT="77c7a00e8d28a0690f9e5175dfe4c0d9ab576176"
MAP_COMMIT="afce35094cbf8d84491ebf1eda56d9ed6b516f84"
CAP=15000
STEP=32*323*3**19
MOD_LEFT,MOD_RIGHT=34757393,6900259


def need(ok,message):
    if not ok:
        raise ValueError(message)


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(root,name):
    raw=(root/name).read_bytes()
    need(digest(raw)==PINS[name],f"wrong source {name}")
    return raw


def ceil(n,d):
    return -((-n)//d)


def first(lo,a,d):
    return lo+(a-lo)%d


def derive_bands(window,projection,rule_data,cover_args,F,el,eu,check):
    """Rebuild the exact occupied CRT columns and their surviving allocations."""
    s,sign=window["s"],window["phase"]
    L,U=window["physical"]
    E=F*s
    need((L,U)==(ceil(el,E),eu//E),"incorrect original height")
    P,m=32*323,3**19
    sign_u=sign*pow(E,-1,32)%32
    root=projection["root"][str(sign)]*(1+3**18)
    u3=root*pow(E,-1,m)%m
    before=0
    live=[]
    removed=[]
    for r,base,top,_,deep,alpha,gamma,counts in window["states"]:
        need(base%323==r and base%32==sign_u and top==(U-base)//P,"original band differs")
        residue=base+P*((u3-base)*pow(P,-1,m)%m)
        need((alpha+gamma*3**18-residue//P)%m==0,"wrong signed depth")
        active=[]
        starts={}
        blocked=set()
        for edge,order,floor in rule_data:
            low=max(L,floor)
            start=ceil(low-base,P)
            if (residue-1)%order or start>top:
                continue
            active.append([list(edge),start])
            a=first(low,residue,STEP)
            if a>U:
                continue
            verdict=check(edge,U,u3%9,sign_u,r%17,*cover_args)
            for orient,hit in verdict.items():
                if hit:
                    blocked.update(hit)
                else:
                    starts[orient]=a
        need(deep is not None and active==deep[1],"original order-labelled band differs")
        initial=max((max(0,1+(U-first(base+P*j,residue,STEP))//STEP) for _,j in active),default=0)
        need(initial==counts[8],"initial finite AP count differs")
        before+=initial
        if starts:
            ll=min(starts.values())
            live.append(dict(r=r,first=ll,addresses=1+(U-ll)//STEP,
                             orientations=[dict(edge=orient,first=a)
                                           for orient,a in sorted(starts.items())]))
        elif initial:
            removed.append(dict(r=r,first=first(base+P*deep[0],residue,STEP),
                                addresses=initial,cover_blocks=sorted(blocked)))
    need(before==window["counts"][8] and len({b["r"] for b in live})==len(live),"wrong band support")
    return live,removed


def stock_cover(edges,stocks):
    """Minimum sum of bit lengths among subsets that hit all allocations."""
    options=(s for k in range(1,len(stocks)+1) for s in combinations(sorted(stocks),k)
             if all(set(s).intersection(e) for e in edges))
    return min(options,key=lambda s:(sum(stocks[p].bit_length() for p in s),s))


def metadata_map(windows,scope,finished,projection,rule_data,cover_args,F,el,eu,check,stocks,extra):
    signed={tuple(w["key"]):w for w in scope["keys"]}
    rows=[]
    details={}
    for key in sorted(signed):
        row=signed[key]
        if row["status"]!="open" or list(key)==finished["key"]:
            continue
        live,removed=derive_bands(windows[key],projection,rule_data,cover_args,F,el,eu,check)
        total=sum(b["addresses"] for b in live)
        signature=sorted({tuple(sorted(p["edge"])) for b in live for p in b["orientations"]})
        orientations=sorted({tuple(p["edge"]) for b in live for p in b["orientations"]})
        need(total==row["after"] and [list(x) for x in orientations]==row["remaining_orientations"],
             "transferred AP union differs from pinned map")
        hit=stock_cover(signature,stocks)
        conflicts=sorted(p for p in extra if gcd(F*key[0]*STEP,p)!=1)
        length=max(b["addresses"] for b in live)
        rows.append(dict(key=key,allocation_signature=signature,unit_gcd_cover=hit,
                         cover_sum_block_bits=sum(stocks[p].bit_length() for p in hit),
                         bands=len(live),signed_addresses=total,max_band=length,
                         additional_unit_gate_conflicts=conflicts,
                         single_wheel_period=length<=MOD_LEFT*MOD_RIGHT))
        details[key]=(live,removed)
    need(len(rows)==53,"open key inventory differs")
    return rows,details


def wheel_plan(arithmetic,gates,s,E):
    primes=arithmetic["LEFT"]+arithmetic["RIGHT"]
    need(all(gcd(E*STEP,p)==1 for p in primes+arithmetic["SECOND"]),
         "a nonunit gate requires its original band or a different lift")
    normal={p:tuple(sorted(v*pow(s*STEP,-1,p)%p for v in gates[p])) for p in primes}
    m,left,c=arithmetic["wheel"](arithmetic["LEFT"],normal)
    q,right,d=arithmetic["wheel"](arithmetic["RIGHT"],normal)
    need((m,q,len(left),len(right),c+d)==(MOD_LEFT,MOD_RIGHT,73728,52800,134166),
         "wheel construction budget exceeded")
    return m,left,q,right


def shift_wheels(plan,a):
    m,left,q,right=plan
    shift_l=a*pow(STEP,-1,m)%m
    shift_r=a*pow(STEP,-1,q)%q
    return m,[(x-shift_l)%m for x in left],q,[(x-shift_r)%q for x in right]


def count_join(m,L,q,R,n):
    """Exact count-only join without emitting any candidate index."""
    need(0<n<=m*q,"wheel period exceeded")
    inv=pow(m,-1,q)
    ordered=sorted(r*inv%q for r in R)
    total=0
    for a in L:
        h=(n-1-a)//m
        if h<0:
            continue
        z=a*inv%q
        r=z+h+1
        low=bisect_left(ordered,z)
        if r<=q:
            total+=bisect_left(ordered,r)-low
        else:
            total+=len(ordered)-low+bisect_left(ordered,r-q)
    return total


def nonunit17(root,H,N,E):
    """Bind the inherited receiver congruences and rebuild the v17(e)=1 gate."""
    need(E%17==0 and E%289!=0 and N%289==0,"wrong nonunit depth")
    with ZipFile(root/"order-caps.zip") as z:
        inner=z.read("D13_fixed_U_mixed_p2p3_low_complete.zip")
    with ZipFile(BytesIO(inner)) as z:
        inner=z.read("D13_fixed_U_interpolated_phases.zip")
    with ZipFile(BytesIO(inner)) as z:
        proof=z.read("verify_fast_phases.py").decode()
    need("sigma%17==9 and (sigma+52*v['A'])%4913==289" in proof,
         "original receiver's 17-adic congruences differ")
    c=pow(3,22610,17)*(N//289)%17
    e0=E//17
    scaled={}
    for r in range(1,17):
        w=e0*r%17
        T0=(c*pow(w,-1,17)-13*H*w)%17
        radicand=(1-T0*T0)%17
        scaled[r]=radicand
    return scaled


def run(root):
    for name in PINS:
        read(root,name)
    scope=loads(read(root,"scope.json"))
    prior=loads(read(root,"pair-receipt.json"))
    need(prior["entire_key_excluded_with_prior_singleton"] and prior["phase"]==9,
         "wrong prior closed-key receipt")
    upstream=run_path(str(root/"scope-replay.py"))
    arithmetic=run_path(str(root/"singleton-replay.py"))
    projection,F,B,el,eu,floors,h30,h31,lanes=upstream["authenticate"](root)
    stocks={i:int(x,16) for i,x in loads((root/"stocks.json").read_bytes())}
    windows={(w["s"],w["phase"]):w for w in projection["windows"]}
    gate_data=loads(read(root,"signed-route.json"))
    gates=dict(gate_data["gate_data"])
    need(gate_data["route"]["key"]==[1,17] and gate_data["route"]["phase"]==10
         and gate_data["stock31_sha256"]==digest(format(stocks[31],"x").encode()),"wrong gate source")
    allowed_primes=arithmetic["LEFT"]+arithmetic["RIGHT"]+arithmetic["SECOND"]
    rows,details=metadata_map(windows,scope,prior,projection,upstream["compatible_rules"](floors),
                              (floors,h30,h31,lanes),F,el,eu,upstream["oriented_hits"],stocks,allowed_primes)
    shortlist=sorted((r for r in rows if r["signed_addresses"]<=10**9 and r["bands"]<=4
                      and r["single_wheel_period"] and not r["additional_unit_gate_conflicts"]),
                     key=lambda r:(r["signed_addresses"],r["key"]))
    need([r["key"] for r in shortlist]==[TARGET,(1260097,1),(1260097,17)],"different small shortlist")
    plans={}
    for row in shortlist:
        key=row["key"]
        s=key[0]
        if s not in plans:
            plans[s]=wheel_plan(arithmetic,gates,s,F*s)
        total=0
        for band in details[key][0]:
            m,L,q,R=shift_wheels(plans[s],band["first"])
            c=count_join(m,L,q,R,band["addresses"])
            band["count_only_nine_gates"]=c
            total+=c
        row["count_only_nine_gates"]=total
        row["within_scalar_cap_before_7_13"]=total<=CAP
    target=shortlist[0]
    need(target["allocation_signature"]==[(31,33)] and target["unit_gcd_cover"]==(31,)
         and target["count_only_nine_gates"]==12585 and target["within_scalar_cap_before_7_13"],
         "selected stock support or budget differs")

    s,sign=TARGET
    live,removed=details[TARGET]
    E=F*s
    N=arithmetic["original_N"]()
    H=arithmetic["cyclotomic3"](15504)*arithmetic["exact"](arithmetic["cyclotomic3"](139536),5302369)
    handoff=loads((root/"handoff.json").read_bytes())
    stock31,stock33=stocks[31],stocks[33]
    stock=stock31*stock33
    need(digest(format(N,"x").encode())==handoff["original_N_sha256"]
         and gcd(E,stock)==1 and arithmetic["exact"](N,E)%stock==0 and stock.bit_length()==7708,
         "original quotient or exact residual stock differs")
    all17=nonunit17(root,H,N,E)
    squares17={x*x%17 for x in range(17)}
    gate17={r:v for r,v in all17.items() if v in squares17}
    need(sorted(gate17)==[2,3,5,6,7,10,11,12,14,15]
         and all(b["r"]%17 in gate17 and s*b["first"]%19 in gates[19] for b in live)
         and s%17==0 and 0 not in gates[17],"singular phase transfer differs")
    expected={58:2508,96:2562,210:2438,248:2440}
    need({b["r"] for b in live}==set(expected),"different live bands")
    stream=sha256()
    hit31=[];hit33=[];hits=[]
    receipts=[]
    positive=None
    direct_samples=[]
    for band in live:
        a,n,r=band["first"],band["addresses"],band["r"]
        m,L,q,R=shift_wheels(plans[s],a)
        join=arithmetic["join"]
        forward=sorted(join(m,L,q,R,n))
        reverse=sorted(join(q,R,m,L,n))
        need(forward==reverse and len(forward)==band["count_only_nine_gates"],
             "two CRT traversals differ from their exact count")
        ids=[i for i in forward if all(s*(a+STEP*i)%p in gates[p] for p in (7,13))]
        need(len(ids)==expected[r] and [p["edge"] for p in band["orientations"]]==[(31,33),(33,31)],
             "final allocations or joined counts differ")
        for i in ids:
            u=a+STEP*i
            e=E*u
            need(el<=e<=eu and e%32==sign and e%3**19==projection["root"][str(sign)]*(1+3**18)%3**19
                 and u%17 in gate17 and all(s*u%p in gates[p] for p in gates if p!=17),
                 "candidate lost original height, phase or gate")
            d31,d33=gcd(u,stock31),gcd(u,stock33)
            rem=stock%u
            if d31!=1:hit31.append([r,i,d31])
            if d33!=1:hit33.append([r,i,d33])
            if rem==0:hits.append([r,i,u])
            stream.update(canonical([r,i,d31,d33,rem]))
            if positive is None:positive=dict(r=r,index=i,u=u,e=e,scaled_upper_mod17=gate17[u%17],
                                               divides_N_remainder=N%e,stock_gcds=[d31,d33])
        if r==58:
            for low,high in ((0,1024),(447004,448028)):
                direct=[i for i in range(low,high)
                        if (a+STEP*i)%17 in gate17
                        and all(s*(a+STEP*i)%p in gate for p,gate in gates.items() if p!=17)]
                need(direct==ids[bisect_left(ids,low):bisect_left(ids,high)],
                     "direct physical control differs from sparse join")
                direct_samples.append(dict(r=r,index_interval=[low,high],passing=direct))
        receipts.append(dict(band=band,after_all_gates=len(ids),index_sha256=digest(canonical(ids))))
    count=sum(row["after_all_gates"] for row in receipts)
    need(count==9948 and positive is not None and positive["divides_N_remainder"]>0
         and positive["r"]==58 and positive["index"]==447516
         and hit31==hit33==hits==[],"stock nonunit or wrong projected control")

    # Two literal original-height controls, one unit-gate reject in a
    # surviving band and one signed point failing the nonunit 17 gate.
    a=live[0]["first"]
    fail=[p for p in sorted(gates) if p!=17 and s*a%p not in gates[p]]
    need(fail and a%17 in gate17,"unit-gate negative control differs")
    u17_bad=1
    wrong_r=(1+19*((u17_bad-1)*pow(19,-1,17)%17))%323
    modulus19=3**19
    u3=projection["root"][str(sign)]*(1+3**18)*pow(E,-1,modulus19)%modulus19
    small=wrong_r+323*((sign*pow(E,-1,32)-wrong_r)*pow(323,-1,32)%32)
    bad=first(ceil(el,E),small+32*323*((u3-small)*pow(32*323,-1,modulus19)%modulus19),STEP)
    need(bad%17==u17_bad and bad%17 not in gate17 and el<=E*bad<=eu,"bad 17 control is not original height")
    return dict(phase=9,key=TARGET,map_commit=MAP_COMMIT,prior_commit=PRIOR_COMMIT,
                open_key_map=rows,shortlist=[dict(key=r["key"],nine_gate_count=r["count_only_nine_gates"])
                                            for r in shortlist],
                selected=dict(original_height=[el,eu],original_N_sha256=handoff["original_N_sha256"],
                              denominator=E,AP_stride=STEP,gate17_scaled_upper=gate17,
                              allocation=[31,33],signed_addresses=773131460,after_all_gates=count,
                              bands=receipts,removed_old_bands=removed,stock_test_sha256=stream.hexdigest(),
                              block31_nonunits=hit31,block33_nonunits=hit33,full_stock_divisors=hits,
                              status="entire_signed_key_excluded"),
                controls=dict(all_gates_positive=positive,unit_gate_negative=dict(u=a,fails=fail),
                              original_height_nonunit17_negative=dict(u=bad,u_mod17=bad%17,scaled_upper_mod17=all17[bad%17]),
                              direct_physical_samples=direct_samples),
                budget=dict(shortlist_keys=3,shortlist_bands=sum(r["bands"] for r in shortlist),
                            max_scalar_products=CAP,scalar_products=count,gcd_calls=2*count,
                            remainders=count,wheel_rows_per_denominator=126528,
                            CRT_constructions_per_denominator=134166))
 

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    args=parser.parse_args()
    print(canonical(run(args.inputs)).decode(),end="")

