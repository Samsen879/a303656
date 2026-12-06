#!/usr/bin/env python3
"""One native shallow result for (951473,1) with exact inherited stock intervals."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from math import gcd,isqrt
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BASE=ROOT/"D13_qp3_lower_phase_transfer"
J8=ROOT/"D13_qp3_j8_one_key"
TRANSFER=ROOT/"D13_qp3_1268081_phase_transfer"
A17=ROOT/"D13_qp3_1260097_sign17"
A1=ROOT/"D13_qp3_1260097_sign1"
S17=ROOT/"D13_qp3_951473_sign17"
SOURCE="bb289e35fea97dc6579fdb6e09055ee66c4bbafbecc7c998b5415be48b91633c"
KEY=(951473,1)
TILE=65536


def need(ok,message):
    if not ok:
        raise ValueError(message)


def pinned(path,pin):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==pin,"wrong immutable bytes: "+str(path))
    return raw


def module(path,pin):
    pinned(path,pin)
    return run_path(str(path))


def sieve_sources(source,stocks,owner_pins,B,start):
    need(source["key"]==[951473,17] and source["tag"]==1694572635 and
         source["excluded_phases"]==list(range(1,9)) and not source["unresolved"] and
         source["prime_floor"]==B and source["stock_sha256"]==owner_pins and
         not source["order_hits"] and not source["literal_divisors"],
         "wrong original sign-17 native stock certificate")
    ready=[]
    for job,entry in zip(source["jobs"],source["tiles"],strict=True):
        owner=job["owner"]
        need(entry["job"]==job["id"] and owner in (31,33) and
             B<=job["first"]<=job["last"]<2*B and
             job["first"]%job["step"]==job["residue"] and
             job["last"]==job["first"]+job["step"]*(job["terms"]-1),
             "source owner, residue, or composite cutoff differs")
        cursor=0
        for t in entry["tiles"]:
            lo,hi=t["span"]
            v=int(t["prime_product_mod_stock_hex"],16)
            need(lo==cursor<hi==min(lo+TILE,job["terms"]) and
                 t["first"]==job["first"]+lo*job["step"] and
                 t["last"]==job["first"]+(hi-1)*job["step"] and
                 (t["order"],t["order_gcd_hex"],t["stock_gcd_hex"])==
                 ((5168 if owner==31 else 8208),"1","1") and
                 not t["order_hits"] and not t["hits"] and 0<=v<stocks[owner] and
                 gcd(v,stocks[owner])==1,"invalid source tile geometry or unit prime product")
            ready.append(dict(id=start+len(ready),owner=owner,step=job["step"],
                              first=t["first"],last=t["last"],source_sha256=SOURCE,
                              source_job=job["id"],source_span=[lo,hi]))
            cursor=hi
        need(cursor==job["terms"],"source tableau leaves an unsealed interval")
    return ready


def compact(S,plan):
    return dict(j=plan["j"],D=plan["D"],mod27=plan["phase_mod27"],
                plan_sha256=S["digest"](S["canonical"](plan)),
                address_count=plan["projected"],singletons=plan["singletons"],
                bands=[[x["state"],x["owners"],x["band_first"],x["band_last"]]
                       for lane in plan["lanes"] for x in lane["partner_classes"]])


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    parser.add_argument("--verify-stock",action="store_true")
    parser.add_argument("--compare",type=Path)
    args=parser.parse_args()
    P=module(S17/"replay.py","1f074cec31bb3d5f01476b5f3cc9e8c5fbb08098771b1547eed85595d05577f9")
    S=module(A17/"replay.py","1ba70d2a6b9f5a4f3c0a8433bd87484f0466331bee519e344a7bbc6ed0fd257c")
    U=module(A1/"replay.py","70bf2e6ec2de55e9ae63d87c6f5f462326f2d376eb26cce16cd1ccaa9476a6db")
    T=module(TRANSFER/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=module(J8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    archive,F,B,EL,EU,floors,h30,h31,old_lanes=A["authenticate"](args.inputs)
    ledger0=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    values=module(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")["receiver"](args.inputs,A)
    native=values[:-1]
    need(values[-1]==[1694572635,337744603] and
         native[2]==module(args.inputs/"singleton-replay.py",G["N_SHA"])["original_N"](),
         "wrong authentic original receiver or N")
    stock_text=dict(loads(pinned(args.inputs/"stocks.json",S["STOCKS"])))
    stock={i:int(v,16) for i,v in stock_text.items()}
    owner_pins={str(i):S["digest"](stock_text[i].encode("ascii")) for i in (31,33)}
    prior17=loads(pinned(A17/"receipt.json",P["PIN17"]))
    prior1=loads(pinned(A1/"receipt.json",P["PIN1"]))
    source=loads(pinned(S17/"receipt.json",SOURCE))
    need(prior1["stock_sha256"]==prior17["owner_stock_sha256"]==owner_pins,
         "stock fingerprint differs from source")
    base=S["old_covers"](T,stock,loads(pinned(TRANSFER/"receipt.json",S["OLD_J1"])),
                        loads(pinned(J8/"receipt.json",S["OLD_J8"])))
    covers17=base+U["sign17_covers"](S,stock,prior17,base)
    covers1=covers17+P["tag1_covers"](S,prior1,stock,covers17)
    inherited=covers1+sieve_sources(source,stock,owner_pins,B,len(covers1))
    def read(key,j):
        return T["bands"](G,O,A,archive,ledger0,F,B,EL,EU,floors,h30,h31,old_lanes,native,key,j)
    plans=[read(KEY,j) for j in range(1,9)]
    E=F*KEY[0]
    need(E==source["original_E"] and gcd(E,stock[31]*stock[33])==gcd(stock[31],stock[33])==1 and
         (native[2]//E)%(stock[31]*stock[33])==0,"wrong physical original divisor stocks")
    roots=archive["root"]
    def normalized(phi,ej):
        return [phi*pow(ej,-1,32)%32,roots[str(phi)]*pow(ej,-1,27)%27]
    target_normal=normalized(1,E)
    sibling_normal=normalized(17,E)
    aligned_normal=normalized(17,prior17["plans"][0]["E"])
    need(target_normal==aligned_normal==[17,20] and sibling_normal==[1,7],
         "incorrect original sign-normalizer comparison")
    roles={(s,o) for s in (58,77,96,210,229,248) for o in ((31,33),(33,31))}
    need([x["phase_mod27"] for x in plans]==[11]+[20]*7 and
         all(a["state"]==b["state"] and a["archived_allocations"]==b["archived_allocations"]
             for a,b in zip(plans[0]["states"],plans[1]["states"],strict=True)),
         "shallow original table or residues changed")
    for plan in plans:
        need(not plan["singletons"] and
             {(s,tuple(o)) for s,o in plan["old_live_orientations"]}==roles and
             {(r["state"],r["owners"]) for l in plan["lanes"] for r in l["partner_classes"]}==roles,
             "unsupported original singleton, band or direction")
    summary=S["summarize"](T,plans,inherited)
    jobs=S["uncovered_jobs"](plans,summary)
    need([(s["inherited"],s["missing"]) for s in summary]==[(1993627,180032)]+[(1993628,180032)]*7 and
         [(q["owner"],q["residue"],q["step"],q["terms"]) for q in jobs]==
         [(31,118865,279072,180032),(31,211889,279072,180032)],
         "original gap must remain independently split")
    job,deep=jobs
    need(B<=job["first"]<=job["last"]<2*B and gcd(job["first"],job["step"])==1,
         "compositeness mask cutoff is not proved")
    controls=[]
    for f,q in zip(plans[:2],jobs,strict=True):
        c=T["adverse"](f,f["lanes"][0],q["first"],native)
        need(c["e"]%32==1 and c["u"]%27==f["phase_mod27"] and
             not any(x["owner"]==31 and x["first"]<=c["p"]<=x["last"] and
                     (c["p"]-x["first"])%x["step"]==0 for x in inherited),
             "uncovered native endpoint countercontrol differs")
        controls.append(dict(j=f["j"],**c))
    opposite=source["native_adverse"][0]
    sf=read((951473,17),1)
    need(opposite["e"]%32==17 and opposite["u"]%27==sf["phase_mod27"]==16 and
         native[2]%opposite["e"]==opposite["N_mod_e"]!=0 and
         opposite["e"]==E*opposite["p"]*opposite["q"] and
         any(r["state"]==opposite["state"] and list(r["owners"])==opposite["owners"] and
             r["band_first"]<=opposite["u"]<=r["band_last"] and
             (r["band_first"]-opposite["u"])%sf["D"]==0
             for l in sf["lanes"] for r in l["partner_classes"]),
         "wrong native tag-17 adverse")
    report=dict(key=KEY,tag=1694572635,E=E,original_e_endpoints=[EL,EU],physical=plans[0]["physical"],
                source_ledger=SOURCE,stock_sha256=owner_pins,
                normalized=dict(target=target_normal,sibling_tag17=sibling_normal,
                                aligned_source=[1260097,17],aligned_normal=aligned_normal),
                phase_plans=[compact(S,p) for p in plans],interval_sources=inherited,summary=summary,
                chosen_job=job,unscanned_deep_job=deep,
                native_tag1_controls=controls,native_tag17_adverse=opposite)
    if args.verify_stock:
        limit=isqrt(job["last"])
        ps=P["prime_table"](limit)
        offsets={m:P["inverse_offsets"](m,ps) for m in (job["step"],2*job["step"])}
        tiles=[]
        fresh=[]
        for lo in range(0,job["terms"],TILE):
            hi=min(lo+TILE,job["terms"])
            t=P["certify_tile"](S,job,lo,hi,offsets,stock[job["owner"]],A["ORDERS"][31])
            # Direct multiplication of all terms independently checks
            # the stock gcd obtained from the exact prime mask.
            full=P["modular_product"](range(t["first"],t["last"]+1,job["step"]),stock[31])
            need(format(gcd(full,stock[31]),"x")==t["stock_gcd_hex"],
                 "direct native full-term stock product disagrees")
            t["all_terms_product_mod_stock_hex"]=format(full,"x")
            tiles.append(t)
            if t["stock_gcd_hex"]=="1":
                fresh.append(dict(id=len(inherited)+len(fresh),owner=31,step=job["step"],
                                  first=t["first"],last=t["last"],span=t["span"]))
        gaps=S["pieces"](T,plans,inherited+fresh)
        unresolved_deep=[r for r in gaps if r[0]>1]
        before_deep=[[phase["j"],lane["lane"],lo,hi]
                     for phase in summary[1:] for lane in phase["lanes"] for lo,hi in lane["gaps"]]
        need(unresolved_deep==before_deep,"shallow work must not change the deep native gaps")
        literal=S["literal_hits"](T,plans[:1],job,dict(tiles=tiles),stock,native)
        closed=not any(r[0]==1 for r in gaps)
        omissions=[]
        if closed:
            tail=fresh[-1]
            missing=S["pieces"](T,plans,inherited+fresh[:-1])
            index0=summary[0]["lanes"][0]["gaps"][0][0]
            need(missing==[[1,0,index0+tail["span"][0],index0+tail["span"][1]]]+unresolved_deep,
                 "shallow last-tile omission failed")
            omissions=dict(omitted_local=tail["span"],gaps=missing,shallow_excluded=None)
        ledger=loads(S["canonical"](source["original_j1_through_j8"]["by_phase"]))
        if closed:
            ledger[0]["covered"]+=1
            ledger[0]["open"]-=1
        need(all(sum(x[k] for k in ("covered","open","empty"))==74 for x in ledger),
             "wrong original ledger scope")
        report.update(prime_cap=limit,table_primes=len(ps),tiles=tiles,
                      prime_terms=sum(t["prime_count"] for t in tiles),
                      order_hits=sum(len(t["order_hits"]) for t in tiles),literal_divisors=literal,
                      excluded_phases=[1] if closed else [],unresolved=gaps,omission=omissions,
                      original_j1_through_j8=dict(by_phase=ledger,**{
                         k:sum(x[k] for x in ledger) for k in ("covered","open","empty")}))
    raw=S["canonical"](report)
    if args.compare:
        need(raw==args.compare.read_bytes(),"cold receipt differs")
    print(raw.decode("ascii"),end="")


if __name__=="__main__":
    main()
