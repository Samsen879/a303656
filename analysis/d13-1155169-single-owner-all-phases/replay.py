#!/usr/bin/env python3
"""Exact single-owner projection for original (1155169,1), all eight phases."""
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
BASE=ROOT/"D13_qp3_lower_phase_transfer"
T8=ROOT/"D13_qp3_j8_one_key"
TALL=ROOT/"D13_qp3_1268081_phase_transfer"
T17=ROOT/"D13_qp3_1260097_sign17"
S17=ROOT/"D13_qp3_951473_sign17"
SHALLOW=ROOT/"D13_qp3_951473_sign1_shallow"
DEEP=ROOT/"D13_qp3_951473_sign1_deep"
STREAM=ROOT/"D13_qp3_j8_55777_stream"
PINSH="192c4accb132924fbaa7d9bf1e55636874917c339621ad24878805b9ea08e06d"
PINDEEP="f7fcb4c6563013421636073adaa5dcaef378249ef5a2ff09626102e915464880"
KEY=(1155169,1)
OWNER=31
STEP=279072
TILE=65536


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def pinned(path,expected):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==expected,"wrong source bytes: "+str(path))
    return raw


def module(path,pin):
    pinned(path,pin)
    return run_path(str(path))


def deep_tiles(rec,stock,B,start):
    q=rec["common_job"]
    need(rec["key"]==[951473,1] and rec["tag"]==1694572635 and
         rec["excluded_now"]==list(range(2,9)) and rec["source_ledger"]==PINSH and
         not rec["unresolved"] and B==rec["prime_floor"] and rec["order_hits"]==0 and
         (q["owner"],q["residue"],q["step"],q["terms"])==(31,211889,STEP,180032) and
         B<=q["first"]<=q["last"]<2*B and q["first"]%q["step"]==q["residue"] and
         q["last"]==q["first"]+(q["terms"]-1)*q["step"],"wrong typed deep source")
    out=[]
    cursor=0
    for t in rec["tiles"]:
        lo,hi=t["span"]
        need(lo==cursor<hi==min(lo+TILE,q["terms"]) and
             t["first"]==q["first"]+q["step"]*lo and t["last"]==q["first"]+q["step"]*(hi-1) and
             t["stock_gcd_hex"]==t["order_gcd_hex"]=="1" and t["order"]==5168 and not t["hits"] and
             all(0<=int(t[k],16)<stock and gcd(int(t[k],16),stock)==1
                 for k in ("prime_product_mod_stock_hex","all_terms_product_mod_stock_hex")),
             "deep source tile or authentic gcd differs")
        out.append(dict(id=start+len(out),owner=31,step=q["step"],
                        first=t["first"],last=t["last"],source_sha256=PINDEEP,source_span=[lo,hi]))
        cursor=hi
    need(cursor==q["terms"],"incomplete inherited deep unit interval")
    return out


def first_large(L,delta):
    root=(isqrt(delta*delta+4*L)+delta)//2
    return root+(root*(root-delta)<L)


