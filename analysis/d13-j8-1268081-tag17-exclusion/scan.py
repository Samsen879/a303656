#!/usr/bin/env python3
"""Cold-replay the single shortest complete j=8 plan in the declared shortlist."""
from argparse import ArgumentParser
from math import gcd, prod
from pathlib import Path
from subprocess import run

from replay import (HERE, ROOT, STREAM, TILE, canonical, digest, module, native,
                    need, pinned, ranking)

KEY = (1268081,17)
SOURCE_SHA = "0e18e46b5dddaae64a8df78278bed8e81c49f9c79a51ccd4e9d47fb5d788a0af"


def band_partners(lane,p,D,alternate=False):
    out=[]
    for r in lane["partner_classes"]:
        if not r["p_first"]<=p<=r["p_last"]:
            continue
        lo=max(p+1,-(-r["band_first"]//p),r["q_first"])
        hi=min(r["q_last"],r["band_last"]//p)
        if lo>hi:
            continue
        W=r["step"]
        if alternate:
            # Use indices in the q progression rather than evaluating q mod D.
            q0=r["q_first"]
            diff=r["band_first"]-p*q0
            need(diff%W==0 and D%W==0,"broken local product class")
            d=D//W
            root=(diff//W)*pow(p,-1,d)%d
            i=-(-(lo-q0)//W)
            q=q0+W*(i+(root-i)%d)
        else:
            root=r["band_first"]*pow(p,-1,D)%D
            need(root%W==r["q_residue"],"wrong partner residue")
            q=lo+(root-lo)%D
        for v in range(q,hi+1,D):
            out.append((p,v,r["state"],r["owners"][0],r["owners"][1]))
    return sorted(set(out))


def invoke(binary,lane,stock,lo,hi,mode):
    request=f'{stock:x} {lane["first"]} {lane["step"]} {lane["terms"]} {lo} {hi}\n'
    return run([str(binary),mode],input=request,encoding="ascii",capture_output=True,
               check=True,timeout=15).stdout


def tiles(binary,lane,stock,lo,hi):
    one=invoke(binary,lane,stock,lo,hi,"forward")
    two=invoke(binary,lane,stock,lo,hi,"retile")
    need(one==two,"cold tile product/hit disagreement")
    result=[]
    expected=lo
    for line in one.splitlines():
        i,j,first,last,v,g,*hits=line.split()
        i,j,first,last=map(int,(i,j,first,last))
        stride=lane["step"]
        value,common=int(v,16),int(g,16)
        found=list(map(int,hits))
        need(i==expected and j==min(hi,i+TILE) and first==lane["first"]+i*stride and
             last==lane["first"]+(j-1)*stride and 0<=value<stock and
             gcd(value,stock)==common and found==sorted(set(found)) and
             all(first<=p<=last and (p-first)%stride==0 and stock%p==0 for p in found),
             "bad lane tile geometry or stock receipt")
        result.append(dict(lane=lane["id"],span=[i,j],first=first,last=last,product=v,gcd=g,hits=found))
        expected=j
    need(expected==hi,"incomplete tile interval")
    return result,digest(one.encode("ascii"))


def geometry(p):
    return p["D"],p["E"],p["physical"]


def candidates(p,lane,hits,stocks,values,literal):
    D,E,(lo,hi)=geometry(p)
    N=values[2]
    out=[]
    for x in hits:
        pairs=band_partners(lane,x,D)
        need(pairs==band_partners(lane,x,D,True),"exact partner paths disagree")
        for x,y,state,i,k in pairs:
            u=x*y
            need(lo<=u<=hi and stocks[i]%x==0 and i==lane["owner"],
                 "literal candidate left signed window or lost owner")
            e=E*u
            rem=N%e
            item=dict(p=x,q=y,band=state,owners=[i,k],e=e,N_mod_e=rem,
                      q_owner_divides=stocks[k]%y==0)
            if item["q_owner_divides"]:
                need(rem==0,"owned factors did not divide original N")
            if rem==0:
                item["literal"]=literal(e,values)
            out.append(item)
    return out


def fold(p,all_tiles,actual_traces):
    by_lane={r["id"]:[] for r in p["lanes"]}
    for t in all_tiles:
        by_lane[t["lane"]].append(t)
    gaps=[]
    count=0
    for lane in p["lanes"]:
        i=lane["id"]
        cursor=0
        for t in sorted(by_lane[i],key=lambda r:r["span"]):
            a,b=t["span"]
            need(cursor<=a<b<=lane["terms"] and a%TILE==0 and b==min(a+TILE,lane["terms"]),
                 "duplicate, overlapping or partial tile")
            if a>cursor:
                gaps.append([i,cursor,a])
            cursor=b
            count+=b-a
        if cursor<lane["terms"]:
            gaps.append([i,cursor,lane["terms"]])
    surviving=[item for item in actual_traces if item["N_mod_e"]==0]
    excluded=None if gaps else all(not all(t["literal"]["exact_squares"]) for t in surviving)
    return dict(terms=count,tiles=len(all_tiles),gaps=gaps,original_divisors=len(surviving),excluded=excluded)


def scalar_control(binary,p,lane,stock,lo,hi,N):
    pieces,stream=tiles(binary,lane,stock,lo,hi)
    need(len(pieces)==1,"control must fit single tile")
    T=pieces[0]
    factors=range(T["first"],T["last"]+1,lane["step"])
    need(T["hits"]==[x for x in factors if stock%x==0],"independent scalar ownership differs")
    independent=1
    for i in range(0,len(factors),128):
        independent=independent*prod(factors[i:i+128])%stock
    need(T["product"]==format(independent,"x"),"independent scalar product differs")
    D,E,_=geometry(p)
    raw=[]
    adverse=None
    for x in factors:
        direct=band_partners(lane,x,D)
        need(direct==band_partners(lane,x,D,True),"independent band slice disagrees")
        raw.extend(direct)
        if direct and adverse is None:
            a,b,z,i,k=direct[0]
            e=E*a*b
            if N%e:
                adverse=dict(p=a,q=b,band=z,owners=[i,k],e=e,N_mod_e=N%e)
    return dict(lane=lane["id"],span=[lo,hi],first=T["first"],last=T["last"],
                parity=[(hi-lo+1)//2,(hi-lo)//2],pair_count=len(raw),
                pair_sha256=digest(canonical(raw)),tile_sha256=stream,nondivisor=adverse)


def totals(prior,excluded):
    rows=[{k:p[k] for k in ("j","empty","covered","open")} for p in prior["phases"]]
    for j in (7,8,8):
        rows[j-1]["covered"]+=1
        rows[j-1]["open"]-=1
    old=rows[-1].copy()
    if excluded:
        rows[-1]["covered"]+=1
        rows[-1]["open"]-=1
    need(all(r["empty"]+r["covered"]+r["open"]==74 for r in rows),"original key scope changed")
    return dict(before_j8=old,by_phase=rows,
                all_j1_through_j8={k:sum(r[k] for r in rows) for k in ("empty","covered","open")})


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",required=True,type=Path)
    parser.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    parser.add_argument("--engine",required=True,type=Path)
    parser.add_argument("--compare",type=Path)
    options=parser.parse_args()
    plans,prior,stocks,values,endpoints=native(options.inputs,options.receiver)
    rank=ranking(plans)
    planned=next(r for r in plans if r["key"]==KEY)
    need(tuple(rank[0]["key"])==KEY and planned["terms"]==633639 and
         not planned["singleton_windows"] and len(planned["lanes"])==5 and
         planned["old_live_orientations"]==[(31,33),(33,31)] and
         planned["old_live_band_orientations"]==8,
         "changed single authorized replay or not complete")
    E=planned["E"]
    g,H,N,_,sigma=values
    Q=3**17
    need(g%Q==0 and all(
         E*u%32==KEY[1] and (sigma-(13*H*E*u)**2)%Q==3**16
         for lane in planned["lanes"] for row in lane["partner_classes"]
         for u in (row["band_first"],row["band_last"])),
         "original signed depth or physical endpoints changed")
    modulus=stocks[31]*stocks[33]
    need(gcd(E,modulus)==gcd(stocks[31],stocks[33])==1 and (N//E)%modulus==0,
         "wrong actual stock ownership")
    pinned(STREAM/"products.cpp",SOURCE_SHA)
    literal=module(STREAM/"replay.py","bf9c2e04fa5d7955ce9e89deece211092289d93ff6b7fd60543a5c4f6e0452af")["literal"]
    binary=options.engine.resolve()
    all_tiles=[]
    summaries=[]
    pairs=[]
    for lane in planned["lanes"]:
        owner=lane["owner"]
        stock=stocks[owner]
        piece,stream=tiles(binary,lane,stock,0,lane["terms"])
        whole=prod(int(t["product"],16) for t in piece)%stock
        hits=[p for t in piece for p in t["hits"]]
        pairs.extend(candidates(planned,lane,hits,stocks,values,literal))
        summaries.append(dict(lane=lane["id"],owner=owner,whole_gcd=format(gcd(whole,stock),"x"),
                              product_hex=format(whole,"x"),stream_sha256=stream,hits=hits))
        all_tiles.extend(piece)
    final=fold(planned,all_tiles,pairs)
    omitted=fold(planned,all_tiles[:-1],[])
    tail=all_tiles[-1]
    need(not final["gaps"] and final["terms"]==633639 and final["tiles"]==10 and
         omitted["excluded"] is None and omitted["gaps"]==[[tail["lane"],*tail["span"]]],
         "whole result or last omission does not match coverage")
    try:
        fold(planned,all_tiles+[tail],pairs)
    except ValueError:
        pass
    else:
        raise ValueError("duplicate shortened tile accepted")
    sample=[]
    for lane in (planned["lanes"][0],planned["lanes"][-1]):
        sample.append(scalar_control(binary,planned,lane,stocks[lane["owner"]],0,4096,N))
    need(all(x["nondivisor"] for x in sample),"missing native nondivisor in one direction")
    lane=planned["lanes"][-1]
    last=scalar_control(binary,planned,lane,stocks[lane["owner"]],*tail["span"],N)
    need([last["first"],last["last"]]==[tail["first"],tail["last"]] and
         sum(last["parity"])==tail["span"][1]-tail["span"][0]<TILE,
         "wrong shortened tile geometry")
    answer=canonical(dict(tag=1694572635,phase=8,key=KEY,original_e_inclusive=endpoints,
                          original_squares=["sigma-(g*(N/e)-13*H*e)^2",
                                            "sigma+52*A-(g*(N/e)-13*H*e)^2"],
                          rank=rank,plan=planned,tiles=all_tiles,lane_summaries=summaries,
                          physical_pairs=pairs,fold=final,omission=omitted,duplicate_rejected=True,
                          shortened_control=last,native_controls=sample,
                          ledger=totals(prior,final["excluded"])))
    if options.compare:
        need(answer==options.compare.read_bytes(),"cold receipt differs")
    print(answer.decode("ascii"),end="")


if __name__=="__main__":
    main()
