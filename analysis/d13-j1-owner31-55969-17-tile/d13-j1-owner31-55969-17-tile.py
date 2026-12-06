#!/usr/bin/env python3
"""
New shared tile for the original shallow D13 (55969,17) residue 62017.
Two exact traversals of this single authorized interval. Earlier unit products
are read as pinned receipts and never regenerated.

Usage from the existing atlas and tiling receipt directory:
  python3 -I -B d13-j1-owner31-55969-17-tile.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY RECEIPT_279089 RECEIPT_148417
"""
import json
import sys
from hashlib import sha256
from math import gcd, prod
from pathlib import Path

ATLAS_CODE="bb971db70890a74aa97538b81485855b047ec0e191d0dd78851f97c41a47135d"
ATLAS_RECEIPT="5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
STOCKS_SHA="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
STOCK31_SHA="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
TARGET=(55969,17)
PLAN_SHA="b665e0488921612a26e15e15d5fc23cd8f1e8fe0775cabaed8208b20f28e54c6"
PRIOR_UNIT_SHA="0e5ce01cabefbc3d5f800ffe90c8a632ee61d5ccb7c94a770dd27328e4df433f"
R,D=62017,279072
FIRST,LAST,N=1369261527649,1580744242753,757808
BLOCK=509
MID=(N//BLOCK//2)*BLOCK
MID_END=MID+BLOCK
LANES=11

def need(ok,why):
    if not ok:
        raise ValueError(why)

def canon(x):
    return (json.dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()

def sha(x):
    return sha256(x).hexdigest()

def hexsha(x):
    return sha(format(x,"x").encode())

def pin(path,h):
    b=path.read_bytes()
    need(sha(b)==h,f"wrong pinned bytes for {path}")
    return b

def addr(i):
    return FIRST+D*i

def count(xs):
    return sum((b-a)//D+1 for a,b in xs)

def size(x):
    return sum(count(v) for v in x.values())

def overlap(X,Y):
    return [(max(a,c),min(b,d)) for a,b in X for c,d in Y
            if a%D==c%D and max(a,c)<=min(b,d)]

def subtract(xs,cut):
    out=[]
    lo,hi=cut
    for a,b in xs:
        need(a%D==b%D==R and a<=b,"wrong residue in subtraction")
        if b<lo or a>hi:
            out.append([a,b])
        else:
            if a<lo:
                out.append([a,lo-D])
            if b>hi:
                out.append([hi+D,b])
    return out

def contiguous(M):
    blocks=[]
    rest=1
    last_short=None
    dropped_middle=1
    for a in range(0,N,BLOCK):
        b=min(a+BLOCK,N)
        if b==N:
            penult=prod(range(addr(a),addr(N-1),D))%M
            p=penult*addr(N-1)%M
            last_short=rest*penult%M
        else:
            p=prod(range(addr(a),addr(b),D))%M
        blocks.append([a,b,hexsha(p)])
        rest=rest*p%M
        if a!=MID:
            dropped_middle=dropped_middle*p%M
    need(blocks[0][0]==0 and blocks[-1][1]==N
         and sum(b-a for a,b,_ in blocks)==N
         and all(x[1]==y[0] for x,y in zip(blocks,blocks[1:]))
         and [b for a,b,_ in blocks if a==MID]==[MID_END],
         "contiguous tiles have a coverage error")
    return (rest,last_short,dropped_middle),blocks

def reverse_lane(M,r):
    hi=N-1-(N-1-r)%LANES
    sums=[0,0,0]
    partial=[1,1,1]
    for top in range(hi,r-1,-31*LANES):
        groups=[[],[],[]]
        stop=max(top-31*LANES,r-1)
        for i in range(top,stop,-LANES):
            where=2 if i==N-1 else 1 if MID<=i<MID_END else 0
            groups[where].append(addr(i))
        for j,g in enumerate(groups):
            partial[j]=partial[j]*prod(g)%M
            sums[j]+=len(g)
    k=range(r,hi+1,LANES)
    in_mid=len(range(MID+(r-MID)%LANES,MID_END,LANES))
    final=int((N-1)%LANES==r)
    need(hi<N<=hi+LANES and sums==[len(k)-in_mid-final,in_mid,final],
         "reverse lane coverage or omission classification differs")
    base,middle,tail=partial
    values=(base*middle*tail%M,base*middle%M,base*tail%M)
    return values,dict(residue=r,first=r,last=hi,counts=sums,
                       full=hexsha(values[0]),omit_last=hexsha(values[1]),
                       omit_middle=hexsha(values[2]))

def verify_stock(inputs):
    h=dict(json.loads(pin(inputs/"stocks.json",STOCKS_SHA)))[31]
    M=int(h,16)
    m,rem=divmod((3**2584+1)*(3**8+1),(3**152+1)*(3**136+1)*149873)
    need(rem==0 and M==m and M.bit_length()==3635 and sha(h.encode())==STOCK31_SHA
         and pow(3,5168,M)==1 and all(gcd(pow(3,5168//p,M)-1,M)==1 for p in (2,17,19)),
         "wrong literal owner31 stock or order")
    return M


def reproject(code,args,end_cert):
    # Both prior prefixes and this tile are adjacent in the same exact stock.
    # Apply the proved floor to either occurrence of owner31.
    mark="    by_key={}\n"
    stop="    tables=[]\n"
    need(code.count(mark)==code.count(stop)==1,"unexpected pinned replay shape")
    code=code.replace(mark,
        f"    carried[{R}]=(carried[{R}][0],{end_cert})\n"+mark)
    env={"__name__":"atlas_metadata","__file__":"atlas"}
    exec(compile(code.split(stop)[0]+"    return by_key\n","atlas","exec"),env)
    return env["run"](*args)

def js_intervals(w):
    return {str(c):[list(p) for p in spans] for c,spans in w["after"].items()}

def merge(xs,r=R):
    merged=[]
    for a,b in sorted(xs):
        need(a%D==b%D==r and a<=b,"foreign address in same-stock union")
        if merged and a<=merged[-1][1]+D:
            merged[-1][1]=max(b,merged[-1][1])
        else:
            merged.append([a,b])
    return merged

def difference(xs,delete):
    kept=list(xs)
    for lo,hi in delete:
        updated=[]
        for a,b in kept:
            if lo>b or hi<a:
                updated.append([a,b])
                continue
            if a<lo:
                updated.append([a,lo-D])
            if b>hi:
                updated.append([hi+D,b])
        kept=updated
    return kept

def main(args,root):
    atlas=json.loads(pin(root/"d13-j1-owner31-projection-atlas-receipt.json",ATLAS_RECEIPT))
    code=pin(root/"d13-j1-owner31-projection-atlas.py",ATLAS_CODE).decode()
    current=json.loads(pin(root/"d13-j1-owner31-minimal-tiles-receipt.json",PLAN_SHA))
    prior=json.loads(pin(root/"d13-j1-owner31-shared-62017-receipt.json",PRIOR_UNIT_SHA))
    need(current["j"]==1 and current["receiver"]==atlas["receiver"]==prior["receiver"]
         and current["stock31_sha256"]==prior["stock_sha256"]==STOCK31_SHA
         and current["plan"]["stride"]==D and current["plan"]["residue"]==R
         and current["plan"]["first_tile"]==[FIRST,LAST]
         and current["plan"]["first_tile_terms"]==N
         and tuple(current["plan"]["first_tile_whole_class"])==TARGET
         and not current["plan"]["evaluated"] and addr(N-1)==LAST,
         "unexpected signed plan or arithmetic endpoint")
    initial=atlas["triple_control"]["prior_unit"]
    need(prior["interval"]==current["existing_unit_interval"] and
         prior["interval"][0]==initial[1]+D and prior["interval"][1]+D==FIRST and
         prior["stride"]==D and prior["residue"]==R and prior["gcd"]==1 and
         all(x%D==R for x in [*initial,*prior["interval"],FIRST,LAST]),
         "preceding certificates are not adjacent in the target stock")
    M=verify_stock(args[0])
    need(hexsha(int(prior["product_hex"],16))==prior["product_sha256"] and
         gcd(int(prior["product_hex"],16),M)==1,"prior receipt stock mismatch")
    old_atlas={tuple(k):v for k,v in atlas["by_key"]}
    old_deltas={tuple(v["key"]):v for v in current["transfer"]["new_key_deltas"]}
    before=reproject(code,args,prior["interval"][1])
    need(set(before)==set(old_atlas) and len(before)==42 and
         current["signed_keys_open"]==atlas["live_keys"]==47,
         "current live sign inventory differs")
    direct={}
    for k,rec in before.items():
        before_set=js_intervals(rec)
        old=old_atlas[k]
        x=old_deltas.get(k)
        need(rec["rows"]==old["rows"] and rec["non31"]==old["non31"],
             "before projection changed native orientation inventory")
        if x:
            need(size(before_set)==x["remaining_terms"] and
                 sorted(map(int,before_set))==x["remaining_classes"] and
                 before_set.get(str(R),[])==x["residue_after"],
                 "currently adopted tiler update differs")
        else:
            need(before_set==old["after"],"unexpected change to a live key")
        hit=overlap(before_set.get(str(R),[]),[(FIRST,LAST)])
        if hit:
            direct[k]=hit
    need(js_intervals(before[TARGET])[str(R)]==[[FIRST,LAST]] and len(direct)==20
         and merge(t for v in direct.values() for t in v)==[[FIRST,LAST]],
         "entire planned class or shared union differs")

    values,tiles=contiguous(M)
    reverse=[reverse_lane(M,j) for j in range(LANES)]
    expected=tuple(prod(v[i] for v,_ in reverse)%M for i in range(3))
    need(expected==values and sum(sum(v["counts"]) for _,v in reverse)==N and
         sum(v["counts"][1] for _,v in reverse)==MID_END-MID and
         sum(v["counts"][2] for _,v in reverse)==1,
         "independent retiling product or coverage differs")
    full,without_last,without_mid=values
    need(full!=without_last and full!=without_mid and without_last*LAST%M==full,
         "omitted-fold residue controls fail")
    d=gcd(full,M)
    receipt=dict(target=TARGET,receiver=atlas["receiver"],j=1,owner=31,
        stock31_sha256=STOCK31_SHA,plan_sha256=PLAN_SHA,prior_certificate_sha256=PRIOR_UNIT_SHA,
        interval=[FIRST,LAST],stride=D,residue=R,terms=N,product_hex=format(full,"x"),
        product_sha256=hexsha(full),gcd=d,unit=d==1,blocks=len(tiles),
        blocks_sha256=sha(canon(tiles)),reverse_lanes=[v for _,v in reverse],
        omissions=[
            dict(gap=[N-1,N],actual=[LAST,LAST],terms=N-1,
                 product_sha256=hexsha(without_last),partial_gcd=gcd(without_last,M),
                 whole_gcd=None),
            dict(gap=[MID,MID_END],actual=[addr(MID),addr(MID_END-1)],
                 terms=N-(MID_END-MID),product_sha256=hexsha(without_mid),
                 partial_gcd=gcd(without_mid,M),whole_gcd=None)])
    if d!=1:
        receipt.update(applied=[],closed_keys=[],reason="nonunit requires original factor investigation")
        return receipt

    after=reproject(code,args,LAST)
    need(set(after)==set(before),"native key inventory changes after stock prefix")
    changes=[]
    closed=[]
    companion_by_class={}
    for k,rec in before.items():
        prev=js_intervals(rec)
        final=js_intervals(after[k])
        direct_remainder=dict(prev)
        if str(R) in direct_remainder:
            direct_remainder[str(R)]=subtract(prev[str(R)],(FIRST,LAST))
            if not direct_remainder[str(R)]:
                direct_remainder.pop(str(R))
        local=count(direct.get(k,[]))
        need(after[k]["rows"]==rec["rows"] and after[k]["non31"]==rec["non31"] and
             all(overlap(xs,direct_remainder.get(c,[]))==[tuple(x) for x in xs]
                 for c,xs in final.items()) and size(prev)-size(direct_remainder)==local,
             "projected change exceeds the native stock-floor rule")
        extra=size(direct_remainder)-size(final)
        companion={c:difference(xs,final.get(c,[])) for c,xs in direct_remainder.items()}
        companion={c:xs for c,xs in companion.items() if xs}
        need(size(companion)==extra and
             not overlap(companion.get(str(R),[]),[(FIRST,LAST)]),
             "companion floor matches direct certified image")
        for c,xs in companion.items():
            companion_by_class.setdefault(c,[]).extend(xs)
        if local or extra:
            changes.append(dict(key=k,direct=local,companion_extra=extra,
                companion_ranges=companion,residue_before=prev.get(str(R),[]),residue_after=final.get(str(R),[]),
                cleared_classes=sorted(set(map(int,prev))-set(map(int,final))),
                classes_left=sorted(map(int,final)),projection_terms_left=size(final),
                native_non31_arms=rec["non31"]))
        if not final and not rec["non31"]:
            closed.append(k)
    target=next(v for v in changes if v["key"]==TARGET)
    need(not target["residue_after"] and target["classes_left"] and not closed and
         all(v["direct"]==N for v in changes if v["direct"]),
         "unexpected entire-key closure or partially assigned certificate")
    incidences=sum(v["direct"] for v in changes)
    extra=sum(v["companion_extra"] for v in changes)
    cd=sum(count(merge(xs,int(c))) for c,xs in companion_by_class.items())
    receipt.update(distinct_addresses=count(merge(t for v in direct.values() for t in v)),
        companion_distinct_removed_addresses=cd,combined_distinct_removed_addresses=cd+N,
        direct_affected_keys=len(direct),direct_key_incidences=incidences,
        companion_key_incidences=extra,total_key_incidences=incidences+extra,
        applied=changes,cleared_residue_keys=[v["key"] for v in changes
                                            if R in v["cleared_classes"]],
        closed_keys=closed,signed_keys_open=atlas["live_keys"])
    return receipt

if __name__=="__main__":
    need(len(sys.argv)==7,"see usage in verifier docstring")
    root=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canon(main(tuple(map(Path,sys.argv[1:])),root)).decode(),end="")
