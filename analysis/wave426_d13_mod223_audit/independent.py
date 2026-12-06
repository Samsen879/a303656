#!/usr/bin/env python3
"""Independent bounded arithmetic audit of the original D13 #3124 receipt."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import combinations_with_replacement
from json import dumps, loads
from lzma import decompress
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

HERE = Path(__file__).resolve().parent
ROOT = Path(argv[1]).resolve() if len(argv) > 1 else HERE.parent
IN = ROOT / "D13_j9_scope_transfer_work"
DRAFT = ROOT / "D13_j9_post3117_stock"
SHA = "d74a3e5ee9bb9f223443ed4cbd6378dfde85c309f85ddf341ead5618effb4cc0"
ORDERS = {29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
STEP, M3 = 32*323*3**19, 3**19
PAIR = [(769,17),(289,17)]
START = {
    3035:("next166753_sparse","5c57979fd13c1ff32ec3049aad2b207d248c207f7d663a62e45132b00bcd5244"),
    3038:("951473_two_gates","f211e4d1edda46e6a375e25cd65c1cea2729b64aa0620d2bacce49106450c0de"),
    3041:("post3038_sparse_transfer","5d5a6d4b67d34f23b02d1f52e29f3972f80b00c62af83e825955aea4f36542c1"),
    3044:("post3041_depth_one","134f162acf95d5c49965e660b6572d28d0d2622a5036bb558fc0388a01523e29"),
    3048:("post3044_prime43","8e33be24c7afc42690f939030998d7443054d33d507c03c56e0793f2ac980aac"),
    3052:("post3048_stock_cover","1068091a8934d611bdf1375f7f27b6000bfe3e58b60d7a4df6fc103987c3bfae"),
    3056:("post3052_693617_multicover","cae6fbf6ea47a942eb281e49d618a11f338dae0d7094e0daaaa5e84c97c20487"),
}
NEXT = ("post3056_input_cover","post3059_ledger_delta","post3061_ledger_fold",
        "post3063_prime59","post3068_mixed_stock","post3073_compact","post3078_prime67",
        "post3079_split_cover","post3085_stock_provenance","post3091_prime71",
        "post3094_compact","post3098_prime73","post3105_mod73","post3110_prime97")


def sha(b):
    return sha256(b).hexdigest()


def canon(x, sort=True):
    return (dumps(x,sort_keys=sort,separators=(",",":"))+"\n").encode()


def pinned(path,h):
    b=path.read_bytes()
    assert sha(b)==h, path
    return b


def fold_digest(n):
    return sha(format(n,"x").encode())


def prime_divisors(n):
    out=[]
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        if p*p>n:
            break
    return out+([n] if n>1 else [])


def first(lo,r,d):
    return lo+(r-lo)%d


def crt(a,d,b,e):
    return a+d*((b-a)*pow(d,-1,e)%e)


def fixture(name,h):
    return loads(pinned(IN/name,h))


def archive_receipt(directory,h):
    return loads(pinned(ROOT/("D13_j9_"+directory)/"receipt.json",h))


def ledger(receipt,scope,projection):
    original={(r["s"],r["phase"]) for r in projection["windows"]}
    base={tuple(r["key"]) for r in scope["keys"] if r["status"]=="open"}
    assert len(original)==74 and len(base)==54 and base<original
    early={pr:archive_receipt(*pin) for pr,pin in START.items()}
    old1=archive_receipt("mixed1268081_sparse","8673f0b44f5f343905233429c4ce115fffc6fe91e23e70ce6fcb0cc558cd34ee")
    old2=archive_receipt("twosign1260097_sparse","3bb1d7144d3c5251519d99a929fa4b45ffba504c4f0b4ef95b41f1390215a01c")
    assert old1["selected"]["status"]=="entire_signed_key_excluded"
    assert all(row["status"]=="signed_key_excluded" for row in old2["windows"])
    previous={(633313,17),tuple(old1["key"]),*(tuple(w["key"]) for w in old2["windows"])}
    assert len(previous)==4 and previous<base
    base_rows=early[3035]["scope_map"]
    keys=[tuple(w["key"]) for w in sorted(base_rows,key=lambda w:(w["signed_addresses"],w["key"]))]
    assert len(keys)==50 and set(keys)==base-previous
    for pr,record in early.items():
        if pr==3035:
            rows=[record["selected"]]
        elif pr==3041:
            rows=record["shortlist"]
        elif pr==3056:
            rows=[record]
        else:
            rows=record["windows"]
        closed={tuple(w["key"]) for w in rows if w["status"]=="signed_key_excluded"}
        assert len(closed)==(1 if pr in (3035,3056) else 2) and closed<=set(keys)
        keys=[k for k in keys if k not in closed]
    log=receipt["ledger_fold"]
    assert len(keys)==38 and sha(canon(keys))==log["old_keys_sha256"]
    checkpoint="75e87bd4c609526b75b59a12cf36723983299708"
    total=0
    removed=[]
    for directory,step in zip(NEXT,log["steps"],strict=True):
        old=archive_receipt(directory,step["receipt_sha256"])
        delta=step["transition"]
        assert step["predecessor"]==checkpoint
        checkpoint=step["commit"]
        retired=[tuple(w["key"]) for w in old["windows"] if w["status"]=="signed_key_excluded"]
        assert retired==list(map(tuple,delta["retired"])) and len(set(retired))==2
        assert set(retired)<=set(keys) and len(keys)==old["initially_open"]==delta["before"]
        assert all(not w["unresolved"] and w["stock_tests"]==w["counts"][-1]
                   and sum(b["counts"][-1] for b in w["live_bands"])==w["stock_tests"]
                   and all(b["product_gcd"]==1 and not b["stock_nonunits"] for b in w["live_bands"])
                   and all(g["product_gcd"]==1 for g in w["groups"]) for w in old["windows"])
        assert sha(canon(keys))==delta["old_keys_sha256"]
        keys=[k for k in keys if k not in retired]
        assert len(keys)==old["open_after"]==delta["after"] and sha(canon(keys))==delta["new_keys_sha256"]
        removed+=retired
        assert old["stock_tests"]==delta["prior_stock_tests"]==sum(w["stock_tests"] for w in old["windows"])
        total+=old["stock_tests"]
        assert len(removed)==step["cumulative_retires"] and total==step["cumulative_stock_tests"]
    assert len(removed)==len(set(removed))==28 and total==255972
    assert keys[:2]==PAIR and len(keys)==10 and sha(canon(keys))==log["new_keys_sha256"]
    assert receipt["ledger_3117"]==log["steps"][-1] and checkpoint==receipt["source_commit"]
    assert receipt["open_after"]==len(keys[2:])==8
    print("ordered ledger",74,54,50,38,10,8,"remaining",keys[2:],sha(canon(keys[2:])))


def receiver(scope):
    path=ROOT/"D13_j9_951473_two_gates"/"replay.py"
    pinned(path,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    pinned(IN/"order-caps.zip","0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957")
    g,H,N,A,S,tags=run_path(str(path))["receiver"](IN,{"prime_divisors":prime_divisors})
    assert tags==[1694572635,337744603] and 2*H*N==3**69768+1
    return g,H,N,A,S,S+52*A


def square(a,p):
    return not a%p or pow(a%p,(p-1)//2,p)==1


def unit_good(native,p):
    g,H,N,A,S,V=native
    a,b,c,d=(x%p for x in (g*N,13*H,S,V))
    return {e for e in range(1,p)
            if all(square(k*e*e-(a-b*e*e)**2,p) for k in (c,d))}


def radicands(native,E,u,power):
    g,H,N,A,S,V=native
    assert N%E==0
    a,b=(g*(N//E))%power,(13*H*E)%power
    t=(a*pow(u,-1,power)-b*u)%power
    return ((S-t*t)%power,(V-t*t)%power)


def local17(native,E,u):
    low,high=radicands(native,E,u,17**3)
    if E%17**2==0 or E%17:
        return low%17,high%17
    assert high%17**2==0
    return low%17,high//17**2


def stock_bounds():
    h30=fixture("signed-bounds.json","3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec")["factor_intervals"]["30"]["last"]
    h31=373968869086193
    f31=fixture("block31-fold.json","70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7")
    assert f31["whole_branch_gcd"]==1 and not f31["gaps"]
    assert first(296728550909,56849,93024)+(f31["covered_count"]-1)*93024==h31
    s33=fixture("block33-scope.json","461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e")
    return h30,h31,{r["x_mod17"]:r["last"] for r in s33["lanes"]}


def geometry(row,receipt,roots,allowed17,route,stocks):
    E=row["E"]
    s,sign=row["key"]
    el,eu=receipt["original_height"]
    lo,hi=-(-el//E),eu//E
    floor=receipt["residual_floor"]
    root=roots[str(sign)]*(1+3**18)%M3
    u3,u32=root*pow(E,-1,M3)%M3,sign*pow(E,-1,32)%32
    assert row["u_inclusive"]==[lo,hi] and row["e_phase"]==[sign,root]
    assert E<el and E*floor**3>eu and receipt["stride"]==STEP
    pmin={b:first(floor,1,q) for b,q in ORDERS.items()}
    h30,h31,h33=stock_bounds()

    def inherited(b,other,limit,r):
        if b==30:
            return limit<=h30
        if b==31:
            return other!=31 and u3%9==5 and u32==17 and limit<=h31
        if b==33:
            return (other is None or ORDERS[other]%17==0) and limit<=h33.get(r%17,0)
        return False

    def span(a,z):
        return dict(first=a,last=z,count=1+(z-a)//STEP)

    actual={}
    labels=[(b,) for b in ORDERS]+list(combinations_with_replacement(ORDERS,2))
    for r in range(323):
        if r%17 not in allowed17 or s*r%19 not in route[19]:
            continue
        x=crt(crt(r,323,u32,32),10336,u3,M3)
        z=hi-(hi-x)%STEP
        orientations={}
        for edge in labels:
            order=gcd(*(ORDERS[b] for b in edge))
            assert STEP%order==0
            a=first(max(lo,prod(pmin[b] for b in edge)),x,STEP)
            if x%order!=1 or a>z:
                continue
            for o in {edge,edge[::-1]}:
                i=o[0]
                if len(o)==1:
                    caught=[i] if inherited(i,None,hi,r) else []
                else:
                    j=o[1]
                    caught=sorted({b for b,c,v in ((i,j,min(isqrt(hi),hi//pmin[j])),(j,i,hi//pmin[i]))
                                   if inherited(b,c,v,r)})
                orientations[o]=(span(a,z),caught)
        if orientations:
            actual[r]=orientations
    comparison={b["r"]:b for b in row["live_bands"]+row["inherited_bands"]}
    assert len(comparison)==len(row["live_bands"])+len(row["inherited_bands"]) and actual.keys()==comparison.keys()
    live,old,used,count=[0,0],[0,0],set(),Counter()
    modulus=stocks[31]
    product=1
    all_live_edges=set()
    for r,orient in actual.items():
        b=comparison[r]
        assert len(b["orientations"])==len(orient)
        assert {tuple(o["edge"]):(o["span"],o["prior_cover"]) for o in b["orientations"]}==orient
        used.update(i for edge in orient for i in edge)
        a=min(v[0]["first"] for v in orient.values())
        z=max(v[0]["last"] for v in orient.values())
        assert b["original"]==span(a,z)
        active={e for e,(_,hit) in orient.items() if not hit}
        all_live_edges|={tuple(sorted(e)) for e in active}
        if not active:
            assert b["prior_covered_prefix"]==b["original"] and "live" not in b
            old[0]+=1
            old[1]+=b["original"]["count"]
            continue
        assert all(31 in e for e in active) and b["cover"]["blocks"]==[31]
        assert b["live"]==span(min(orient[e][0]["first"] for e in active),z)==b["original"]
        assert b["prior_covered_prefix"] is None
        live[0]+=1
        live[1]+=b["live"]["count"]
        value=int(b["product_residue_hex"],16)
        assert 0<=value<modulus and gcd(value,modulus)==b["product_gcd"]==1 and not b["stock_nonunits"]
        product=product*value%modulus
        count.update({j:v for j,v in enumerate(b["counts"])})
    group,=row["groups"]
    assert sorted(all_live_edges)==list(map(tuple,row["original_allocation_signature"]))
    assert gcd(product,modulus)==group["product_gcd"]==1 and product==int(group["product_residue_hex"],16)
    assert group["modulus_sha256"]==fold_digest(modulus) and group["candidates"]==row["stock_tests"]
    assert group["bands"]==live[0] and group["blocks"]==[31] and [count[i] for i in range(len(count))]==row["counts"]
    print("geometry",row["key"],"live",live,"inherited",old,"gcd",gcd(product,modulus))
    return actual,used


def main():
    pins=loads((HERE/"PINNED-HEADS.json").read_bytes())
    for filename,blob in pins["blobs"].items():
        raw=(DRAFT/filename).read_bytes()
        assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==blob
    receipt=loads(pinned(DRAFT/"receipt.json",SHA))
    scope=loads(pinned(ROOT/"D13_j9_scope_transfer"/"scope.json",
          "0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"))
    projection=loads(decompress(pinned(IN/"projection.xz","c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144")))
    hand=fixture("handoff.json","06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65")
    stock_text=fixture("stocks.json","4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa")
    route=dict(fixture("signed-route.json","761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551")["gate_data"])
    native=receiver(scope)
    g,H,N,A,S,V=native
    assert receipt["original_height"]==hand["e_inclusive"] and fold_digest(N)==receipt["original_N_sha256"]==hand["original_N_sha256"]
    assert receipt["residual_floor"]==hand["prime_floor"] and receipt["phase"]==9
    assert [tuple(r["key"]) for r in receipt["windows"]]==PAIR
    stocks={b:int(h,16) for b,h in stock_text}
    for b,m in stocks.items():
        o=ORDERS[b]
        assert gcd(m,prod(v for i,v in stocks.items() if i!=b))==1 and pow(3,o,m)==1
        assert all(gcd(pow(3,o//q,m)-1,m)==1 for q in prime_divisors(o))
        assert receipt["stock_provenance"]["blocks"][str(b)]==dict(
            bits=m.bit_length(),order=o,modulus_sha256=fold_digest(m),
            first_floor_in_order_class=first(receipt["residual_floor"],1,o))
    ledger(receipt,scope,projection)

    stages=receipt["policy"]["translated_unit_gates"]
    assert stages==[29,53,43,59,67,71,73,97,223]
    p=stages[-1]
    Es=[w["E"] for w in receipt["windows"]]
    choices=[]
    for q in range(83,258,2):
        if q in route or q in stages[:-1] or prime_divisors(q)!=[q] or gcd(q,STEP*prod(Es))!=1:
            continue
        choices.append((Fraction(len(unit_good(native,q)),q),q))
    assert min(choices)==(Fraction(42,223),p)
    constants=tuple(c%p for c in (g*N,13*H,S,V))
    assert constants==(205,73,161,70)
    allowed=unit_good(native,p)
    assert len(allowed)==42 and sorted(allowed)==receipt["gate_budget"]["allowed_e"]
    assert allowed=={e for e in range(1,p) if all(square(z,p) for z in radicands(native,1,e,p))}
    print("gate selection",min(choices),"among",len(choices),"native constants",constants)

    projections=[]
    fields=("source_commit","phase","original_height","original_N_sha256","stride","engine_source_sha256")
    common={k:receipt[k] for k in fields}
    common.update(collective_receipt_sha256=SHA,input_ledger_sha256=receipt["ledger_fold"]["new_keys_sha256"])
    expected_counts=[(15468,2993),(33349,6407)]
    prior_total=final_total=checked=0
    untranslated=[]
    first_geometry=None
    for w,expected in zip(receipt["windows"],expected_counts,strict=True):
        E=w["E"]
        s,sign=w["key"]
        assert E==hand["denominator"]*s and N%E==0 and gcd(E,p)==1
        assert w["e_phase"]==[sign,772140047]
        assert (S-3**18-(13*H*w["e_phase"][1])**2)%M3==0
        allowed17={u for u in range(1,17) if all(square(z,17) for z in local17(native,E,u))}
        assert sorted(allowed17)==w["allowed17"]
        assert (E%17==0)==(w["depth17"]==2)
        if w["depth17"]==2:
            assert N%289==E%289==0 and N%4913 and E%4913 and (S%17,V%4913)==(9,289)
            assert local17(native,E,2)==(10,1) and local17(native,E//17,2)==(9,2)
            assert not all(square(z,17) for z in local17(native,E,2))
            assert all(square(z,17) for z in local17(native,E//17,2))
            assert sorted(allowed17)==[1,3,5,8,9,12,14,16]
            print("depth two",E,"mod 17^3 at u=2",radicands(native,E,2,4913),
                  "depth one",radicands(native,E//17,2,4913),"allowed",sorted(allowed17))
        tabs={q:{v*pow(E,-1,q)%q for v in unit_good(native,q)} for q in stages}
        assert {q:sorted(v) for q,v in tabs.items()}=={int(q):v for q,v in w["unit_gates"].items()}
        geom,used=geometry(w,receipt,projection["root"],allowed17,route,stocks)
        union=prod(stocks[b] for b in used)
        owner=next(q for q in receipt["stock_provenance"]["windows"] if q["key"]==w["key"])
        assert gcd(E,union)==1 and (N//E)%union==0 and fold_digest(union)==owner["union_sha256"]
        if first_geometry is None:
            first_geometry=geom
        def prior_pass(u):
            return (u%17 in allowed17 and all(s*u%q in values for q,values in route.items() if q!=17)
                    and all(u%q in tabs[q] for q in stages[:-1]))
        wrong_total=0
        for b in w["live_bands"]:
            assert sorted(b["residue_histograms"])==list(map(str,sorted(stages,key=str)))
            a=b["live"]["first"]
            for control in b["direct_controls"]:
                lo,hi=control["indices"]
                observed=[i for i in range(lo,hi) if prior_pass(a+STEP*i)]
                # Controls are recorded by the old census before the new mod-223 histogram.
                assert observed==control["passing"]
                checked+=hi-lo
            for j,q in enumerate(stages,2):
                entries=b["residue_histograms"][str(q)]
                hist=dict(entries)
                assert len(hist)==len(entries) and all(0<=r<q and n>0 for r,n in hist.items())
                assert (sum(hist.values()),sum(n for r,n in hist.items() if r in tabs[q]))==tuple(b["counts"][j-1:j+1])
                if q==p:
                    wrong_total+=sum(n for r,n in hist.items() if r in allowed)
        assert wrong_total!=expected[1]
        untranslated.append(wrong_total)
        assert tuple(w["counts"][-2:])==expected and w["status"]=="signed_key_excluded" and not w["unresolved"]
        prior_total+=expected[0]
        final_total+=expected[1]
        projection_data=dict(common,window=w)
        correct=sha(canon(projection_data))
        mutant=deepcopy(projection_data)
        mutant["window"]["unit_gates"]={int(k):v for k,v in w["unit_gates"].items()}
        assert sha(canon(mutant))!=correct
        projections.append(dict(key=w["key"],sha256=correct))
        print("projection",w["key"],correct,"numeric-order ablation",sha(canon(mutant)))
        if tuple(w["key"])==PAIR[0]:
            control=receipt["gate_budget"]["native_negative"]
            b=next(b for b in w["live_bands"] if b["r"]==control["r"])
            u=b["live"]["first"]+STEP*control["index"]
            e=E*u
            assert u==control["u"] and e==control["e"] and u<=b["live"]["last"]
            assert receipt["original_height"][0]<=e<=receipt["original_height"][1]
            assert [e%32,e%M3]==w["e_phase"] and prior_pass(u)
            assert N%e==control["N_mod_e"]!=0
            assert radicands(native,E,u,p)==(220,129) and square(220,p) and not square(129,p)
            print("native gate control",b["r"],control["index"],"u/e mod 223",(u%p,e%p),"radicands",(220,129))
    mark=receipt["cover_negative"]
    missed=sorted(e for e,(_,hit) in first_geometry[1].items() if not hit and 29 not in e)
    mutation,=mark["tests"]
    assert mark["key"]==list(PAIR[0]) and mark["r"]==1 and mutation["deleted"]==31
    assert (31,) in missed and missed==list(map(tuple,mutation["missing"])) and gcd(stocks[29],stocks[31])==1
    assert mark["valid"]==[31] and mutation["mutant"]==[29]
    assert (fold_digest(stocks[31]),fold_digest(stocks[29]))==(mark["omitted_stock_sha256"]["31"],mark["substitute_stock_sha256"])
    assert (prior_total,final_total)==(48817,9400) and final_total==receipt["stock_tests"]<30000
    assert canon(dict(collective_receipt_sha256=SHA,projections=projections))==(DRAFT/"projection_digests.json").read_bytes()
    print("covered counts",prior_total,final_total,"untranslated counts",untranslated,
          "direct old-gate addresses",checked,"actual missing orientations",missed)


if __name__=="__main__":
    main()
