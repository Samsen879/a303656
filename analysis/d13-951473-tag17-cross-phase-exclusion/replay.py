#!/usr/bin/env python3
"""Native order sieve for the exact cross-phase (951473,17) stock gaps."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BASE=ROOT/"D13_qp3_lower_phase_transfer"
J8=ROOT/"D13_qp3_j8_one_key"
TRANSFER=ROOT/"D13_qp3_1268081_phase_transfer"
SIGN17=ROOT/"D13_qp3_1260097_sign17"
SIGN1=ROOT/"D13_qp3_1260097_sign1"
PIN17="0de89dc2bd0e4d721d619d91711b24ed0a1ed250df3c387f39529b855b64a4db"
PIN1="85cab7f24de83dcb7924ff56c73f852b9ab7840340849ba79b5db3ea8a7ad079"
KEY=(951473,17)
SHORTLIST=(KEY,(951473,1),(1155169,1),(222241,1),(633313,17),(279089,17))
TILE=65536


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def pinned(path,expected):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==expected,"wrong bytes "+str(path))
    return raw


def module(path,pin):
    pinned(path,pin)
    return run_path(str(path))


def tag1_covers(S,old,stock,previous):
    need(old["key"]==[1260097,1] and old["source_tag17"]==PIN17 and
         old["excluded_phases"]==list(range(1,9)) and not old["unresolved"] and
         S["canonical"](old["coverage_records"])==S["canonical"](previous),
         "wrong tag-1 ancestry or signed scope")
    out=[]
    for job,e in zip(old["jobs"],old["products"],strict=True):
        cursor=0
        lines=[]
        owner=job["owner"]
        need(e["job"]==job["id"] and job["first"]%job["step"]==job["residue"],
             "wrong tag-1 source label")
        for tile in e["tiles"]:
            a,b=tile["span"]
            lo,hi=tile["first"],tile["last"]
            v=int(tile["product_hex"],16)
            need(a==cursor<b==min(a+TILE,job["terms"]) and
                 lo==job["first"]+a*job["step"] and hi==job["first"]+(b-1)*job["step"] and
                 0<=v<stock[owner] and gcd(v,stock[owner])==1 and
                 tile["gcd_hex"]=="1" and not tile["hits"],"wrong tag-1 source tile")
            lines.append(f'{a} {b} {lo} {hi} {tile["product_hex"]} 1\n')
            out.append(dict(id=len(previous)+len(out),owner=owner,step=job["step"],
                            first=lo,last=hi,job=job["id"],span=[a,b]))
            cursor=b
        need(cursor==job["terms"] and S["digest"]("".join(lines).encode("ascii"))==e["stream_sha256"],
             "tag-1 product stream incomplete")
    need(out==old["new_unit_tiles"],"tag-1 stock ownership differs")
    return [dict(x,source_sha256=PIN1) for x in out]


def prime_table(limit):
    sieve=bytearray(b"\1")*(limit+1)
    sieve[:2]=b"\0\0"
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((limit-p*p)//p+1)
    return [p for p in range(2,limit+1) if sieve[p]]


def inverse_offsets(step,primes):
    return [(p,pow(step,-1,p) if step%p else None) for p in primes]


def sieve_ap(first,step,length,offsets):
    if not length:
        return []
    last=first+step*(length-1)
    keep=bytearray(b"\1")*length
    for p,inv in offsets:
        if p*p>last:
            break
        if inv is None:
            if first%p==0:
                return []
            continue
        cut=(-first*inv)%p
        if cut<length:
            keep[cut::p]=bytes((length-1-cut)//p+1)
    return [first+step*i for i,flag in enumerate(keep) if flag]


def modular_product(values,modulus):
    out=1
    for start in range(0,len(values),128):
        out=out*prod(values[start:start+128])%modulus
    return out


def certify_tile(S,job,lo,hi,offsets,stock,order):
    first=job["first"]+job["step"]*lo
    last=job["first"]+job["step"]*(hi-1)
    m=job["step"]
    n=hi-lo
    primal=sieve_ap(first,m,n,offsets[m])
    even=sieve_ap(first,2*m,(n+1)//2,offsets[2*m])
    odd=sieve_ap(first+m,2*m,n//2,offsets[2*m])
    need(primal==sorted(even+odd),"parity retile has a different exact prime list")
    order_hits=[p for p in primal if pow(3,order,p)==1]
    power=3**order-1
    need(power%stock==0,"original stock no longer divides the power modulus")
    a=modular_product(primal,power)
    order_gcd=gcd(a,power)
    hit=[p for p in order_hits if stock%p==0]
    v=modular_product(primal,stock)
    common=gcd(v,stock)
    need(order_gcd==prod(order_hits) and common==prod(hit),"independent order or stock gcd differs")
    return dict(span=[lo,hi],first=first,last=last,parity=[(n+1)//2,n//2],
                prime_count=len(primal),prime_sha256=S["digest"](S["canonical"](primal)),
                order=order,order_hits=order_hits,order_gcd_hex=format(order_gcd,"x"),
                stock_gcd_hex=format(common,"x"),prime_product_mod_stock_hex=format(v,"x"),hits=hit)


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    p.add_argument("--verify-stock",action="store_true")
    p.add_argument("--compare",type=Path)
    args=p.parse_args()
    S=module(SIGN17/"replay.py","1ba70d2a6b9f5a4f3c0a8433bd87484f0466331bee519e344a7bbc6ed0fd257c")
    U=module(SIGN1/"replay.py","70bf2e6ec2de55e9ae63d87c6f5f462326f2d376eb26cce16cd1ccaa9476a6db")
    T=module(TRANSFER/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=module(J8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    archive,F,B,EL,EU,floors,h30,h31,old_lanes=A["authenticate"](args.inputs)
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    V=module(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")["receiver"](args.inputs,A)
    native=V[:-1]
    need(V[-1]==[1694572635,337744603] and
         native[2]==module(args.inputs/"singleton-replay.py",G["N_SHA"])["original_N"](),
         "wrong original receiver or dividend")
    stock_text=dict(loads(pinned(args.inputs/"stocks.json",S["STOCKS"])))
    stock={i:int(v,16) for i,v in stock_text.items()}
    source17=loads(pinned(SIGN17/"receipt.json",PIN17))
    source1=loads(pinned(SIGN1/"receipt.json",PIN1))
    owners={str(i):S["digest"](stock_text[i].encode("ascii")) for i in (31,33)}
    need(source1["stock_sha256"]==source17["owner_stock_sha256"]==owners,
         "source stock fingerprints do not match native owners")
    ancestor=S["old_covers"](T,stock,loads(pinned(TRANSFER/"receipt.json",S["OLD_J1"])),
                            loads(pinned(J8/"receipt.json",S["OLD_J8"])))
    covers17=ancestor+U["sign17_covers"](S,stock,source17,ancestor)
    covers=covers17+tag1_covers(S,source1,stock,covers17)
    def read(k,j):
        return T["bands"](G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old_lanes,native,k,j)
    rank=[]
    for key in SHORTLIST:
        family=[read(key,j) for j in range(1,9)]
        sums=S["summarize"](T,family,covers)
        jobs=S["uncovered_jobs"](family,sums)
        rank.append(dict(key=key,unique_pair_terms=sum(x["terms"] for x in jobs),
                         pair_jobs=len(jobs),singletons=[len(f["singletons"]) for f in family],
                         orientations=sorted({tuple(r) for f in family for _,r in f["old_live_orientations"]})))
        if key==KEY:
            target,summaries,tasks=family,sums,jobs
    best=min((r["unique_pair_terms"],r["key"]!=KEY,r["key"])
             for r in rank if not any(r["singletons"]))
    need(best==(1447779,False,KEY) and len(tasks)==8,"unexpected arithmetic rank or target cap")
    E=F*KEY[0]
    src_E=source1["E"]
    roots=archive["root"]
    # Equal normalizers imply the same product residue modulo 279072
    # at any common state, in the same original phase of both keys.
    def check_norm(e,phi):
        return [phi*pow(e,-1,32)%32,roots[str(phi)]*pow(e,-1,27)%27]
    norm=check_norm(E,17)
    need(norm==check_norm(src_E,1)==[1,7],"cross-key CRT normalizers differ")
    roles={(s,o) for s in (58,77,96,210,229,248) for o in ((31,33),(33,31))}
    for f in target:
        need(not f["singletons"] and {(r["state"],r["owners"]) for l in f["lanes"]
             for r in l["partner_classes"]}==roles and
             {(z,tuple(o)) for z,o in f["old_live_orientations"]}==roles,
             "unsupported native allocation")
    product=stock[31]*stock[33]
    need(gcd(E,product)==gcd(stock[31],stock[33])==1 and (native[2]//E)%product==0,
         "native stock owner does not divide original N/E")
    need([f["phase_mod27"] for f in target]==[16]+[7]*7 and
         all(x["state"]==y["state"] and x["archived_allocations"]==y["archived_allocations"]
              for x,y in zip(target[0]["states"],target[1]["states"],strict=True)),
         "shallow original table or literal residues differ")
    for q in tasks:
        need(B<=q["first"]<=q["last"]<2*B and q["step"]==279072 and gcd(q["first"],q["step"])==1,
             "the composite coprimality lemma cannot apply")
    controls=[]
    for phase in (1,2):
        f=target[phase-1]
        job=next(q for q in tasks if q["owner"]==31 and q["residue"]==f["lanes"][0]["residue"])
        c=T["adverse"](f,f["lanes"][0],job["first"],native)
        need(c["e"]%32==17 and c["u"]%27==f["phase_mod27"] and
             not any(x["owner"]==31 and x["first"]<=c["p"]<=x["last"] and
                     (c["p"]-x["first"])%x["step"]==0 for x in covers),
             "native endpoint countercontrol still covered or wrong sign")
        controls.append(dict(j=phase,**c))
    report=dict(key=KEY,tag=1694572635,original_E=E,original_e_endpoints=[EL,EU],
                physical=target[0]["physical"],prime_floor=B,rank=rank,source_ledger=PIN1,stock_sha256=owners,
                inherited_source_count=len(covers),normalized_alignment=dict(source=[1260097,1],signature=norm,
                    new_states=[58,248]),
                phase_plans=[dict(j=f["j"],D=f["D"],mod27=f["phase_mod27"],
                    plan_sha256=S["digest"](S["canonical"](f)),live=[[
                      x["state"],x["owners"],x["band_first"],x["band_last"]
                    ] for lane in f["lanes"] for x in lane["partner_classes"]]) for f in target],
                coverage=summaries,jobs=tasks,terms_new=best[0],native_adverse=controls)
    if args.verify_stock:
        limit=isqrt(max(t["last"] for t in tasks))
        ps=prime_table(limit)
        offsets={m:inverse_offsets(m,ps) for m in (279072,558144)}
        tiles=[]
        fresh=[]
        hits=[]
        for q in tasks:
            owner=q["owner"]
            raw=[]
            for lo in range(0,q["terms"],TILE):
                hi=min(lo+TILE,q["terms"])
                cert=certify_tile(S,q,lo,hi,offsets,stock[owner],A["ORDERS"][owner])
                raw.append(cert)
                if cert["stock_gcd_hex"]=="1":
                    fresh.append(dict(id=len(covers)+len(fresh),owner=owner,step=q["step"],
                                      first=cert["first"],last=cert["last"],job=q["id"],span=[lo,hi]))
            if any(t["hits"] for t in raw):
                hits.extend(S["literal_hits"](T,target,q,dict(tiles=raw),stock,native))
            tiles.append(dict(job=q["id"],tiles=raw))
        gaps=S["pieces"](T,target,covers+fresh)
        closed=[j for j in range(1,9) if not any(r[0]==j for r in gaps)]
        omissions=[]
        for q in tasks:
            related=[t for t in fresh if t["job"]==q["id"]]
            if related:
                tail=related[-1]
                missing=S["pieces"](T,target,covers+[t for t in fresh if t is not tail])
                reopened=[j for j in closed if any(r[0]==j for r in missing)]
                need(gaps or reopened,"a genuine final tile omission did not reopen a native phase")
                omissions.append(dict(job=q["id"],span=tail["span"],newly_open=reopened,gaps=missing,
                                      coverage={j:None if any(r[0]==j for r in missing) else True
                                                for j in range(1,9)}))
        ledger=loads(S["canonical"](source1["original_j1_through_j8"]["by_phase"]))
        for line in ledger:
            if line["j"] in closed:
                line["covered"]+=1
                line["open"]-=1
            need(line["covered"]+line["open"]+line["empty"]==74,"original phase ledger changed")
        report.update(sieve_prime_cap=limit,sieve_prime_count=len(ps),tiles=tiles,
                      primes_in_gaps=sum(t["prime_count"] for r in tiles for t in r["tiles"]),
                      order_hits=sum(len(t["order_hits"]) for r in tiles for t in r["tiles"]),
                      literal_divisors=hits,excluded_phases=closed,unresolved=gaps,omissions=omissions,
                      original_j1_through_j8=dict(by_phase=ledger,**{
                          k:sum(r[k] for r in ledger) for k in ("covered","empty","open")}))
    raw=S["canonical"](report)
    if args.compare:
        need(args.compare.read_bytes()==raw,"cold receipt differs")
    print(raw.decode("ascii"),end="")


if __name__=="__main__":
    main()
