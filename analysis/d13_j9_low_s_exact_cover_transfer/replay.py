#!/usr/bin/env python3
"""Replay the pinned D13 j=9 transfer by CRT counts and interval containment."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import file_digest, sha256
from itertools import combinations_with_replacement
from json import dumps, loads
from lzma import decompress
from math import gcd, isqrt, prod
from pathlib import Path

PINS = {
    "projection.xz": "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "order-caps.zip": "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957",
    "handoff.json": "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
    "block30-fold.json": "0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6",
    "block30-tail.json": "b445731e5bd79544d4c43b74311eac8edf7ae0e3e932329fd9bbfc8d7f5c8e0b",
    "block31-fold.json": "70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7",
    "block33-fold.json": "a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37",
    "block33-scope.json": "461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
    "signed-bounds.json": "3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec",
}
ORDERS = {29:2448, 30:2736, 31:5168, 32:7344, 33:8208, 35:46512}
OLD = (1,17)
EMPTY = {(193,17),(577,1),(577,17),(6529,17),(55777,17)}
VIA31 = {(205633,17),(279089,1),(318257,1),(651169,17),(1155169,17),(1268081,1),(1326817,17)}
VIA30_33 = {(6529,1),(40801,17),(149873,1),(205633,1),(222241,17),(651169,1),(1326817,1)}
S_VALUES = (1,17,97,193,289,577,769,1649,3281,6529,9809,13073,16417,18721,28033,
            40801,55777,55969,74593,110993,111361,148417,149873,166753,205633,222241,
            279089,318257,443713,633313,651169,693617,951473,1155169,1260097,1268081,1326817)
P, THREE = 32*323, 3**19
STRIDE = P*THREE
INVERSE = pow(P,-1,THREE)


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def ceil(n,d):
    return -((-n)//d)


def first(lo,residue,step):
    return lo+(residue-lo)%step


def count(lo,hi,residue,step):
    return max(0,(hi-first(lo,residue,step))//step+1)


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def prime_divisors(n):
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
    if n>1:
        yield n


def interval_partition(receipts, stop):
    point=0
    pins=set()
    for row in receipts:
        lo,hi=row["indices"]
        pin=row["receipt_sha256"]
        need(point==lo<hi<=stop and pin not in pins,"bad prior partition")
        pins.add(pin)
        point=hi
    need(point==stop,"prior interval is incomplete")
    return pins


def authenticate(root):
    raw={}
    for name,pin in PINS.items():
        with (root/name).open("rb") as file:
            if name=="order-caps.zip":
                need(file_digest(file,"sha256").hexdigest()==pin,"wrong inherited prime-floor proof")
                continue
            raw[name]=file.read()
        need(digest(raw[name])==pin,f"wrong input {name}")
    projection=decompress(raw.pop("projection.xz"))
    need(digest(projection)=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034",
         "wrong uncompressed table")
    data={key:loads(value) for key,value in raw.items()}
    report,bounds,scope=(data[name] for name in ("handoff.json","signed-bounds.json","block33-scope.json"))
    F,B=report["denominator"],report["prime_floor"]
    el,eu=report["e_inclusive"]
    need(report["signed_window_excluded"] and report["receiver_U_tag"]==1694572635
         and report["phase"]==9 and report["key"]==list(OLD)
         and (F,B)==(44207255603145529268429377537,296728550909)
         and F*B**3>eu and F*max(S_VALUES)<el
         and PINS["order-caps.zip"]==report["prime_floor_proof_sha256"],"wrong original support premise")
    for source in (bounds,scope):
        need((source["phase"],source["key"],source["F"],source["e_inclusive"])==(9,list(OLD),F,[el,eu]),
             "different original signed geometry")
    need(report["signed_bounds_sha256"]==PINS["signed-bounds.json"]
         and bounds["closed31_sha256"]==PINS["block31-fold.json"],"wrong old signed dependency")

    stock=dict(data["stocks.json"])
    need(set(stock)==set(ORDERS),"residual stock family differs")
    moduli={i:int(h,16) for i,h in stock.items()}
    combined=prod(moduli.values())
    floors={i:first(B,1,o) for i,o in ORDERS.items()}
    for i,order in ORDERS.items():
        modulus=moduli[i]
        need(gcd(modulus,combined//modulus)==1 and order%32==16
             and (order%9==0 or i==31) and pow(3,order,modulus)==1
             and all(gcd(pow(3,order//p,modulus)-1,modulus)==1 for p in prime_divisors(order)),
             "block order or ownership differs")

    folds={b:data[f"block{b}-fold.json"] for b in (30,31,33)}
    for b,fold in folds.items():
        joined=report["blocks"][str(b)]
        need((fold["phase"],fold["key"],fold["whole_branch_gcd"])==(9,list(OLD),1)
             and joined==dict(covered=fold["covered_count"],gaps=[],whole_gcd=1,
                              fold_sha256=PINS[f"block{b}-fold.json"]),"different prior fold")
    old30=bounds["factor_intervals"]["30"]
    last30=old30["last"]
    n30=old30["count"]
    tail=data["block30-tail.json"]
    need(old30["first"]==first(B,1,5472) and old30["step"]==5472
         and last30==old30["first"]+(n30-1)*5472
         and folds[30]["coverage"]==[[0,n30]] and folds[30]["gaps"]==[]
         and folds[30]["covered_count"]==n30
         and folds[30]["tile_sha256"]["23"]==PINS["block30-tail.json"]
         and folds[30]["interval_receipts"][-1]["receipt_sha256"]==PINS["block30-tail.json"]
         and tail["indices"][-1]==n30 and tail["last"]==last30
         and tail["block30_sha256"]==digest(stock[30].encode())
         and gcd(int(tail["primary"]["product_hex"],16),moduli[30])==1,"wrong block-30 stock or hull")
    interval_partition(folds[30]["interval_receipts"],n30)

    residue31,d31=bounds["block31_residue"],bounds["block31_step"]
    last31=bounds["block31_floor"]-d31
    n31=folds[31]["covered_count"]
    need((residue31,d31,last31)==(56849,93024,373968869086193)
         and last31==first(B,residue31,d31)+(n31-1)*d31
         and last31<=isqrt(bounds["u_raw_inclusive"][1])<last31+d31
         and folds[31]["coverage"]==[[0,n31]] and folds[31]["gaps"]==[]
         and folds[31]["block31_sha256"]==digest(stock[31].encode()),"wrong block-31 stock or hull")
    need((residue31%9,residue31%32,residue31%323)==(5,17,1),"wrong block-31 class")
    interval_partition(folds[31]["interval_receipts"],n31)

    lanes={row["x_mod17"]:row for row in scope["lanes"]}
    final=folds[33]
    product=int(final["covered_product_hex"],16)
    need(gcd(product,moduli[33])==1 and digest(format(product,"x").encode())==final["covered_product_sha256"]
         and final["remaining_addresses"]==0 and final["receipt_count"]==160
         and sum(lane["count"] for lane in lanes.values())==scope["lane_total"]==final["covered_count"],
         "block-33 product or total differs")
    pins=set()
    for r,lane in lanes.items():
        record=final["lanes"][str(r)]
        length=lane["count"]
        need(lane["step"]==279072 and lane["first"]==first(B,lane["residue"],279072)
             and lane["first"]%16416==1 and lane["first"]%17==r
             and lane["last"]==lane["first"]+(length-1)*279072
             and record["coverage"]==[[0,length]] and record["gaps"]==[],"wrong block-33 lane")
        new=interval_partition(record["receipts"],length)
        need(not pins & new,"duplicate block-33 receipt")
        pins.update(new)
    need(len(pins)==160 and set(final["lanes"])=={str(r) for r in lanes},"wrong lane receipt union")
    return loads(projection),F,B,el,eu,floors,last30,last31,lanes


def compatible_rules(floors):
    rules=[((i,),o,floors[i]) for i,o in ORDERS.items()]
    rules.extend(((i,k),gcd(ORDERS[i],ORDERS[k]),floors[i]*floors[k])
                 for i,k in combinations_with_replacement(ORDERS,2))
    need(all(STRIDE%order==0 for _,order,_ in rules),"allocations require other CRT precision")
    return rules


def cover(b,partner,cap,u9,u32,r17,hi30,hi31,lanes):
    if b==31 and partner!=31 and (u9,u32)==(5,17) and cap<=hi31:
        return 31
    if b==30 and cap<=hi30:
        return 30
    if b==33 and (partner is None or ORDERS[partner]%17==0) and r17 in lanes and cap<=lanes[r17]["last"]:
        return 33
    return None


def oriented_hits(edge,hi,u9,u32,r17,floors,hi30,hi31,lanes):
    limits=(u9,u32,r17,hi30,hi31,lanes)
    if len(edge)==1:
        hit=cover(edge[0],None,hi,*limits)
        return {edge:tuple(x for x in (hit,) if x)}
    a,b=edge
    orientations=((a,b),) if a==b else ((a,b),(b,a))
    return {(i,k):tuple(sorted(set(filter(None,(
        cover(i,k,min(isqrt(hi),hi//floors[k]),*limits),
        cover(k,i,hi//floors[i],*limits))))))
        for i,k in orientations}


def check_window(window, roots, rules, F, el, eu, floors, hi30, hi31, lanes):
    key=(window["s"],window["phase"])
    E=F*key[0]
    lo,hi=window["physical"]
    need((lo,hi)==(ceil(el,E),eu//E),"different original height")
    u32=key[1]*pow(E,-1,32)%32
    u3=roots[str(key[1])]*(1+3**18)*pow(E,-1,THREE)%THREE
    if key==OLD:
        need(window["counts"][8]==1960786626833143,"wrong sealed row")
        return dict(key=key,status="previously_sealed",before=window["counts"][8],after31=0,after=0,
                    reason="immutable_3016")
    before=after31=after=0
    initial=set()
    remaining=set()
    removed=set()
    survivors17=set()
    witness=None
    for r,base,top,_,deep,alpha,gamma,counts in window["states"]:
        need(base%323==r and base%32==u32 and top==(hi-base)//P,"old band geometry differs")
        res=base+P*((u3-base)*INVERSE%THREE)
        need(res%THREE==u3 and (alpha+gamma*3**18-res//P)%THREE==0,"signed CRT class differs")
        active=[]
        for edge,order,floor in rules:
            start=ceil(max(lo,floor)-base,P)
            if (res-1)%order==0 and start<=top:
                active.append((edge,start,count(max(lo,floor),hi,res,STRIDE)))
        need(deep is not None and [[list(edge),start] for edge,start,_ in active]==deep[1],
             "archived allocation labels differ")
        n=max((n for _,_,n in active),default=0)
        need(n==counts[8],"per-band exact count differs")
        before+=n
        live=[]
        live31=[]
        for edge,start,quantity in active:
            if quantity==0:
                continue
            initial.add(edge)
            hits=oriented_hits(edge,hi,u3%9,u32,r%17,floors,hi30,hi31,lanes)
            if any(31 not in blocks for blocks in hits.values()):
                live31.append(quantity)
            for orient,blocks in hits.items():
                if blocks:
                    removed.add((orient,blocks))
                    continue
                live.append(quantity)
                remaining.add(orient)
                survivors17.add(r%17)
                if witness is None:
                    u=first(base+P*start,res,STRIDE)
                    need(lo<=u<=hi and el<=E*u<=eu and u%32==u32 and u%THREE==u3,
                         "reported geometric control outside signed window")
                    witness=dict(u=u,e=E*u,orientation=orient)
        after+=max(live,default=0)
        after31+=max(live31,default=0)
    need(before==window["counts"][8] and 0<=after<=after31<=before,"whole signed projection differs")
    if before==0:
        state,reason="empty","zero_original_signed_projection"
    elif after==0:
        state,reason="transfer_closed","block31" if after31==0 else "blocks30_33"
    else:
        state,reason="open","surviving_orientations"
    return dict(key=key,status=state,reason=reason,before=before,after31=after31,after=after,
                u_mod9=u3%9,u_mod32=u32,max_pair_factor=hi//min(floors.values()),
                initial_allocations=sorted(initial),remaining_orientations=sorted(remaining),
                removed_orientations=[dict(orientation=oriented,cover_blocks=blocks) for oriented,blocks in sorted(removed)],
                surviving_u_mod17=sorted(survivors17),projected_control=witness)


def target_control(window,row,F,B):
    lo,hi=window["physical"]
    need((row["before"],row["after"],row["remaining_orientations"],row["u_mod9"],row["u_mod32"])==
         (8127205496,387009786,[(31,),(31,31)],5,17),"target split differs")

    def residue(a):
        b=17 if a%3==2 else 1
        return crt(crt(1,323,b,32),323*32,a,9)

    pairs=tuple((a,b) for a,b in combinations_with_replacement((1,2,4,5,7,8),2)
                if a*b%9==5)
    need(pairs==((1,5),(2,7),(4,8)) and residue(5)==56849
         and hi//B<=373968869086193,"discarded unordered pair outside old cover")
    roles=[]
    removed=0
    for a,b in pairs:
        for x,y in ((a,b),(b,a)):
            rx,ry=residue(x),residue(y)
            cap=min(isqrt(hi),hi//first(B,ry,93024))
            addresses=count(B,cap,rx,93024)
            if (a,b)==(1,5):
                removed+=addresses
            else:
                roles.append(dict(smaller_mod9=x,larger_mod9=y,smaller_mod93024=rx,
                                  first=first(B,rx,93024),upper=cap,addresses=addresses))
    need({r["smaller_mod93024"] for r in roles}=={25841,31009,62017,87857}
         and (sum(r["addresses"] for r in roles),removed)==(7447280,3723640),
         "oriented paired count differs")
    # Each of these remaining orientations has the same projected u
    # support as the separately eligible singleton. Never add those counts.
    need(row["surviving_u_mod17"]==[1] and lo>first(B,1,5168)**2,"singleton projection assumptions differ")
    # The lone block-31 singleton has u=1 mod 323. Its remaining 32 and
    # 3**19 classes are already fixed by the signed window.
    singleton=0
    singleton_classes=[]
    for r,base,_,_,deep,alpha,gamma,counts in window["states"]:
        if r!=1 or not any(edge==[31] for edge,_ in deep[1]):
            continue
        phase=(alpha+gamma*3**18)%THREE
        residue_u=base+P*phase
        number=count(lo,hi,residue_u,STRIDE)
        if number:
            singleton_classes.append(dict(first=first(lo,residue_u,STRIDE),
                                          stride=STRIDE,addresses=number))
        singleton+=number
    need(len(singleton_classes)==1 and singleton==row["after"] and (hi-lo)//B<STRIDE,"singleton or unique cofactor differs")
    return dict(key=row["key"],physical_u=[lo,hi],denominator=F*row["key"][0],
                singleton_projected_addresses=singleton,singleton_progression=singleton_classes[0],paired_roles=roles,
                paired_smaller_addresses=7447280,
                paired_smaller_addresses_without_transfer=11170920,
                maximum_cofactor_width=(hi-lo)//B,cofactor_stride=STRIDE)


def replay(root):
    p,F,B,el,eu,floors,hi30,hi31,lanes=authenticate(root)
    need(p["period"]==P and p["root_modulus"]%THREE==0
         and (p["root"]["1"]+p["root"]["17"])%p["root_modulus"]==0,"archived root contract differs")
    rules=compatible_rules(floors)
    rows=[check_window(w,p["root"],rules,F,el,eu,floors,hi30,hi31,lanes) for w in p["windows"]]
    lookup={r["key"]:r for r in rows}
    need(len(rows)==len(lookup)==74 and set(lookup)=={(s,sign) for s in S_VALUES for sign in (1,17)},
         "missing key or duplicate key")
    need({r["key"] for r in rows if r["status"]=="empty"}==EMPTY
         and {r["key"] for r in rows if r["reason"]=="block31"}==VIA31
         and {r["key"] for r in rows if r["reason"]=="blocks30_33"}==VIA30_33
         and {r["key"] for r in rows if r["status"]=="previously_sealed"}=={OLD},"key map differs")
    need(sum(r["before"] for r in rows)==p["by_phase"][8]==4939057114990542
         and sum(r["after"] for r in rows)==2903433334646412,"projection totals differ")
    positive=lookup[6529,1]
    near=lookup[55777,1]
    bad_move=lookup[1,1]
    need((positive["before"],positive["after"])==(4204474310867,0)
         and (near["before"],near["after"],near["surviving_u_mod17"])==(492156494172,246078247088,[7,8,9,10])
         and (bad_move["u_mod9"],bad_move["u_mod32"])==(4,1)
         and bad_move["before"]==bad_move["after"]==1960786626833142,"transfer controls differ")
    target=next(w for w in p["windows"] if (w["s"],w["phase"])==(633313,17))
    return dict(phase=9,source_commit="1a43c693f52966548e453250017e3fd3d3be2db7",
                status_counts=dict(Counter(r["status"] for r in rows)),
                keys=rows,open_reduced=sum(r["status"]=="open" and r["after"]<r["before"] for r in rows),
                projection_removed_in_new_keys=sum(r["before"]-r["after"] for r in rows if r["key"]!=OLD),
                controls=dict(complete=positive,adversarial_open=near,wrong_phase=bad_move,
                              paired_and_singleton=target_control(target,lookup[633313,17],F,B)))


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    args=parser.parse_args()
    print(canonical(replay(args.inputs)).decode(),end="")