def owner_rows(G,row):
    """Project onto stock 31 whether it is the smaller or the larger factor."""
    i,k=row["owners"]
    need((i==OWNER)!=(k==OWNER),"selected owner must hit each edge exactly once")
    m=row["step"]
    need(STEP%m==0,"common modulus lacks original order information")
    smaller=i==OWNER
    if smaller:
        a,lo,hi=row["p_residue"],row["p_first"],row["p_last"]
        mate=k
    else:
        a=row["q_residue"]
        L,U=row["band_first"],row["band_last"]
        delta=(a-row["p_residue"]-1)%m+1
        lo=G["first"](max(row["q_first"],G["ceil"](L,row["p_last"]),first_large(L,delta)),a,m)
        hi=G["last"](min(row["q_last"],U//row["p_first"]),a,m)
        mate=i
    for residue in range(a,STEP,m):
        low,high=G["first"](lo,residue,STEP),G["last"](hi,residue,STEP)
        if low<=high:
            yield dict(owners=(OWNER,mate),p_residue=residue,step=STEP,p_first=low,p_last=high,
                       original=row,owner_is_smaller=smaller)


def project(G,O,plan):
    rows=[x for l in plan["lanes"] for r in l["partner_classes"] for x in owner_rows(G,r)]
    lanes=[]
    for i,(owner,res,step,lo,hi,members) in enumerate(O["union_lanes"](rows)):
        lanes.append(dict(id=i,owner=owner,residue=res,step=step,first=lo,last=hi,
                          terms=(hi-lo)//step+1,partner_classes=members))
    return dict(j=plan["j"],key=plan["key"],E=plan["E"],D=plan["D"],lanes=lanes,
                terms=sum(l["terms"] for l in lanes))


def mate_progression(G,p,x,r):
    row=r["original"]
    L,U=row["band_first"],row["band_last"]
    lo=G["ceil"](L,x)
    hi=U//x
    if r["owner_is_smaller"]:
        lo=max(lo,x+1,row["q_first"])
        hi=min(hi,row["q_last"])
    else:
        lo=max(lo,row["p_first"])
        hi=min(hi,x-1,row["p_last"])
    D=p["D"]
    root=L*pow(x,-1,D)%D
    return range(G["first"](lo,root,D),hi+1,D)


def native_control(G,plan,native,want_smaller,inherited):
    # For the larger-slot control demand an actual q above the
    # signed band's square-root smaller-factor cap.
    for l in plan["lanes"]:
        for r in l["partner_classes"]:
            if r["owner_is_smaller"]!=want_smaller:
                continue
            row=r["original"]
            lo=r["p_first"]
            if not want_smaller:
                lo=G["first"](max(lo,isqrt(row["band_last"])+1),l["residue"],l["step"])
            for x in range(lo,min(r["p_last"],lo+31*l["step"])+1,l["step"]):
                if any(y["owner"]==OWNER and y["first"]<=x<=y["last"] and
                       (x-y["first"])%y["step"]==0 for y in inherited):
                    continue
                for mate in mate_progression(G,plan,x,r):
                    e=plan["E"]*x*mate
                    rem=native[2]%e
                    if rem:
                        p,q=(x,mate) if want_smaller else (mate,x)
                        need(p<q and row["band_first"]<=p*q<=row["band_last"] and
                             (p*q-row["band_first"])%plan["D"]==0 and e%32==1 and
                             p%row["step"]==row["p_residue"] and q%row["step"]==row["q_residue"],
                             "native order countercontrol failed")
                        return dict(j=plan["j"],state=row["state"],owners=row["owners"],p=p,q=q,e=e,
                                    N_mod_e=rem,owner31_is_smaller=want_smaller,
                                    smaller_cap=isqrt(row["band_last"]))
    raise ValueError("no actual native order countercontrol")


def literal_hits(G,plans,job,tiles,stock,native):
    check=module(STREAM/"replay.py","bf9c2e04fa5d7955ce9e89deece211092289d93ff6b7fd60543a5c4f6e0452af")["literal"]
    out=[]
    for t in tiles:
        for x in t["hits"]:
            for p in plans:
                for l in p["lanes"]:
                    if l["owner"]!=job["owner"] or (x-l["first"])%l["step"]:
                        continue
                    for r in l["partner_classes"]:
                        if not r["p_first"]<=x<=r["p_last"]:
                            continue
                        row=r["original"]
                        for mate in mate_progression(G,p,x,r):
                            e=p["E"]*x*mate
                            if native[2]%e==0:
                                out.append(dict(j=p["j"],state=row["state"],owners=row["owners"],
                                                owner31=x,other=mate,
                                                other_owned=stock[r["owners"][1]]%mate==0,
                                                literal=check(e,native)))
    return out


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    parser.add_argument("--verify-stock",action="store_true")
    parser.add_argument("--compare",type=Path)
    args=parser.parse_args()
    D=module(DEEP/"replay.py","57fbca311f482a92b8047a7b8cf54aa81839b1172b5a536a417d3ed90681db22")
    P=module(S17/"replay.py","1f074cec31bb3d5f01476b5f3cc9e8c5fbb08098771b1547eed85595d05577f9")
    S=module(T17/"replay.py","1ba70d2a6b9f5a4f3c0a8433bd87484f0466331bee519e344a7bbc6ed0fd257c")
    T=module(TALL/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=module(T8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    archive,F,B,EL,EU,floors,h30,h31,old=A["authenticate"](args.inputs)
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    shallow=loads(pinned(SHALLOW/"receipt.json",PINSH))
    deep=loads(pinned(DEEP/"receipt.json",PINDEEP))
    pinned(SHALLOW/"replay.py","fc7b69bfa26e076a419a37a45cdc87040c67531b2c78b8cad2c4e9c379e5d02f")
    arithmetic=loads(run([executable,"-B",str(SHALLOW/"replay.py"),"--inputs",str(args.inputs),
                          "--receiver",str(args.receiver)],check=True,capture_output=True,timeout=20).stdout)
    need(all(shallow[k]==v for k,v in arithmetic.items()),"signed source arithmetic differs")
    values=module(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")["receiver"](args.inputs,A)
    native=values[:-1]
    need(values[-1]==[1694572635,337744603] and
         native[2]==module(args.inputs/"singleton-replay.py",G["N_SHA"])["original_N"](),
         "wrong original receiver or N")
    stock_text=dict(loads(pinned(args.inputs/"stocks.json",S["STOCKS"])))
    stock={i:int(x,16) for i,x in stock_text.items()}
    pin31=S["digest"](stock_text[31].encode("ascii"))
    need(pin31==deep["owner31_sha256"]==shallow["stock_sha256"]["31"],
         "original stock fingerprint differs")
    covers=arithmetic["interval_sources"]+D["shallow_tiles"](shallow,stock[31],B)
    covers+=deep_tiles(deep,stock[31],B,len(covers))
    original=[T["bands"](G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old,native,KEY,j) for j in range(1,9)]
    edges={(29,31),(31,29),(31,32),(32,31)}
    E=F*KEY[0]
    need(all(gcd(E,stock[i])==1 and (native[2]//E)%stock[i]==0 for i in (29,31,32)),
         "original factor ownership not proved")
    for p in original:
        need(not p["singletons"] and {tuple(o) for _,o in p["old_live_orientations"]}==edges and
             len(p["old_live_orientations"])==56 and
             {(r["state"],r["owners"]) for l in p["lanes"] for r in l["partner_classes"]}==
             {(z,tuple(o)) for z,o in p["old_live_orientations"]},
             "unsupported singleton or original factor order")
    projected=[project(G,O,p) for p in original]
    smaller=S["summarize"](T,original,covers)
    counts_old=sum(q["terms"] for q in S["uncovered_jobs"](original,smaller))
    summary=S["summarize"](T,projected,covers)
    jobs=S["uncovered_jobs"](projected,summary)
    need(counts_old==10941874 and
         [(p["terms"],p["inherited"],p["missing"]) for p in summary]==[(1196217,253454,942763)]*8 and
         [(q["owner"],q["residue"],q["step"],q["terms"]) for q in jobs]==
         [(31,31009,STEP,398739),(31,124033,STEP,272012),(31,217057,STEP,272012)] and
         all(B<=q["first"]<=q["last"]<2*B and q["last"]<=original[0]["physical"][1]//B
             for q in jobs),"owner-dependent exact pre-sieve cap differs")
    a=native_control(G,projected[0],native,True,covers)
    b=native_control(G,projected[0],native,False,covers)
    need(b["q"]>b["smaller_cap"],"native larger-stock control does not distinguish the two methods")
    report=dict(key=KEY,tag=1694572635,E=E,physical=original[0]["physical"],original_e_endpoints=[EL,EU],
                original_prime_floor=B,selected_owner=31,owner31_sha256=pin31,
                source_ledger=PINDEEP,physically_smaller_only_terms=counts_old,
                all_owner31_unique_terms=sum(q["terms"] for q in jobs),owner31_jobs=jobs,
                phase_plans=[dict(j=p["j"],D=p["D"],phase_mod27=o["phase_mod27"],
                     original_sha256=S["digest"](S["canonical"](o)),
                     signed_rows=[[r["state"],r["owners"],r["band_first"],r["band_last"]]
                                  for l in o["lanes"] for r in l["partner_classes"]],
                     projection_sha256=S["digest"](S["canonical"](p)))
                     for o,p in zip(original,projected,strict=True)],
                coverage=summary,native_nondivisors=[a,b])
    if args.verify_stock:
        limit=isqrt(max(q["last"] for q in jobs))
        ps=P["prime_table"](limit)
        offsets={m:P["inverse_offsets"](m,ps) for m in (STEP,2*STEP)}
        blocks=[]
        fresh=[]
        true_hits=[]
        for job in jobs:
            records=[]
            for lo in range(0,job["terms"],TILE):
                hi=min(lo+TILE,job["terms"])
                t=P["certify_tile"](S,job,lo,hi,offsets,stock[31],A["ORDERS"][31])
                records.append(t)
                if t["stock_gcd_hex"]=="1":
                    fresh.append(dict(id=len(covers)+len(fresh),owner=31,step=STEP,first=t["first"],
                                      last=t["last"],job=job["id"],span=t["span"]))
            if any(t["hits"] for t in records):
                true_hits.extend(literal_hits(G,projected,job,records,stock,native))
            blocks.append(dict(job=job["id"],tiles=records))
        gaps=S["pieces"](T,projected,covers+fresh)
        closed=[j for j in range(1,9) if not any(r[0]==j for r in gaps)]
        omissions=[]
        for job in jobs:
            sealed=[x for x in fresh if x["job"]==job["id"]]
            if sealed:
                tail=sealed[-1]
                missing=S["pieces"](T,projected,covers+[x for x in fresh if x is not tail])
                reopened=[j for j in closed if any(r[0]==j for r in missing)]
                need(gaps or reopened==list(range(1,9)),"exact common terminal gap must reopen")
                omissions.append(dict(job=job["id"],local=tail["span"],gaps=missing,
                                      reopened=reopened,
                                      status={j:None if any(r[0]==j for r in missing) else True
                                              for j in range(1,9)}))
        ledger=loads(S["canonical"](deep["original_j1_through_j8"]["by_phase"]))
        for row in ledger:
            if row["j"] in closed:
                row["covered"]+=1
                row["open"]-=1
            need(sum(row[k] for k in ("covered","open","empty"))==74,"wrong original signed scope")
        report.update(prime_cap=limit,table_primes=len(ps),products=blocks,
                      prime_terms=sum(t["prime_count"] for r in blocks for t in r["tiles"]),
                      order_hits=sum(len(t["order_hits"]) for r in blocks for t in r["tiles"]),
                      literal_divisors=true_hits,excluded_phases=closed,unresolved=gaps,omissions=omissions,
                      original_j1_through_j8=dict(by_phase=ledger,**{
                          k:sum(x[k] for x in ledger) for k in ("covered","open","empty")}))
    out=S["canonical"](report)
    if args.compare:
        need(args.compare.read_bytes()==out,"cold receipt differs")
    print(out.decode("ascii"),end="")


if __name__=="__main__":
    main()
