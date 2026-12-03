#!/usr/bin/env python3
"""
Exact owner-31 interval tiling and certificate transfer, shallow D13 j=1.

Usage from the existing atlas directory:
  python3 -I -B d13-j1-owner31-minimal-tiles.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY RECEIPT_279089 RECEIPT_148417

The atlas source and receipts in this directory are byte-pinned below.
No progression product is evaluated in this replay.

Group by authenticated stock, modulus and residue. Use integer indices
x=(p-r)/D and merge adjacent demand. An event sweep counts both the
number of distinct required addresses and the sum over the signed keys.

With per-tile span at most C and maximum bridge gap G, initially split
at each gap greater than G. At the earliest uncovered required index x
of a component, take the furthest required index at most x+C-1.
In any optimal cover the tile containing x can be trimmed to start at x
and extended there. Earlier coverage is unnecessary and any later tiles
can be shortened or dropped because the extended tile covers their
removed prefixes. Induction proves minimum tile count. Full C-tiles
within a consecutive run can be represented as one repeated record.
G=0 gives the exact cover count sum ceil(run_length/C).

For a limit of k tiles and no per-tile span cap, all gaps greater than G
must be cut. Of the remaining gaps, cut the largest first until at most
k tiles are used. The tested address count is the union cardinality
plus the lengths of the uncut gaps, so this is minimum even if ties
occur. With both a span cap and a padding cost, greedy minimum count
alone does not imply minimum padding. The small controls test this.
"""
from bisect import bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
import json
from math import gcd
from pathlib import Path
import sys

D,R=279072,62017
STOCK_SHA="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
STOCKS_SHA="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
ATLAS_SHA="5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
ATLAS_CODE_SHA="bb971db70890a74aa97538b81485855b047ec0e191d0dd78851f97c41a47135d"
UNIT_SHA="0e5ce01cabefbc3d5f800ffe90c8a632ee61d5ccb7c94a770dd27328e4df433f"
LO,HI=1177869763969,1369261248577
COVERED=[[LO,HI]]
NEW_TARGET=(74593,1)
COHORT=((1649,17),(55969,1),(55969,17))

def need(ok,reason):
    if not ok:
        raise ValueError(reason)

def sha(x):
    return sha256(x).hexdigest()

def canonical(v):
    return (json.dumps(v,sort_keys=True,separators=(",",":"))+"\n").encode()

def pin(path,h):
    raw=path.read_bytes()
    need(sha(raw)==h,f"wrong immutable input {path}")
    return raw

def index(x):
    q,r=divmod(x-R,D)
    need(r==0,"foreign CRT address")
    return q

def address(x):
    return R+D*x

