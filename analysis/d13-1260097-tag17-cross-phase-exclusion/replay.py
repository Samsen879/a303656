#!/usr/bin/env python3
"""Reuse authenticated stock intervals for (1260097,17), phases 1 through 8."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TRANSFER = ROOT/"D13_qp3_1268081_phase_transfer"
BASE = ROOT/"D13_qp3_lower_phase_transfer"
J8 = ROOT/"D13_qp3_j8_one_key"
STREAM = ROOT/"D13_qp3_j8_55777_stream"
KEY = (1260097,17)
OTHER = (1260097,1)
OLD_J8 = "d80f1e0a7f5d20868e61d3bfeaf472954b43e11279bf40ce0c387d32814efa01"
OLD_J1 = "f2091173817da7c8ba31869e1f64e7d42d0eb1f3d6e26a2d3f86f6c07e028e55"
STOCKS = "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(data):
    return (dumps(data,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned(file,pin):
    raw=file.read_bytes()
    need(digest(raw)==pin,"wrong immutable source: "+str(file))
    return raw


def module(file,pin):
    pinned(file,pin)
    return run_path(str(file))


def old_covers(T,stocks,previous,j8):
    out=[dict(lane,source_sha256=OLD_J8,source_phase=8,source_lane=lane["id"])
         for lane in T["retirements"](j8,stocks)]
    need(previous["key"]==[1268081,17] and previous["new_unit"] is True and
         previous["excluded_phases"]==list(range(1,8)) and
         previous["whole"]==dict(covered=633638,excluded=True,gaps=[]),
         "wrong previous phase certificate")
    first=previous["phase_plans"][0]
    lane=first["lanes"][0]
    need(first["j"]==1 and first["key"]==[1268081,17] and
         (lane["owner"],lane["residue"],lane["step"],lane["terms"])==(31,217057,279072,126727) and
         first["transfer"][0]["gaps"]==[[0,lane["terms"]]],"wrong inherited shallow interval")
    cursor=0
    lines=[]
    owner=stocks[lane["owner"]]
    for tile in previous["new_products"]["tiles"]:
        a,b=tile["span"]
        v=int(tile["product_hex"],16)
        need(a==cursor<b==min(a+65536,lane["terms"]) and
             tile["first"]==lane["first"]+a*lane["step"] and
             tile["last"]==lane["first"]+(b-1)*lane["step"] and
             0<=v<owner and gcd(v,owner)==1 and tile["gcd_hex"]=="1" and not tile["hits"],
             "inherited shallow stock/endpoints do not match")
        lines.append(f'{a} {b} {tile["first"]} {tile["last"]} {tile["product_hex"]} 1\n')
        cursor=b
    need(cursor==lane["terms"] and digest("".join(lines).encode("ascii"))==
         previous["new_products"]["stream_sha256"],"inherited shallow product stream mismatch")
    out.append(dict(lane,id=len(out),source_sha256=OLD_J1,source_phase=1,source_lane=lane["id"]))
    return out


def missing(T,plan,covers):
    return [T["subtract"](lane,covers) for lane in plan["lanes"]]


def summarize(T,plans,covers):
    out=[]
    for plan in plans:
        lanes=missing(T,plan,covers)
        required=sum(l["terms_new"] for l in lanes)
        out.append(dict(j=plan["j"],terms=plan["terms"],inherited=plan["terms"]-required,
                        missing=required,lanes=lanes))
    return out


def uncovered_jobs(plans,summary):
    classes=defaultdict(list)
    for p,s in zip(plans,summary,strict=True):
        for lane,r in zip(p["lanes"],s["lanes"],strict=True):
            label=(lane["owner"],lane["residue"],lane["step"])
            origin=(lane["first"]-lane["residue"])//lane["step"]
            classes[label].extend((origin+a,origin+b) for a,b in r["gaps"])
    jobs=[]
    for (owner,residue,step),intervals in sorted(classes.items()):
        union=[]
        for lo,hi in sorted(intervals):
            if union and lo<=union[-1][-1]:
                union[-1][-1]=max(hi,union[-1][-1])
            else:
                union.append([lo,hi])
        for lo,hi in union:
            jobs.append(dict(id=len(jobs),owner=owner,residue=residue,step=step,
                             first=residue+lo*step,last=residue+(hi-1)*step,terms=hi-lo))
    return jobs


def pieces(T,plans,covers):
    out=[]
    for p in plans:
        for lane,r in zip(p["lanes"],missing(T,p,covers),strict=True):
            out.extend([p["j"],lane["id"],a,b] for a,b in r["gaps"])
    return out


def literal_hits(T,plans,job,evaluation,stocks,native):
    literal=module(STREAM/"replay.py","bf9c2e04fa5d7955ce9e89deece211092289d93ff6b7fd60543a5c4f6e0452af")["literal"]
    res=[]
    for tile in evaluation["tiles"]:
        for p in tile["hits"]:
            for plan in plans:
                for lane in plan["lanes"]:
                    if (job["owner"]!=lane["owner"] or p%lane["step"]!=lane["residue"] or
                            not lane["first"]<=p<=lane["last"]):
                        continue
                    for q,row in T["first_partner"](lane,p,plan["D"]):
                        hi=min(row["q_last"],row["band_last"]//p)
                        for v in range(q,hi+1,plan["D"]):
                            e=plan["E"]*p*v
                            if native[2]%e==0:
                                res.append(dict(j=plan["j"],state=row["state"],owners=row["owners"],
                                                p=p,q=v,q_owned=stocks[row["owners"][1]]%v==0,
                                                original=literal(e,native)))
    return res


def run_phase():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    parser.add_argument("--engine",type=Path)
    parser.add_argument("--compare",type=Path)
    args=parser.parse_args()
    T=module(TRANSFER/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=module(J8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    archive,F,B,EL,EU,floors,h30,h31,old=A["authenticate"](args.inputs)
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    native_values=module(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")["receiver"](args.inputs,A)
    native=native_values[:-1]
    need(native_values[-1]==[1694572635,337744603] and
         native[2]==module(args.inputs/"singleton-replay.py",G["N_SHA"])["original_N"](),
         "wrong native anchors and original N")
    text_stocks=dict(loads(pinned(args.inputs/"stocks.json",STOCKS)))
    stocks={i:int(v,16) for i,v in text_stocks.items()}
    previous=loads(pinned(TRANSFER/"receipt.json",OLD_J1))
    j8=loads(pinned(J8/"receipt.json",OLD_J8))
    covers=old_covers(T,stocks,previous,j8)
    for block in (31,33):
        need(gcd(F*KEY[0],stocks[block])==1 and (native[2]//(F*KEY[0]))%stocks[block]==0,
             "stock ownership does not divide original N/E")
    need(gcd(stocks[31],stocks[33])==1,"physical owner stocks overlap")
    def read(key,j):
        return T["bands"](G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old,native,key,j)
    plans=[read(KEY,j) for j in range(1,9)]
    other=[read(OTHER,j) for j in range(1,9)]
    for plan in plans:
        need(not plan["singletons"] and len(plan["lanes"])==5 and len(plan["states"])==8 and
             {(s,tuple(o)) for s,o in plan["old_live_orientations"]}==
             {(s,o) for s in (77,96,210,229) for o in ((31,33),(33,31))},
             "unhandled allocation or orientation")
    shallow_changes=[
        [x["state"],x["archived_allocations"],y["archived_allocations"]]
        for x,y in zip(plans[0]["states"],plans[1]["states"],strict=True)
        if x["archived_allocations"]!=y["archived_allocations"]
    ]
    need(not shallow_changes and [p["phase_mod27"] for p in plans]==[11]+[20]*7,
         "shallow allocation or residue differs")
    wanted=summarize(T,plans,covers)
    jobs=uncovered_jobs(plans,wanted)
    need([p["inherited"] for p in wanted]==[253456]*8 and
         [(j["owner"],j["residue"],j["terms"]) for j in jobs]==
         [(31,118865,130491),(31,211889,130491),(33,32833,3764),
          (33,65665,3764),(33,164161,130491),(33,213409,130491)],
         "certified unique missing stock intervals changed")
    control=T["adverse"](plans[0],plans[0]["lanes"][0],plans[0]["lanes"][0]["first"],native)
    need(control["u"]%27==11 and control["u"]%27!=plans[1]["phase_mod27"] and control["e"]%32==17,
         "shallow nondivisor fails actual phase test")
    sign_control=T["adverse"](other[0],other[0]["lanes"][0],other[0]["lanes"][0]["first"],native)
    need(sign_control["e"]%32==1 and sign_control["u"]%27==16,"wrong opposite-sign nondivisor")
    owner_pins={i:digest(text_stocks[i].encode("ascii")) for i in (31,33)}
    report=dict(tag=1694572635,key=KEY,original_e_inclusive=[EL,EU],stock_file_sha256=STOCKS,
                owner_stock_sha256=owner_pins,prior_covers=covers,plans=plans,stock_summary=wanted,
                jobs=jobs,terms_new=sum(x["terms"] for x in jobs),shallow_allocation_changes=shallow_changes,
                shallow_nondivisor=control,opposite_sign_control=sign_control,
                opposite_sign_planning_only=[dict(j=p["j"],mod27=p["phase_mod27"],missing=s["missing"])
                                              for p,s in zip(other,summarize(T,other,covers),strict=True)])
    if args.engine:
        pinned(STREAM/"products.cpp","0e18e46b5dddaae64a8df78278bed8e81c49f9c79a51ccd4e9d47fb5d788a0af")
        fresh=[]
        evaluations=[]
        for job in jobs:
            got=T["engine"](args.engine.resolve(),job,stocks[job["owner"]],0,job["terms"])
            evaluations.append(dict(job=job["id"],**got))
            if any(t["gcd_hex"]!="1" for t in got["tiles"]):
                report.update(first_nonunit=job["id"],products=evaluations,
                              literal_hits=literal_hits(T,plans,job,got,stocks,native),
                              unresolved=pieces(T,plans,covers+fresh))
                break
            for tile in got["tiles"]:
                lo,hi=tile["span"]
                fresh.append(dict(id=len(covers)+len(fresh),owner=job["owner"],step=job["step"],
                                  first=tile["first"],last=tile["last"],source_job=job["id"],
                                  source_span=[lo,hi],stock_sha256=owner_pins[job["owner"]]))
        else:
            whole=pieces(T,plans,covers+fresh)
            need(not whole,"only an exact complete fold may exclude")
            omissions=[]
            for job in jobs:
                tail=next(t for t in reversed(fresh) if t["source_job"]==job["id"])
                omitted=pieces(T,plans,covers+[t for t in fresh if t is not tail])
                need(omitted,"omitted physical final tile erroneously leaves coverage")
                phases=sorted({r[0] for r in omitted})
                omissions.append(dict(job=job["id"],omitted_local=tail["source_span"],gaps=omitted,
                                      reopened_phases=phases,
                                      phase_excluded={j:None if j in phases else True for j in range(1,9)}))
            rows=loads(canonical(previous["original_j1_through_j8"]["by_phase"]))
            for row in rows:
                row["covered"]+=1
                row["open"]-=1
                need(row["empty"]+row["covered"]+row["open"]==74,"signed scope changed")
            report.update(products=evaluations,new_covers=fresh,gaps=whole,exclusions=list(range(1,9)),
                          omissions=omissions,
                          original_j1_through_j8=dict(by_phase=rows,**{
                              k:sum(row[k] for row in rows) for k in ("covered","empty","open")}))
    out=canonical(report)
    if args.compare:
        need(args.compare.read_bytes()==out,"cold receipt mismatch")
    print(out.decode("ascii"),end="")


if __name__=="__main__":
    run_phase()
