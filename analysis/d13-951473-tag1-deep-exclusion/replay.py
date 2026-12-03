#!/usr/bin/env python3
"""One exact stock evaluation for the seven deep (951473,1) native phases."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from math import gcd,isqrt
from pathlib import Path
from runpy import run_path
from subprocess import run
from sys import executable

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
SHALLOW=ROOT/"D13_qp3_951473_sign1_shallow"
S17=ROOT/"D13_qp3_951473_sign17"
A17=ROOT/"D13_qp3_1260097_sign17"
BASE=ROOT/"D13_qp3_lower_phase_transfer"
TRANSFER=ROOT/"D13_qp3_1268081_phase_transfer"
J8=ROOT/"D13_qp3_j8_one_key"
PIN="192c4accb132924fbaa7d9bf1e55636874917c339621ad24878805b9ea08e06d"
KEY=(951473,1)
TILE=65536


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def read(path,pin):
    data=path.read_bytes()
    need(sha256(data).hexdigest()==pin,"wrong immutable input: "+str(path))
    return data


def module(path,pin):
    read(path,pin)
    return run_path(str(path))


def shallow_tiles(rec,stock,B):
    job=rec["chosen_job"]
    need(rec["key"]==list(KEY) and rec["tag"]==1694572635 and rec["excluded_phases"]==[1] and
         rec["order_hits"]==0 and not rec["literal_divisors"] and
         (job["owner"],job["residue"],job["step"],job["terms"])==(31,118865,279072,180032) and
         B<=job["first"]<=job["last"]<2*B and job["first"]%job["step"]==job["residue"] and
         job["last"]==job["first"]+(job["terms"]-1)*job["step"],
         "wrong certified shallow exclusion or progression")
    out=[]
    cursor=0
    for t in rec["tiles"]:
        lo,hi=t["span"]
        need(lo==cursor<hi==min(lo+TILE,job["terms"]) and
             t["first"]==job["first"]+job["step"]*lo and
             t["last"]==job["first"]+job["step"]*(hi-1) and
             t["stock_gcd_hex"]==t["order_gcd_hex"]=="1" and t["order"]==5168 and
             not t["order_hits"] and not t["hits"] and
             all(0<=int(t[k],16)<stock and gcd(int(t[k],16),stock)==1
                 for k in ("prime_product_mod_stock_hex","all_terms_product_mod_stock_hex")),
             "shallow stock tile source is not a complete unit")
        out.append(dict(id=len(rec["interval_sources"])+len(out),owner=31,step=job["step"],
                        first=t["first"],last=t["last"],source_sha256=PIN,source_local=[lo,hi]))
        cursor=hi
    need(cursor==job["terms"],"shallow unit cover has a gap")
    return out


def typed_gap(plan,gap):
    j,lane_id,lo,hi=gap
    lane=plan["lanes"][lane_id]
    need(j==plan["j"] and lane["id"]==lane_id and 0<=lo<hi<=lane["terms"],
         "wrong native gap index")
    a,m=lane["first"],lane["step"]
    return dict(owner=lane["owner"],residue=lane["residue"],step=m,
                first=a+m*lo,last=a+m*(hi-1),terms=hi-lo)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    parser.add_argument("--verify-stock",action="store_true")
    parser.add_argument("--compare",type=Path)
    args=parser.parse_args()
    A1=module(SHALLOW/"replay.py","fc7b69bfa26e076a419a37a45cdc87040c67531b2c78b8cad2c4e9c379e5d02f")
    P=module(S17/"replay.py","1f074cec31bb3d5f01476b5f3cc9e8c5fbb08098771b1547eed85595d05577f9")
    S=module(A17/"replay.py","1ba70d2a6b9f5a4f3c0a8433bd87484f0466331bee519e344a7bbc6ed0fd257c")
    T=module(TRANSFER/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=module(J8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    prior=loads(read(SHALLOW/"receipt.json",PIN))
    # Reuse the earlier arithmetic-only reader. This independently
    # authenticates the inherited tiles, signed plans and controls.
    old=run([executable,"-B",str(SHALLOW/"replay.py"),"--inputs",str(args.inputs),
             "--receiver",str(args.receiver)],check=True,capture_output=True,timeout=20)
    arithmetic=loads(old.stdout)
    need(all(k in prior and prior[k]==v for k,v in arithmetic.items()),
         "shallow arithmetic replay and pinned receipt differ")
    archive,F,B,EL,EU,floors,h30,h31,old_lanes=A["authenticate"](args.inputs)
    ledger0=loads(read(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    values=module(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")["receiver"](args.inputs,A)
    native=values[:-1]
    need(values[-1]==[1694572635,337744603] and
         native[2]==module(args.inputs/"singleton-replay.py",G["N_SHA"])["original_N"](),
         "wrong original receiver or N")
    stock_text=dict(loads(read(args.inputs/"stocks.json",S["STOCKS"])))
    stocks={i:int(s,16) for i,s in stock_text.items()}
    need(prior["stock_sha256"]=={str(i):S["digest"](stock_text[i].encode("ascii")) for i in (31,33)},
         "native owner stock pin mismatch")
    plans=[T["bands"](G,O,A,archive,ledger0,F,B,EL,EU,floors,h30,h31,old_lanes,native,KEY,j)
           for j in range(1,9)]
    need(loads(S["canonical"]([A1["compact"](S,p) for p in plans]))==prior["phase_plans"] and
         F*KEY[0]==prior["E"] and [EL,EU]==prior["original_e_endpoints"] and
         all(not p["singletons"] for p in plans),
         "native physical bands/signature changed or an unsupported singleton survived")
    inherited=arithmetic["interval_sources"]+shallow_tiles(prior,stocks[31],B)
    before=S["pieces"](T,plans,inherited)
    need(before==prior["unresolved"]==[[j,0,130491,310523] for j in range(2,9)],
         "original shallow closure or deep gap changed")
    typed=[typed_gap(plans[g[0]-1],g) for g in before]
    job=typed[0]
    need(all(q==job for q in typed) and job=={k:v for k,v in prior["unscanned_deep_job"].items() if k!="id"}
         and job["owner"]==31 and job["terms"]==180032 and
         B<=job["first"]<=job["last"]<2*B and gcd(job["first"],job["step"])==1,
         "the seven typed intervals must agree before one bounded evaluation")
    control=T["adverse"](plans[1],plans[1]["lanes"][0],job["first"],native)
    need(S["canonical"](dict(j=2,**control))==S["canonical"](prior["native_tag1_controls"][1]),
         "native deep countercontrol differs")
    report=dict(key=KEY,tag=1694572635,E=prior["E"],physical=prior["physical"],
                original_e_endpoints=[EL,EU],prime_floor=B,source_ledger=PIN,
                owner31_sha256=prior["stock_sha256"]["31"],native_plans=prior["phase_plans"],
                typed_intervals=[dict(j=g[0],lane=g[1],indices=g[2:],**q)
                                 for g,q in zip(before,typed,strict=True)],
                common_job=job,tag1_adverse=control,tag17_adverse=prior["native_tag17_adverse"])
    if args.verify_stock:
        limit=isqrt(job["last"])
        ps=P["prime_table"](limit)
        m=job["step"]
        offsets={k:P["inverse_offsets"](k,ps) for k in (m,2*m)}
        fresh=[]
        tiles=[]
        for lo in range(0,job["terms"],TILE):
            hi=min(lo+TILE,job["terms"])
            t=P["certify_tile"](S,job,lo,hi,offsets,stocks[31],A["ORDERS"][31])
            full=P["modular_product"](range(t["first"],t["last"]+1,m),stocks[31])
            need(format(gcd(full,stocks[31]),"x")==t["stock_gcd_hex"],
                 "independent exact all-term product differs")
            t["all_terms_product_mod_stock_hex"]=format(full,"x")
            tiles.append(t)
            if t["stock_gcd_hex"]=="1":
                fresh.append(dict(id=len(inherited)+len(fresh),owner=31,step=m,
                                  first=t["first"],last=t["last"],span=[lo,hi]))
        gaps=S["pieces"](T,plans,inherited+fresh)
        closed=[j for j in range(2,9) if not any(r[0]==j for r in gaps)]
        literal=S["literal_hits"](T,plans[1:],job,dict(tiles=tiles),stocks,native)
        omissions=[]
        for item in fresh:
            missing=S["pieces"](T,plans,inherited+[x for x in fresh if x is not item])
            a,b=item["span"]
            if not gaps:
                need(missing==[[j,i,lo+a,lo+b] for j,i,lo,_ in before],
                     "omitted tile must lift separately to all original phase indices")
            omissions.append(dict(local=item["span"],gaps=missing,
                                  status={j:None if any(r[0]==j for r in missing) else True
                                          for j in range(1,9)}))
        ledger=loads(S["canonical"](prior["original_j1_through_j8"]["by_phase"]))
        for row in ledger:
            if row["j"] in closed:
                row["covered"]+=1
                row["open"]-=1
            need(sum(row[k] for k in ("covered","open","empty"))==74,
                 "wrong original signed ledger scope")
        report.update(prime_cap=limit,table_primes=len(ps),tiles=tiles,
                      prime_terms=sum(t["prime_count"] for t in tiles),
                      order_hits=sum(len(t["order_hits"]) for t in tiles),literal_divisors=literal,
                      excluded_now=closed,unresolved=gaps,omissions=omissions,
                      original_j1_through_j8=dict(by_phase=ledger,**{
                          k:sum(x[k] for x in ledger) for k in ("covered","open","empty")}))
    raw=S["canonical"](report)
    if args.compare:
        need(raw==args.compare.read_bytes(),"receipt bytes differ")
    print(raw.decode("ascii"),end="")


if __name__=="__main__":
    main()