def amount(xs):
    return sum((b-a)//D+1 for a,b in xs)

def size(v):
    return sum(amount(xs) for xs in v.values())

def clip(X,Y):
    return [[max(a,c),min(b,d)] for a,b in X for c,d in Y
           if a%D==c%D and max(a,c)<=min(b,d)]

def remove(xs):
    out=[]
    for a,b in xs:
        if a>HI or b<LO:
            out.append([a,b])
        else:
            if a<LO:
                out.append([a,LO-D])
            if b>HI:
                out.append([HI+D,b])
    return out

def ordered_runs(points):
    xs=[]
    for p in points:
        if xs and p==xs[-1][1]+1:
            xs[-1]=(xs[-1][0],p)
        else:
            xs.append((p,p))
    return xs

def incidence(by_key):
    ev=defaultdict(Counter)
    for k,intervals in by_key.items():
        for a,b in intervals:
            l,h=index(a),index(b)
            need(l<=h,"inverted projected interval")
            ev[l][k]+=1
            ev[h+1][k]-=1
    active=Counter()
    atoms=[]
    start=None
    for i,change in sorted(ev.items()):
        if start is not None and start<i and active:
            label=tuple(sorted(active))
            if atoms and atoms[-1][1]+1==start and atoms[-1][2]==label:
                atoms[-1]=(atoms[-1][0],i-1,label)
            else:
                atoms.append((start,i-1,label))
        active.update(change)
        need(all(0<=v<=1 for v in active.values()),"per-key input intervals overlap")
        active+=Counter()
        start=i
    need(not active,"unclosed incidence sweep")
    runs=[]
    for a,b,_ in atoms:
        if runs and a==runs[-1][1]+1:
            runs[-1]=(runs[-1][0],b)
        else:
            runs.append((a,b))
    nu=sum(b-a+1 for a,b in runs)
    ni=sum((b-a+1)*len(ks) for a,b,ks in atoms)
    need(ni==sum(amount(v) for v in by_key.values()),"sweep incidence conservation")
    return runs,atoms,nu,ni

def tile_min_count(runs,cap,max_gap):
    need(cap>=1 and max_gap>=0,"invalid tiling cap")
    if not runs:
        return []
    # Return (first index, step between tiles, tile length, repetitions).
    starts=[a for a,_ in runs]
    ends=[b for _,b in runs]
    cuts=[0]+[i for i in range(1,len(runs))
              if starts[i]-ends[i-1]-1>max_gap]+[len(runs)]
    records=[]
    for lo,hi in zip(cuts,cuts[1:]):
        j=lo
        x=starts[j]
        while j<hi:
            q=(ends[j]-x+1)//cap
            if q:
                records.append((x,cap,cap,q))
                x+=q*cap
                if x<=ends[j]:
                    continue
                j+=1
                if j<hi:
                    x=starts[j]
                continue
            bound=x+cap-1
            k=bisect_right(starts,bound,j,hi)-1
            h=min(ends[k],bound)
            records.append((x,cap,h-x+1,1))
            if h<ends[k]:
                j,x=k,h+1
            else:
                j=k+1
                if j<hi:
                    x=starts[j]
    return records

def tile_min_padding(runs,k,max_gap):
    need(k>=1 and max_gap>=0,"invalid fixed-count limit")
    if not runs:
        return []
    gaps=[runs[i+1][0]-runs[i][1]-1 for i in range(len(runs)-1)]
    order=sorted(range(len(gaps)),key=lambda j:(-gaps[j],j))
    cuts=set(order[:k-1])
    if any(g>max_gap and j not in cuts for j,g in enumerate(gaps)):
        return None
    cutpoints=[-1]+sorted(cuts)+[len(runs)-1]
    return [(runs[i+1][0],runs[j][1]) for i,j in zip(cutpoints,cutpoints[1:])]

def expand(records):
    return [(a+i*step,a+i*step+length-1) for a,step,length,n in records for i in range(n)]

def verify_plan(runs,tiles,cap,G):
    if not tiles:
        return not runs
    if not all(a<=b and b-a+1<=cap for a,b in tiles):
        return False
    if not all(b<c for (_,b),(c,_) in zip(tiles,tiles[1:])):
        return False
    covered=sum(max(0,min(b,d)-max(a,c)+1) for a,b in runs for c,d in tiles)
    return covered==sum(b-a+1 for a,b in runs) and all(
        not any(a<=b0 and a1<=b and a1-b0-1>G
                for (_,b0),(a1,_) in zip(runs,runs[1:])) for a,b in tiles)

def independent(points,cap,G,budget=None):
    # Exact pointwise DP used only on the small exhaustive controls.
    n=len(points)
    F={(n,0):0}
    for i in range(n-1,-1,-1):
        for j in range(i,n):
            w=points[j]-points[i]+1
            if w>cap or j>i and points[j]-points[j-1]-1>G:
                break
            for k in range(n-i):
                rem=F.get((j+1,k))
                if rem is not None:
                    key=(i,k+1)
                    F[key]=min(F.get(key,10**9),w+rem)
    feasible=[(k,v) for (i,k),v in F.items() if i==0 and (budget is None or k<=budget)]
    return min(k for k,_ in feasible) if budget is None else min(
        (v for _,v in feasible),default=None)

def fixtures():
    totals=[0,0]
    for m in range(1,1<<8):
        pts=[i for i in range(8) if m>>i&1]
        runs=ordered_runs(pts)
        for G in range(5):
            for C in range(1,6):
                p=expand(tile_min_count(runs,C,G))
                need(verify_plan(runs,p,C,G) and len(p)==independent(pts,C,G),
                     "small exact tile-count control")
                totals[0]+=1
            for k in range(1,len(runs)+1):
                opt=tile_min_padding(runs,k,G)
                n=None if opt is None else sum(b-a+1 for a,b in opt)
                need((opt is None or verify_plan(runs,opt,8,G)) and
                     n==independent(pts,8,G,k),"small fixed-count padding control")
                totals[1]+=1
    r=ordered_runs([0,4,5,7])
    greedy=expand(tile_min_count(r,6,3))
    alternative=[(0,0),(4,7)]
    need(greedy==[(0,5),(7,7)] and verify_plan(r,alternative,6,3),
         "span-cap padding adverse control")
    return totals

def replay_atlas(code,args,last_cert):
    # Update exactly one owner31 floor, using adjoining unit certificates.
    mark="    by_key={}\n"
    stop="    tables=[]\n"
    need(code.count(mark)==code.count(stop)==1,"unrecognized atlas replay")
    src=code.replace(mark,f"    carried[{R}]=(carried[{R}][0],{last_cert})\n"+mark)
    scope={"__name__":"atlas_metadata_only","__file__":"atlas"}
    exec(compile(src.split(stop)[0]+"    return by_key\n","atlas","exec"),scope)
    return scope["run"](*args)

def run(root,args):
    atlas=json.loads(pin(root/"d13-j1-owner31-projection-atlas-receipt.json",ATLAS_SHA))
    code=pin(root/"d13-j1-owner31-projection-atlas.py",ATLAS_CODE_SHA).decode()
    unit=json.loads(pin(root/"d13-j1-owner31-shared-62017-receipt.json",UNIT_SHA))
    stock31=dict(json.loads(pin(args[0]/"stocks.json",STOCKS_SHA)))[31]
    product=int(unit["product_hex"],16)
    need(sha(stock31.encode())==STOCK_SHA and unit["stock_sha256"]==STOCK_SHA
         and unit["atlas_sha256"]==ATLAS_SHA and unit["owner"]==31
         and unit["receiver"]==atlas["receiver"] and unit["j"]==atlas["j"]==1
         and unit["interval"]==[LO,HI] and unit["terms"]==amount(COVERED)
         and unit["stride"]==D and unit["residue"]==R and unit["gcd"]==1
         and gcd(product,int(stock31,16))==1 and
         sha(unit["product_hex"].encode())==unit["product_sha256"],
         "wrong prior product certificate, owner or signed chart")
    prior=atlas["triple_control"]["prior_unit"]
    need(prior[1]+D==LO and prior[0]%D==prior[1]%D==LO%D==HI%D==R,
         "new certificate does not extend old unit prefix")
    old={tuple(k):v for k,v in atlas["by_key"]}
    ret=tuple(tuple(u["key"]) for u in unit["applied"])
    need(len(ret)==3 and all(not x["closed"] for x in unit["applied"]),
         "prior three-key receipt state")
    after=replay_atlas(code,args,HI)
    need(set(after)==set(old),"native atlas inventory changed")
    result={}
    changes=[]
    certified={}
    dead=[]
    for k,record in old.items():
        prev=record["after"]
        hit=clip(prev.get(str(R),[]),COVERED)
        if hit:
            certified[k]=hit
        direct={c:(remove(xs) if c==str(R) else xs) for c,xs in prev.items()}
        direct={c:xs for c,xs in direct.items() if xs}
        final={str(c):[list(x) for x in xs] for c,xs in after[k]["after"].items()}
        need(after[k]["non31"]==record["non31"] and after[k]["rows"]==record["rows"]
             and all(clip(xs,direct.get(c,[]))==xs for c,xs in final.items())
             and size(prev)-size(direct)==amount(hit),"unit floor propagation changes native scope")
        if not final and not record["non31"]:
            dead.append(k)
        if size(prev)>size(final):
            changes.append(dict(key=k,already_applied=k in ret,
                directly_certified=amount(hit),companion_extra=size(direct)-size(final),
                residue_before=prev.get(str(R),[]),residue_after=final.get(str(R),[]),
                remaining_classes=sorted(map(int,final)),before_terms=size(prev),
                remaining_terms=size(final),non31_arms=record["non31"]))
        result[k]=final
    for u in unit["applied"]:
        need(result[tuple(u["key"])]==u["all_remaining"],
             "global update disagrees with an already certified signed key")
    target=next(v for v in changes if tuple(v["key"])==NEW_TARGET)
    need(not dead and target["residue_before"]==[COVERED[0]] and
         target["residue_after"]==[] and len(target["remaining_classes"])==11,
         "whole-class target or closure inventory changed")
    fresh={k:v for k,v in certified.items() if k not in ret}
    _,_,cert_union,cert_incidence=incidence(certified)
    _,_,fresh_union,fresh_incidence=incidence(fresh)
    need(len(certified)==22 and len(fresh)==19 and cert_union==fresh_union==amount(COVERED),
         "transferred unit union changed")
    incremental=sum(v["before_terms"]-v["remaining_terms"] for v in changes
                    if not v["already_applied"])
    need(incremental>=fresh_incidence,"invalid additional removal count")

    demand={k:result[k][str(R)] for k in COHORT}
    runs,atoms,unique,visits=incidence(demand)
    need(len(runs)==2,"genuine two-run control differs")
    gap=runs[1][0]-runs[0][1]-1
    hull=runs[-1][1]-runs[0][0]+1
    need(gap>0 and hull==unique+gap,"union and max-gap arithmetic")
    need(tile_min_padding(runs,1,gap-1) is None and
         tile_min_padding(runs,1,gap)==[(runs[0][0],runs[-1][1])] and
         tile_min_padding(runs,2,0)==runs,
         "actual max-gap boundary control")
    strict=tile_min_count(runs,10**6,0)
    lengths=[b-a+1 for a,b in runs]
    nt=sum(n for _,_,_,n in strict)
    need(nt==sum((x+10**6-1)//10**6 for x in lengths)
         and sum(l*n for _,_,l,n in strict)==unique,"compressed exact gap-zero control")
    shared=[(a,b) for a,b,ks in atoms if ks==tuple(sorted(COHORT))]
    short=tuple((index(a),index(b)) for a,b in demand[(55969,17)])
    need(tuple(shared)==short and len(shared)==1 and
         sum(b-a+1 for a,b in shared)==757808 and
         sum(n for _,_,_,n in tile_min_count(shared,10**6,0))==1,
         "whole-class planned tile differs")
    short_tile=[address(shared[0][0]),address(shared[0][1])]
    test_counts=fixtures()
    return dict(j=1,receiver=atlas["receiver"],stock31_sha256=STOCK_SHA,
        signed_keys_open=atlas["live_keys"],new_closed_signed_keys=dead,
        existing_unit_interval=COVERED[0],
        transfer=dict(total_affected_keys=len(certified),newly_directly_affected=len(fresh),
            unique=cert_union,key_incidences=cert_incidence,incremental_unique=fresh_union,
            incremental_direct_incidences=fresh_incidence,incremental_all_incidences=incremental,
            new_key_deltas=changes,whole_class=target),
        plan=dict(residue=R,stride=D,keys=COHORT,first_tile_whole_class=(55969,17),
            first_tile=short_tile,first_tile_terms=757808,
            atoms=[[address(a),address(b),b-a+1,ks] for a,b,ks in atoms],
            exact_runs=[[address(a),address(b)] for a,b in runs],union_terms=unique,
            incidence_terms=visits,addresses_saved=visits-unique,
            maximum_gap=gap,one_tile_span=hull,exact_uncapped_min_tiles=len(runs),
            cap=10**6,exact_capped_min_tiles=nt,cap_tiles_in_index_coordinates=strict,
            evaluated=False),fixtures=dict(min_count=test_counts[0],min_padding=test_counts[1]))

if __name__=="__main__":
    need(len(sys.argv)==7,"see replay docstring")
    root=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canonical(run(root,tuple(map(Path,sys.argv[1:])))).decode(),end="")
