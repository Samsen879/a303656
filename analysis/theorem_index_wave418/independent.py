#!/usr/bin/env python3
"""Independent D13 phase 9 ledger and #3094 full newest candidate reconstruction."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha1, sha256
from itertools import combinations_with_replacement
from json import dumps, loads
from lzma import decompress
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
FOLD_HELPER = "89b848d562dd79542bc3f6bf9c0af65d32bb05352873907f2f1f1c9c2b1a65aa"
RECEIVER = "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b"
SOURCES = {
    3021: "D13_j9_scope_transfer",
    3035: "D13_j9_next166753_sparse", 3038: "D13_j9_951473_two_gates",
    3041: "D13_j9_post3038_sparse_transfer", 3044: "D13_j9_post3041_depth_one",
    3048: "D13_j9_post3044_prime43", 3052: "D13_j9_post3048_stock_cover",
    3056: "D13_j9_post3052_693617_multicover", 3059: "D13_j9_post3056_input_cover",
    3061: "D13_j9_post3059_ledger_delta", 3063: "D13_j9_post3061_ledger_fold",
    3068: "D13_j9_post3063_prime59", 3073: "D13_j9_post3068_mixed_stock",
    3078: "D13_j9_post3073_compact", 3079: "D13_j9_post3078_prime67",
    3085: "D13_j9_post3079_split_cover", 3091: "D13_j9_post3085_stock_provenance",
    3094: "D13_j9_post3091_prime71",
}
MODS = (29,53,43,59,67,71)
NINE = (11,23,31,37,41,47,61,79,89)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(x):
    return sha256(x).hexdigest()


def git_blob(x):
    return sha1(f"blob {len(x)}\0".encode()+x).hexdigest()


def load_sources(root):
    pins = loads((HERE/"PINNED-HEADS.json").read_bytes())
    receipts, hashes = {},{}
    for pr, sub in SOURCES.items():
        pin = pins[str(pr)]
        raw = (root/sub/Path(pin["path"]).name).read_bytes()
        assert git_blob(raw)==pin["sha"], pr
        receipts[pr]=loads(raw)
        hashes[pr]=digest(raw)
    assert hashes[3094]=="a7dfbdbeb4b8ddead62b54c0e5468ae7dc3c695878a4e44daa827a1e8692413b"
    return receipts,pins,hashes


def newest_projection(home,r):
    current_blobs={
        "README.md":"498d9992114dd23f1745527c8288ea8fbb56b955",
        "SHA256SUMS":"d8287eb9d852b7f4056cbf405a146e621254c2e2",
        "continuation.json":"4feff2686d92690bd5f91ca4e3cf35b6c738a4d9",
        "projection_digests.json":"d217db467e1950e7b96b23502772d2a756923926",
        "receipt.json":"f18a5f4612c5f8a861982c38ab37a0886cec92af",
        "replay.py":"4c899567a23e04bc02748faf2de6ffb3ab621303",
    }
    for name,pin in current_blobs.items():
        assert git_blob((home/name).read_bytes())==pin, name
    exact=(home/"receipt.json").read_bytes()
    assert exact==canonical(r)
    collective=digest(exact)
    pairs=[]
    for w in r["windows"]:
        projected={k:r[k] for k in ("source_commit","phase","original_height",
                                   "original_N_sha256","stride","engine_source_sha256")}
        projected.update(input_ledger_sha256=r["ledger_fold"]["new_keys_sha256"],
            collective_receipt_sha256=collective,window=w)
        pairs.append(dict(key=w["key"],sha256=digest(canonical(projected))))
    got=dict(collective_receipt_sha256=collective,projections=pairs)
    assert canonical(got)==(home/"projection_digests.json").read_bytes()
    print("All six current Git blob pins and both per-key projection digests agree")


def closures(r,pr):
    if pr==3035:
        return [r["selected"]]
    if pr==3041:
        return [x for x in r["shortlist"] if x["status"]=="signed_key_excluded"]
    if pr==3056:
        return [r]
    return r["windows"]


def ledger(proj,R,pins,hashes):
    universe={(w["s"],w["phase"]) for w in proj["windows"]}
    S=R[3094]
    assert len(universe)==74
    scope={tuple(w["key"]):w["status"] for w in R[3021]["keys"]}
    assert set(scope)==universe
    early={k for k,status in scope.items() if status=="open"}
    ordered=[tuple(r["key"]) for r in sorted(R[3035]["scope_map"],
                                            key=lambda r:(r["signed_addresses"],r["key"]))]
    assert len(early)==54 and len(ordered)==len(set(ordered))==50 and set(ordered)<early
    print("Original keys 74, #3021 open 54, pinned sparse carry open 50;",
          "carry retires", sorted(early-set(ordered)))
    domain=(S["original_N_sha256"],S["original_height"])
    for number in (3035,3038,3041,3044,3048,3052,3056):
        old=len(ordered)
        r=R[number]
        assert (r["original_N_sha256"],r["original_height"])==domain and r["phase"]==9
        chosen=closures(r,number)
        retired=[tuple(w["key"]) for w in chosen]
        assert len(set(retired))==len(retired)==(1 if number in (3035,3056) else 2)
        assert all(w["status"]=="signed_key_excluded" for w in chosen)
        assert set(retired)<=set(ordered)
        ordered=[k for k in ordered if k not in set(retired)]
        if number>=3041:
            assert r["open_after"]==len(ordered)
        print("Ledger", number, old, "->", len(ordered), retired)
    assert len(ordered)==38
    fold=S["ledger_fold"]
    assert digest(canonical(ordered))==fold["old_keys_sha256"]
    seen=[]
    tests=0
    predecessor=pins["3056"]["ref"]
    for step in fold["steps"]+[None]:
        number=int(step["id"]) if step else 3094
        r=R[number]
        assert r["source_commit"]==r["policy"]["source_commit"]==predecessor
        assert (r["original_N_sha256"],r["original_height"])==domain
        assert r["phase"]==9 and r["stride"]==D
        before=len(ordered)
        prehash=digest(canonical(ordered))
        retired=[tuple(w["key"]) for w in r["windows"]]
        assert retired==ordered[:2] and len(retired)==2 and not set(retired).intersection(seen)
        for w in r["windows"]:
            assert w["status"]=="signed_key_excluded" and not w["unresolved"]
            assert w["stock_tests"]==w["counts"][-1]
            assert sum(x["candidates"] for x in w["groups"])==w["stock_tests"]
            assert sum(x["counts"][-1] for x in w["live_bands"])==w["stock_tests"]
            assert all(x["product_gcd"]==1 for x in w["groups"])
            assert all(x["product_gcd"]==1 and not x["stock_nonunits"] for x in w["live_bands"])
        ordered=ordered[2:]
        seen.extend(retired)
        paid=sum(w["stock_tests"] for w in r["windows"])
        assert r["initially_open"]==r["policy"]["initial_open"]==before
        assert r["open_after"]==len(ordered) and paid==r["stock_tests"]==r["admitted"]
        tests+=paid
        head=pins[str(number)]["ref"]
        if step:
            assert (step["commit"],step["receipt_sha256"],step["predecessor"])==(
                head,hashes[number],predecessor)
            assert (step["cumulative_retires"],step["cumulative_stock_tests"])==(len(seen),tests)
            assert step["transition"]==dict(before=before,after=len(ordered),
                old_keys_sha256=prehash,new_keys_sha256=digest(canonical(ordered)),
                prior_stock_tests=paid,retired=[list(k) for k in retired])
        else:
            assert prehash==fold["new_keys_sha256"]
            assert [list(k) for k in seen[:-2]]==fold["retired"]
            assert tests-paid==fold["cumulative_stock_tests"]==168600
        print("Ledger", number, before, "->", len(ordered), retired, "tests",paid)
        predecessor=head
    assert len(ordered)==18 and tests==180579
    print("Final keys in engine order", ordered, "SHA256",digest(canonical(ordered)))


def qr(v,p):
    v %= p
    return v==0 or pow(v,(p-1)//2,p)==1


def unit(e,p,g,H,N,A,sigma):
    # Further independent gate uses a unit square to clear division.
    if e%p==0:
        return False
    x=(e*e)%p
    return all(qr(C*x-(g*N-13*H*x)**2,p) for C in (sigma,sigma+52*A))


def gate17(u,E,g,H,N,A,sigma):
    n,p=3,17
    if u%p==0:
        return False
    assert N%E==0
    t=(g*(N//E)*pow(u,-1,p**n)-13*H*E*u)%p**n
    low,high=(sigma-t*t)%p,(sigma+52*A-t*t)%p**n
    if E%p==0 and E%p**2!=0:
        # Only the depth-one trace has the common factor 17 here.
        assert high%p**2==0
        high//=p**2
    return qr(low,p) and qr(high,p)


def geometry(E, sign, e3, bounds, U17,U19, floors, cover_ends, w):
    lo,hi = bounds
    h30,h31,h33=cover_ends
    rows,inh={},{}
    u3=e3*pow(E,-1,Q)%Q
    u32=sign*pow(E,-1,32)%32
    options=[(b,) for b in ORD]+list(combinations_with_replacement(ORD,2))
    receipt={x["r"]:(where,x) for where in ("live_bands","inherited_bands") for x in w[where]}
    for r in range(323):
        if r%17 not in U17 or r%19 not in U19:
            continue
        key=crt(crt(r,323,u32,32),32*323,u3,Q)
        entries={}
        live={}
        for edge in options:
            order=gcd(*(ORD[b] for b in edge))
            assert D%order==0
            if (key-1)%order:
                continue
            x=first(max(lo,prod(floors[b] for b in edge)),key,D)
            y=hi-(hi-key)%D
            if x>y:
                continue
            for orient in {edge,edge[::-1]}:
                legs=[(orient[0],None,hi)] if len(orient)==1 else [
                    (orient[0],orient[1],min(isqrt(hi),hi//floors[orient[1]])),
                    (orient[1],orient[0],hi//floors[orient[0]])]
                covered=set()
                for b,partner,last in legs:
                    if b==30 and last<=h30:
                        covered.add(30)
                    if b==31 and partner!=31 and (u3%9,u32)==(5,17) and last<=h31:
                        covered.add(31)
                    if b==33 and (partner is None or ORD[partner]%17==0) and last<=h33.get(r%17,0):
                        covered.add(33)
                entries[orient]=(span(x,y),sorted(covered))
                if not covered:
                    live[orient]=x
        if not entries:
            continue
        where,expect=receipt[r]
        assert len(expect["orientations"])==len(entries)
        assert {tuple(o["edge"]):(o["span"],o["prior_cover"]) for o in expect["orientations"]}==entries
        a=min(s[0]["first"] for s in entries.values())
        assert span(a,y)==expect["original"]
        if live:
            cut=min(live.values())
            assert where=="live_bands" and span(cut,y)==expect["live"]
            assert expect["prior_covered_prefix"]==(None if cut==a else span(a,cut-D))
            rows[r]=(cut,y,set(live))
        else:
            assert where=="inherited_bands" and span(a,y)==expect["prior_covered_prefix"]
            inh[r]=span(a,y)["count"]
    assert set(rows).isdisjoint(inh) and set(rows)|set(inh)==set(receipt)
    print("Independent geometry", w["key"], "live/inherited",len(rows),len(inh),
          "inherited addresses",sum(inh.values()))
    return rows,inh


def span(a,b):
    assert a<=b and (b-a)%D==0
    return dict(first=a,last=b,count=1+(b-a)//D)


def native_check(assets,proj,receipt,origin,aux):
    g,H,N,A,sigma,tags=origin
    hand=assets["handoff.json"]
    bounds=hand["e_inclusive"]
    prime_floor=hand["prime_floor"]
    F=hand["denominator"]
    stocks={k:int(v,16) for k,v in assets["stocks.json"]}
    assert 2*H*N==3**69768+1 and ihash(N)==receipt["original_N_sha256"]
    assert tags==receipt["receiver_tags"]==[1694572635,337744603]
    assert bounds==receipt["original_height"] and prime_floor==receipt["residual_floor"]>89
    assert gcd(prod(stocks.values()),F)==1 and F*prime_floor**3>bounds[1]
    assert len(stocks)==6
    for b,o in ORD.items():
        n=stocks[b]
        assert gcd(n,prod(stocks[k] for k in stocks if k!=b))==1 and pow(3,o,n)==1
        assert all(gcd(pow(3,o//p,n)-1,n)==1 for p in aux["primes"](o))
        assert receipt["stock_provenance"]["blocks"][str(b)]==dict(
            bits=n.bit_length(),first_floor_in_order_class=first(prime_floor,1,o),
            modulus_sha256=ihash(n),order=o)
    floors={b:first(prime_floor,1,o) for b,o in ORD.items()}
    cover_ends=aux["old_covers"](assets,stocks,prime_floor)
    assert (g*N%71,13*H%71,sigma%71,(sigma+52*A)%71)==(4,22,4,20)
    e71={e for e in range(1,71) if unit(e,71,g,H,N,A,sigma)}
    assert len(e71)==24 and sorted(e71)==receipt["trial_gate"]["allowed_e"]
    for e in range(1,71):
        t=(4*pow(e,-1,71)-22*e)%71
        assert (e in e71)==(qr(4-t*t,71) and qr(20-t*t,71))
    print("Mod 71 allowed e",sorted(e71))
    wneg=receipt["trial_negative"]
    control_found=False
    hist_before=hist_after=0
    for w,trow in zip(receipt["windows"],receipt["trial_gate"]["rows"]):
        s,sign=w["key"]
        E=F*s
        Qv=N//E
        assert E==w["E"] and N%E==0 and bounds[0]>E and bounds[1]<E*prime_floor**3
        assert N%289==0 and N%4913!=0
        v17=0
        eu=E
        while eu%17==0:
            eu//=17
            v17+=1
        assert v17==w["depth17"]
        e3=proj["root"][str(sign)]*(1+3**18)%Q
        assert (sigma-3**18-(13*H*e3)**2)%Q==0
        assert [sign,e3]==w["e_phase"]
        lo,hi=(-(-bounds[0]//E),bounds[1]//E)
        assert [lo,hi]==w["u_inclusive"]
        table={}
        assert gcd(E,prod(NINE+MODS+(7,13,19)))==1
        p41nonzero=(52*A)%41**2
        assert p41nonzero
        for p in NINE+MODS+(7,13,19):
            table[p]={u for u in range(1,p) if unit(E*u,p,g,H,N,A,sigma)}
            if p==41:
                table[p]={u for u in table[p]
                          if (sigma-(g*Qv*pow(u,-1,p)-13*H*E*u)**2)%p}
            if p in MODS:
                assert sorted(table[p])==w["unit_gates"][str(p)]
        a17={u for u in range(1,17) if gate17(u,E,g,H,N,A,sigma)}
        assert sorted(a17)==w["allowed17"]
        rows,inh=geometry(E,sign,e3,(lo,hi),a17,table[19],floors,cover_ends,w)
        key=tuple(w["key"])
        assert ((len(rows),len(inh),sum(inh.values()))==
            ({(18721,1):(17,4,52368640214),(55777,1):(56,56,246078247084)}[key]))
        projwin=next(x for x in proj["windows"] if (x["s"],x["phase"])==key)
        assert sum(inh.values())+sum(span(a,b)["count"] for a,b,_ in rows.values())==projwin["counts"][8]
        assert set(rows)|set(inh)=={v[0] for v in projwin["states"]}

        liveblocks=set().union(*(set().union(*e) for _,_,e in rows.values()))
        nr=next(x for x in receipt["stock_provenance"]["windows"] if tuple(x["key"])==key)
        assert liveblocks==set(nr["live_allocation_blocks"])
        union=set(nr["live_allocation_blocks"]+nr["prior_covered_allocation_blocks"]+
                  nr["current_cover_blocks"]+nr["prior_cover_blocks"])
        U=prod(stocks[b] for b in union)
        assert gcd(E,U)==1 and Qv%U==0 and ihash(U)==nr["union_sha256"]

        # Reconstruct the two wheels in the physical u coordinate, with
        # a different partition than the producer and a binary-search merge.
        lhs=(11,23,37,41,47)
        rhs=tuple(p for p in NINE if p not in lhs)
        W,V=aux["wheel"](lhs,table),aux["wheel"](rhs,table)
        expect={x["r"]:x for x in w["live_bands"]}
        fullprod,stream,hist=1,sha256(),Counter()
        good=0
        mutant={}
        m=stocks[31 if key==(18721,1) else 33]
        cover=[31 if key==(18721,1) else 33]
        for r,(a,b,allocations) in sorted(rows.items()):
            n=span(a,b)["count"]
            record=expect[r]
            assert record["cover"]["blocks"]==cover
            assert all(set(cover).intersection(edge) for edge in allocations)
            if key==(55777,1) and r==7:
                assert allocations=={(29,33),(33,29),(32,33),(33,32)}
                c=receipt["cover_negative"]
                assert c["r"]==r and c["valid"]==cover and c["omitted_stock_sha256"]=={"33":ihash(m)}
                for test in c["tests"]:
                    rejected=sorted(edge for edge in allocations if not set(edge)&set(test["mutant"]))
                    assert rejected and [list(x) for x in rejected]==test["missing"]
                print("Genuine r=7 live edges: block 29 misses 32/33; block 32 misses 29/33;",
                      "omitting this band loses",n,"addresses")
            ids=aux["sparse"](a,n,W,V)
            before=len(ids)
            ids=[i for i in ids if (a+D*i)%7 in table[7] and (a+D*i)%13 in table[13]]
            counts=[before,len(ids)]
            for p in MODS:
                h=Counter((a+D*i)%p for i in ids)
                assert [list(x) for x in sorted(h.items())]==record["residue_histograms"][str(p)]
                if p==71:
                    hist.update(h)
                    for i in ids:
                        u=a+D*i
                        native=u%p in table[p]
                        untranslated=u%p in e71
                        if native!=untranslated:
                            mutant.setdefault("reject_wrongly" if native else "admit_wrongly",(r,i,u%p,E*u%p))
                        if key==tuple(wneg["key"]) and r==wneg["r"] and i==wneg["i"]:
                            e=E*u
                            t=(4*pow(e,-1,71)-22*e)%71
                            assert not native and wneg["prime"]==71 and (u,e)==(wneg["u"],wneg["e"])
                            assert [(4-t*t)%71,(20-t*t)%71]==wneg["radicands"]==[70,15]
                            assert N%e==wneg["literal_N_mod_e"] and N%e!=0
                            assert a<=u<=b and bounds[0]<=e<=bounds[1] and e%Q==e3 and e%32==sign
                            control_found=True
                ids=[i for i in ids if (a+D*i)%p in table[p]]
                counts.append(len(ids))
            assert counts==record["counts"] and digest(canonical(ids))==record["index_sha256"]
            for c in record["direct_controls"]:
                low,high=c["indices"]
                direct=[i for i in range(low,high) if (a+D*i)%17 in a17 and
                        all((a+D*i)%p in v for p,v in table.items())]
                assert direct==c["passing"]==[i for i in ids if low<=i<high]
            part,seg=1,sha256()
            for i in ids:
                u=a+D*i
                assert gcd(u,m)==1
                assert bounds[0]<=E*u<=bounds[1] and E*u%Q==e3 and E*u%32==sign
                part=part*u%m
                raw=canonical([r,i,u,1])
                seg.update(raw)
                stream.update(raw)
            assert gcd(part,m)==record["product_gcd"]==1 and not record["stock_nonunits"]
            assert format(part,"x")==record["product_residue_hex"]
            assert seg.hexdigest()==record["stock_stream_sha256"]
            good+=len(ids)
            fullprod=fullprod*part%m
        assert len(mutant)==2
        total=sum(hist.values())
        assert [list(x) for x in sorted(hist.items())]==trow["histogram"]
        assert (total,good)==(trow["before"],trow["after"]) and sum(hist[x] for x in table[71])==good
        group,=w["groups"]
        assert group["addresses"]==sum(span(a,b)["count"] for a,b,_ in rows.values())
        assert group["blocks"]==cover and group["candidates"]==good and group["modulus_sha256"]==ihash(m)
        assert gcd(fullprod,m)==group["product_gcd"]==1 and stream.hexdigest()==group["stock_stream_sha256"]
        assert format(fullprod,"x")==group["product_residue_hex"]
        hist_before+=total
        hist_after+=good
        print("Native gate",key,"E mod 71",E%71,"depth mod 17",v17,
              "before/after",total,good,"cover",cover,"unit group hash",ihash(fullprod))
        print("Actual untranslated controls",mutant)
    assert control_found and (hist_before,hist_after)==(35254,11979)
    assert hist_before>receipt["policy"]["max_stock_tests"]>=hist_after
    print("Native nonsense gate control: actual e passes old filters; radicands (70,15); N mod e nonzero.")
    print("Independent #3094 native census and all 11979 stock tests PASS")


def main(root):
    global Q,D,ORD,ihash,first,crt
    Q,D=3**19,32*323*3**19
    helper=root/"wave409-input/independent.py"
    assert digest(helper.read_bytes())==FOLD_HELPER
    aux=run_path(str(helper))
    ORD,ihash,first,crt=(aux[k] for k in ("ORDERS","ihash","first","crt"))
    rec,pins,hashes=load_sources(root)
    assets_path=root/"D13_j9_scope_transfer_work"
    assets={k:aux["pin"](assets_path/k,v) for k,v in aux["PINS"].items() if k!="order-caps.zip"}
    aux["pin"](assets_path/"order-caps.zip",aux["PINS"]["order-caps.zip"])
    proj=loads(decompress(assets.pop("projection.xz")))
    assets={k:loads(v) for k,v in assets.items()}
    ledger(proj,rec,pins,hashes)
    newest_projection(root/SOURCES[3094],rec[3094])
    origin=root/SOURCES[3038]/"replay.py"
    assert digest(origin.read_bytes())==RECEIVER
    native=run_path(str(origin))["receiver"](assets_path,{"prime_divisors":aux["primes"]})
    native_check(assets,proj,rec[3094],native,aux)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=HERE.parent)
    main(p.parse_args().root)
