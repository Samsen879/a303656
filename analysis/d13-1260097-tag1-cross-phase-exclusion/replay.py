#!/usr/bin/env python3
"""Exact separate tag-1 fold for (1260097,1), all eight lower phases."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BASE=ROOT/"D13_qp3_lower_phase_transfer"
STREAM=ROOT/"D13_qp3_j8_55777_stream"
J8=ROOT/"D13_qp3_j8_one_key"
TRANSFER=ROOT/"D13_qp3_1268081_phase_transfer"
SIGN17=ROOT/"D13_qp3_1260097_sign17"
SIGN17_RECEIPT="0de89dc2bd0e4d721d619d91711b24ed0a1ed250df3c387f39529b855b64a4db"
KEY=(1260097,1)
TILE=65536


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sign17_covers(S,stocks,rec,prior):
    require(rec["key"]==[1260097,17] and rec["tag"]==1694572635 and
            rec["stock_file_sha256"]==S["STOCKS"] and
            rec["exclusions"]==list(range(1,9)) and not rec["gaps"] and
            S["canonical"](rec["prior_covers"])==S["canonical"](prior),
            "the signed source receipt or its ancestry differs")
    out=[]
    for job,saved in zip(rec["jobs"],rec["products"],strict=True):
        owner=job["owner"]
        stock=stocks[owner]
        require(saved["job"]==job["id"] and
                job["first"]%job["step"]==job["residue"] and
                job["last"]==job["first"]+(job["terms"]-1)*job["step"],
                "invalid source owner progression")
        cursor=0
        text=[]
        for tile in saved["tiles"]:
            lo,hi=tile["span"]
            first,last=tile["first"],tile["last"]
            value=int(tile["product_hex"],16)
            require(lo==cursor<hi==min(lo+TILE,job["terms"]) and
                    first==job["first"]+lo*job["step"] and
                    last==job["first"]+(hi-1)*job["step"] and
                    0<=value<stock and gcd(value,stock)==1 and
                    tile["gcd_hex"]=="1" and not tile["hits"],
                    "source tile geometry or stock gcd differs")
            text.append(f'{lo} {hi} {first} {last} {tile["product_hex"]} 1\n')
            out.append(dict(id=len(prior)+len(out),owner=owner,step=job["step"],
                            first=first,last=last,source_job=job["id"],source_span=[lo,hi],
                            stock_sha256=rec["owner_stock_sha256"][str(owner)]))
            cursor=hi
        require(cursor==job["terms"] and
                S["digest"]("".join(text).encode("ascii"))==saved["stream_sha256"],
                "source tiles did not cover the exact progression")
    require(out==rec["new_covers"],"stock attribution differs from exact signed source")
    return [dict(row,source_sha256=SIGN17_RECEIPT) for row in out]


def controls(T,plans,old,native):
    shallow=T["adverse"](plans[0],plans[0]["lanes"][0],plans[0]["lanes"][0]["first"],native)
    deep=T["adverse"](plans[1],plans[1]["lanes"][0],plans[1]["lanes"][0]["first"],native)
    opposite=old["shallow_nondivisor"]
    e=opposite["e"]
    require([(x["e"]%32,x["u"]%27) for x in (shallow,deep,opposite)]==
            [(1,16),(1,7),(17,11)] and
            native[2]%e==opposite["N_mod_e"]!=0 and
            e==plans[0]["E"]*opposite["p"]*opposite["q"] and
            any(row["band_first"]<=opposite["u"]<=row["band_last"] and
                opposite["u"]%old["plans"][0]["D"]==row["band_first"]%old["plans"][0]["D"] and
                list(row["owners"])==list(opposite["owners"]) and row["state"]==opposite["state"]
                for lane in old["plans"][0]["lanes"] for row in lane["partner_classes"]),
            "native phase/sign controls did not reproduce")
    return dict(shallow_tag1=shallow,deep_tag1=deep,shallow_tag17=opposite)


def compact_plan(S,p):
    # The digest commits to the full reconstructed plan and the row data
    # below retains the original closed endpoints and both orientations.
    return dict(j=p["j"],D=p["D"],phase_mod27=p["phase_mod27"],addresses=p["projected"],
                plan_sha256=S["digest"](S["canonical"](p)),
                live_bands=[[r["state"],r["owners"],r["band_first"],r["band_last"]]
                            for lane in p["lanes"] for r in lane["partner_classes"]])


def run_phase():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    parser.add_argument("--engine",type=Path)
    parser.add_argument("--compare",type=Path)
    args=parser.parse_args()
    source=SIGN17/"replay.py"
    require(sha256(source.read_bytes()).hexdigest()==
            "1ba70d2a6b9f5a4f3c0a8433bd87484f0466331bee519e344a7bbc6ed0fd257c",
            "wrong sign-17 transfer source")
    S=run_path(str(source))
    load,model=S["pinned"],S["module"]
    T=model(TRANSFER/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=model(J8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=model(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=model(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    archive,F,B,EL,EU,floors,h30,h31,old_lanes=A["authenticate"](args.inputs)
    prior=loads(load(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    read=model(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")["receiver"]
    native_values=read(args.inputs,A)
    native=native_values[:-1]
    require(native_values[-1]==[1694572635,337744603] and
            native[2]==model(args.inputs/"singleton-replay.py",G["N_SHA"])["original_N"](),
            "wrong original receiver anchors or dividend")
    stock_text=dict(loads(load(args.inputs/"stocks.json",S["STOCKS"])))
    stocks={i:int(x,16) for i,x in stock_text.items()}
    stock_pins={str(i):S["digest"](stock_text[i].encode("ascii")) for i in (31,33)}
    old=loads(load(SIGN17/"receipt.json",SIGN17_RECEIPT))
    j8=loads(load(J8/"receipt.json",S["OLD_J8"]))
    j1=loads(load(TRANSFER/"receipt.json",S["OLD_J1"]))
    ancestors=S["old_covers"](T,stocks,j1,j8)
    require(old["owner_stock_sha256"]==stock_pins,"wrong source stock-identity pins")
    inherited=ancestors+sign17_covers(S,stocks,old,ancestors)
    plans=[T["bands"](G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old_lanes,native,KEY,j)
           for j in range(1,9)]
    E=F*KEY[0]
    stock_product=stocks[31]*stocks[33]
    require(gcd(E,stock_product)==gcd(stocks[31],stocks[33])==1 and
            (native[2]//E)%stock_product==0,"physical owner stocks do not divide original N/E")
    roles={(z,o) for z in (77,96,210,229) for o in ((31,33),(33,31))}
    for plan in plans:
        require(not plan["singletons"] and len(plan["lanes"])==5 and len(plan["states"])==8 and
                {(z,tuple(o)) for z,o in plan["old_live_orientations"]}==roles and
                {(r["state"],r["owners"]) for l in plan["lanes"] for r in l["partner_classes"]}==roles,
                "unsupported residual band or missing physical orientation")
    require([p["phase_mod27"] for p in plans]==[16]+[7]*7 and
            all(x["state"]==y["state"] and x["archived_allocations"]==y["archived_allocations"]
                for x,y in zip(plans[0]["states"],plans[1]["states"],strict=True)),
            "shallow/deep native allocation review changed")
    summary=S["summarize"](T,plans,inherited)
    jobs=S["uncovered_jobs"](plans,summary)
    require([(r["inherited"],r["missing"]) for r in summary]==[(521964,130492)]+[(521966,130491)]*7 and
            [(q["owner"],q["residue"],q["step"],q["terms"]) for q in jobs]==
            [(31,155041,279072,130491),(31,248065,279072,130492)],
            "exact residual stock work changed")
    receipt=dict(tag=1694572635,key=KEY,E=E,original_e_endpoints=[EL,EU],physical=plans[0]["physical"],
                 source_tag17=SIGN17_RECEIPT,stock_sha256=stock_pins,
                 coverage_records=inherited,phase_plans=[compact_plan(S,p) for p in plans],
                 summary=summary,original_shallow_allocation_changes=[],
                 jobs=jobs,terms_new=sum(q["terms"] for q in jobs),native_controls=controls(T,plans,old,native))
    if args.engine:
        load(STREAM/"products.cpp","0e18e46b5dddaae64a8df78278bed8e81c49f9c79a51ccd4e9d47fb5d788a0af")
        new=[]
        evaluations=[]
        literal=[]
        for job in jobs:
            got=T["engine"](args.engine.resolve(),job,stocks[job["owner"]],0,job["terms"])
            evaluations.append(dict(job=job["id"],**got))
            if any(t["gcd_hex"]!="1" for t in got["tiles"]):
                literal.extend(S["literal_hits"](T,plans,job,got,stocks,native))
            for t in got["tiles"]:
                if t["gcd_hex"]=="1":
                    new.append(dict(id=len(inherited)+len(new),owner=job["owner"],step=job["step"],
                                    first=t["first"],last=t["last"],job=job["id"],span=t["span"]))
        unresolved=S["pieces"](T,plans,inherited+new)
        open_phases=sorted({gap[0] for gap in unresolved})
        closed=[j for j in range(1,9) if j not in open_phases]
        omissions=[]
        for job in jobs:
            seals=[t for t in new if t["job"]==job["id"]]
            if not seals:
                continue
            tail=seals[-1]
            without=S["pieces"](T,plans,inherited+[t for t in new if t is not tail])
            reopened=sorted({gap[0] for gap in without}-set(open_phases))
            if not unresolved:
                require(reopened==(list(range(2,9)) if job["id"]==0 else [1]) and
                        without==[[j,0,*tail["span"]] for j in reopened],
                        "omission did not reopen exact native gaps")
            omissions.append(dict(job=job["id"],omitted=tail["span"],newly_reopened=reopened,
                                  gaps=without,whole={j:None if any(g[0]==j for g in without)
                                                       else True for j in range(1,9)}))
        ledger=loads(S["canonical"](old["original_j1_through_j8"]["by_phase"]))
        for row in ledger:
            if row["j"] in closed:
                row["covered"]+=1
                row["open"]-=1
            require(row["covered"]+row["open"]+row["empty"]==74,"original ledger scope changed")
        receipt.update(products=evaluations,new_unit_tiles=new,literal_hits=literal,
                       omissions=omissions,excluded_phases=closed,unresolved=unresolved,
                       original_j1_through_j8=dict(by_phase=ledger,**{
                           k:sum(r[k] for r in ledger) for k in ("covered","open","empty")}))
    output=S["canonical"](receipt)
    if args.compare:
        require(args.compare.read_bytes()==output,"cold receipt differs")
    print(output.decode("ascii"),end="")


if __name__=="__main__":
    run_phase()
