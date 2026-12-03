#!/usr/bin/env python3
"""Wave 432 | 固定 U D13 j=9 原有符号 74 键的最终两键复验。

运行 python3 -I -B A303656_Wave432.py [已装配工作区根目录]。
审计本地 D13_j9_last_two_frontier/canonical receipt 的明确字节 pin。
最终 #3153 9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43；前序
#3144 b3031fab2bbddced4ebc673fb05d6ef6567f410f。公开 32 个 blob
逐字节验证，共四组平面 JSON 解封与本地 canonical 证据相同。
只检查原 receiver 1694572635、
低 s、有符号、固定 stock / 高度 / 素数下限条件的 74 键。
独立重建全部 16 分块的真实几何及 base 计数，复核四个短控制
及最后尾段的封存索引。逐个核查封存终端候选的全部门与库存，
重算 14572 个 gcd 和两签名。完整分块终端枚举的穷尽性仍沿用
其封存收据；未重跑几分钟的原生枚举、旧库存或写入文件。
#3152 5a4da8c41a7c1e5bb671d31b12aaf0ac789db3f3 的 SourceCoverage
还需证明每个所指 eligible 源见证落入这 74 个键且满足其候选谓词。
该数学映射与逐键证书可靠性的 Lean 前提不由收据/账本字节闭合推出。
"""
from base64 import b85decode
from bisect import bisect_left,bisect_right
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from hashlib import sha1,sha256
from itertools import combinations_with_replacement
from json import loads
from lzma import decompress
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv
from zlib import decompressobj

ROOT=Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parent
PKG=ROOT/"D13_j9_last_two_frontier"
PUB=ROOT/"d13-final-pub"
EXACT_PUB="9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43"
BLOBS={
    "README.md": "84b7039e9e05431693385abf1296c391a365a007",
    "SHA256SUMS": "d52668c826a872c772d7a8b8940d4bb91acf9770",
    "TRANSPORT-SHA256SUMS.txt": "0edb4d3bc371a0f920c1a554aa3665aed742bb24",
    "TRANSPORT.md": "e15997bee7df373f3a408b763676caf7b949bdf4",
    "close_pair.py": "1006d94477eefe1c33cb36802a2da1758c280da6",
    "count_17_17.json.b85.1": "fc17b5a4f18ed49e53113f3d13ce3cd713d4f4b6",
    "count_17_17.json.b85.2": "5faf818ae42a6d747750e31ea620de1f6a6a6015",
    "count_17_17.py": "eab2d76ae2dbdc3f5d7aaa814199508742ab8bc4",
    "finish_1_1.py": "63e7eac7561f94a0b070670e67353eaf6dbbc595",
    "indices_17_17.json": "4d44d8567665cc659f7b6f1b01ce67e2306d1c63",
    "join_29_223_1_1.json": "d5fb43b60824b45ca048f223dd4157a1622cb023",
    "prefix_1_1.json": "1ae0446ec5cf04fea7533429fd14563db9260a82",
    "prefix_1_1.py": "10d7458fc02adc1af1466f39251340f24c23fa79",
    "prefix_join.cpp": "e3c7738325be985390a311dfb9eb52d5fff15944",
    "projection_17_17.json": "27953f4485e18f520e9f61c0f847769aeb9183d8",
    "projection_digests.json": "6ed399601e6a3b9303f13636ee27a6542bb33f54",
    "receipt.json.b85.1": "251e87e2bb681344a800d1f13004b45a78aab873",
    "receipt.json.b85.2": "c754c1698840cba2617e0ac5bce94f93cef4cb9a",
    "receipt_17_17.json.b85.1": "af433b5a4a23a1386d0b0bb9ca2ded6c64af7748",
    "receipt_17_17.json.b85.2": "dacce447e55fb174897cf261819cbdce78a8d855",
    "receipt_1_1.json": "cb032f277b22e39554702ff3d733dacdbd4542cf",
    "scope_1_1.json": "2ef192b6a8497d73469f8ba1d3f34141948274c9",
    "scope_1_1.py": "53b3f27828ec797f7162349b69911816f5938933",
    "settle_17_17.py": "7491ac8d399d97b7f4b6693c27b34d1aa9cbc032",
    "terminal_checkpoint_1_1.json.b85.1": "b1ffd06c0138da754a58547b8002eb89221f2cd6",
    "terminal_checkpoint_1_1.json.b85.2": "26943fb19ea0817fc8181b730c4352a0d30975fd",
    "terminal_checkpoint_1_1.json.b85.3": "b79def0c18378a76b3e8618841b748a4ee1798e0",
    "terminal_checkpoint_1_1.json.b85.4": "8112c5224f25b08f68660f8df08396d9ae37ae81",
    "terminal_join.cpp": "7ed8c6ac933a56bce206f3eced2b46aa6bcad6c9",
    "transport.json": "3bea570da2a4bbaa2511bcb4ad6d558a643aabee",
    "unpack_evidence.py": "78475c312188b41b9d785acd885119781a975213",
    "verify_17_17.py": "2ce9efc46453c611df9ac1505ce0212220b706b7"
}
PIN="72f3c5ba25bc20e647b631e748e1f34f3cde97571e1f99e4fecb3facb522acfc"
FIRST="6046b60fb66b3cbc93af6e6adf0c631c5f817261ec7bd50ff00b2c774448d7c6"
LAST="5964a90486db72219609b7e45a492df9f06b043388700b7df736f3495baf75a9"
PRIOR="129c92df28a566ff5a7d388d11a58309224e88c08af1c10421cb866c957c7cd9"
HEAD="b3031fab2bbddced4ebc673fb05d6ef6567f410f"
STEP,M3=12013134522912,3**19
KEYS=((17,17),(1,1))
OLD=(29,53,43,59,67,71,73,97,223,173,227)
WHEELS=((11,23,37,61,79),(31,41,47,89))


def read(path,digest):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==digest,path
    return raw


def get(name,digest):
    return loads(read(PKG/name,digest))


def verify_public_transport():
    for name,h in BLOBS.items():
        b=(PUB/name).read_bytes()
        assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==h,name
    manifest=loads((PUB/"transport.json").read_bytes())
    assert set(manifest)=={"count_17_17.json","receipt_17_17.json","terminal_checkpoint_1_1.json","receipt.json"}
    total_parts=0
    for name,info in sorted(manifest.items()):
        encoded=b"".join(b"".join((PUB/p).read_bytes().split()) for p in info["parts"])
        z=decompressobj()
        plain=z.decompress(b85decode(encoded))+z.flush()
        assert z.eof and not z.unused_data and not z.unconsumed_tail
        assert len(plain)==info["bytes"] and sha256(plain).hexdigest()==info["sha256"]
        assert plain==(PKG/name).read_bytes()
        total_parts+=len(info["parts"])
    for filename in ("projection_digests.json","indices_17_17.json","receipt_1_1.json","scope_1_1.json",
                     "projection_17_17.json","join_29_223_1_1.json"):
        assert (PUB/filename).read_bytes()==(PKG/filename).read_bytes()
    assert total_parts==10 and manifest["receipt.json"]["sha256"]==PIN
    print("published pinned blobs",EXACT_PUB,len(BLOBS),"flat parts",total_parts,"canonical",PIN)


def inputs():
    p=ROOT/"A303656_Wave431.py"
    read(p,"b664ef958e00ad2cde18906addbd42c761e5500f8188045d6827a8a3cfbfe77f")
    newer=run_path(str(p))
    p=ROOT/"A303656_Wave428.py"
    read(p,"4b6dc8f6d5c5004a6490d73914f0f5e7e4e2a108244536b5eda96497f83dd8fb")
    older=run_path(str(p))
    return newer,older,older["load_audit"]()


def ledger(combined,geo,newer,older,scope,projection):
    pinned,canon,sha=geo["pinned"],geo["canon"],geo["sha"]
    native={(w["s"],w["phase"]) for w in projection["windows"]}
    support={tuple(w["key"]):w["status"] for w in scope["keys"]}
    open54={p for p,status in support.items() if status=="open"}
    assert len(native)==len(support)==len(scope["keys"])==74 and set(support)==native
    assert Counter(support.values())==dict(empty=5,open=54,previously_sealed=1,transfer_closed=14)
    for w,audit in zip(projection["windows"],scope["keys"],strict=True):
        assert (w["s"],w["phase"])==tuple(audit["key"]) and w["counts"][8]==audit["before"]
        if audit["status"]=="empty":
            assert audit["before"]==0
    one=geo["archive_receipt"]("singleton633313_sparse",
        "b2cda148b598872b0a70d791695bfa59500071b30f7380a1f7122cd966c0fd21")
    pair=geo["archive_receipt"]("pair633313_sparse",
        "83216a7732a4b89cec4f450cb6ae1ea772e8d914e6df3b0fb1ddaffa5590a929")
    k=tuple(one["key"])
    assert k==tuple(pair["key"])==(633313,17) and k in open54
    assert all(w["phase"]==9 and w["original_N_sha256"]==combined["original_N_sha256"]
               and w["original_height"]==combined["original_height"] for w in (one,pair))
    assert one["status"]=="excluded_by_exact_stock_nondivisibility" and one["stock_nonunits"]==[]
    assert pair["pair_excluded"] and pair["entire_key_excluded_with_prior_singleton"] and pair["stock_nonunits"]==[]
    p3031=geo["archive_receipt"]("mixed1268081_sparse",
        "8673f0b44f5f343905233429c4ce115fffc6fe91e23e70ce6fcb0cc558cd34ee")
    open53={tuple(w["key"]) for w in p3031["open_key_map"]}
    assert len(p3031["open_key_map"])==len(open53)==53 and open53==open54-{k}
    assert p3031["selected"]["status"]=="entire_signed_key_excluded"
    p3033=geo["archive_receipt"]("twosign1260097_sparse",
        "3bb1d7144d3c5251519d99a929fa4b45ffba504c4f0b4ef95b41f1390215a01c")
    cut={tuple(p3031["key"]),*(tuple(w["key"]) for w in p3033["windows"])}
    assert len(cut)==3 and cut<open53
    assert p3033["original_N_sha256"]==combined["original_N_sha256"] and p3033["original_height"]==combined["original_height"]
    assert all(w["status"]=="signed_key_excluded" for w in p3033["windows"])
    base=geo["archive_receipt"](*geo["START"][3035])
    open50={tuple(w["key"]) for w in base["scope_map"]}
    assert len(open50)==len(base["scope_map"])==50 and open50==open53-cut
    open38=set(open50)
    for number in (3035,3038,3041,3044,3048,3052,3056):
        archived=geo["archive_receipt"](*geo["START"][number])
        if number==3035:
            rows=[archived["selected"]]
        elif number==3041:
            rows=archived["shortlist"]
        elif number==3056:
            rows=[archived]
        else:
            rows=archived["windows"]
        removed={tuple(row["key"]) for row in rows if row["status"]=="signed_key_excluded"}
        assert len(removed)==(1 if number in (3035,3056) else 2) and removed<=open38
        open38-=removed
    assert len(open38)==38
    print("exact original scope transitions 74->54->53->50->38; closures",k,sorted(cut))

    prior_raw=pinned(ROOT/"wave431-input"/"receipt.json",PRIOR)
    prior=loads(prior_raw)
    newer["frontier"](prior,older,geo,scope,projection)
    assert prior["stock_tests"]==8039 and prior["open_after"]==2
    step=combined["ledger_3144"]
    old=prior["ledger_fold"]
    now=combined["ledger_fold"]
    assert step["id"]=="3144" and step["commit"]==HEAD and step["predecessor"]==prior["source_commit"]
    assert step["receipt_sha256"]==sha(prior_raw) and now["steps"]==old["steps"]+[step]
    assert step["transition"]==dict(before=4,after=2,retired=[w["key"] for w in prior["windows"]],
           old_keys_sha256=old["new_keys_sha256"],new_keys_sha256=sha(canon(KEYS)),prior_stock_tests=8039)
    assert now["retired"]==old["retired"]+step["transition"]["retired"]
    assert len(now["retired"])==len({tuple(k) for k in now["retired"]})==36
    assert now["cumulative_stock_tests"]==old["cumulative_stock_tests"]+8039==306387
    retired=set(map(tuple,now["retired"]))
    assert retired.isdisjoint(KEYS) and retired|set(KEYS)==open38
    assert now["after"]==2 and combined["initially_open"]==2 and combined["open_after"]==0
    assert [tuple(w["key"]) for w in combined["windows"]]==list(KEYS)
    assert len(native-open54)+1+len(cut)+len(open50)-now["before"]+len(now["retired"])+len(KEYS)==74
    print("same original key set 50->38 and continued ordered digest",now["new_keys_sha256"],"2->0")


def geometry(w,combined,projection,a17,gates,geo):
    F=w["E"]
    s,sign=w["key"]
    L,H=combined["original_height"]
    lo,hi=-(-L//F),H//F
    root=projection["root"][str(sign)]*(1+3**18)%M3
    u3,u32=root*pow(F,-1,M3)%M3,sign*pow(F,-1,32)%32
    assert w["e_phase"]==[sign,root] and w["u_inclusive"]==[lo,hi]
    floor=combined["residual_floor"]
    assert F<L and F*floor**3>H
    h30,h31,h33=geo["stock_bounds"]()
    labels=geo["ORDERS"]
    pmin={i:geo["first"](floor,1,labels[i]) for i in labels}

    def prior(i,partner,edge,r):
        return ((i==30 and edge<=h30)
                or (i==31 and partner!=31 and (u3%9,u32)==(5,17) and edge<=h31)
                or (i==33 and (partner is None or labels[partner]%17==0) and edge<=h33.get(r%17,0)))

    exact={}
    for r in range(323):
        if r%17 not in a17 or s*r%19 not in gates[19]:
            continue
        u=geo["crt"](geo["crt"](r,323,u32,32),10336,u3,M3)
        z=hi-(hi-u)%STEP
        choices={}
        for edge in [(i,) for i in labels]+list(combinations_with_replacement(labels,2)):
            order=gcd(*(labels[i] for i in edge))
            if u%order!=1:
                continue
            assert STEP%order==0
            a=geo["first"](max(lo,prod(pmin[i] for i in edge)),u,STEP)
            if a>z:
                continue
            for o in {edge,edge[::-1]}:
                if len(o)==1:
                    i,=o
                    probes=[(i,None,hi)]
                else:
                    i,j=o
                    probes=[(i,j,min(isqrt(hi),hi//pmin[j])),(j,i,hi//pmin[i])]
                cover=sorted({i for i,j,h in probes if prior(i,j,h,r)})
                choices[o]=(dict(first=a,last=z,count=(z-a)//STEP+1),cover)
        if choices:
            exact[r]=choices
    return exact


def reconstruct_bands(w,exact,stocks,N,geo):
    owned=set()
    bands=w["live_bands"]
    assert not w["inherited_bands"] and len(exact)==len(bands)
    assert set(exact)=={b["r"] for b in bands}
    for b in bands:
        choices=exact[b["r"]]
        assert choices=={tuple(v["edge"]):(v["span"],v["prior_cover"]) for v in b["orientations"]}
        assert len(choices)==len(b["orientations"])
        a=min(s["first"] for s,_ in choices.values())
        z=max(s["last"] for s,_ in choices.values())
        n=(z-a)//STEP+1
        assert b["live"]==b["original"]==dict(first=a,last=z,count=n)
        assert not b["prior_covered_prefix"] and b["cover"]["blocks"]==[31]
        active={o for o,(_,h) in choices.items() if not h}
        assert active and all(31 in e for e in active)
        for e,(_,h) in choices.items():
            owned.update(e)
            owned.update(h)
    E=w["E"]
    q,rem=divmod(N,E)
    U=prod(stocks[i] for i in owned)
    assert not rem and gcd(U,E)==1 and q%U==0
    return owned


def unit_tables(older,native,E,ps):
    return {p:older["accepted"](older["native_table"](native,E,p),p) for p in ps}


def wheel(a,s,route,primes,geo):
    m,roots=1,[0]
    for p in primes:
        allowed={(u*pow(s,-1,p)-a)*pow(STEP,-1,p)%p for u in route[p]}
        roots=[geo["crt"](i,m,j,p) for i in roots for j in allowed]
        m*=p
    assert len(roots)==len(set(roots))
    return m,sorted(roots)


def base_count(w1,w2,n):
    m,X=w1
    q,Y=w2
    assert 0<n<=m*q and gcd(m,q)==1
    inv=pow(m,-1,q)
    y=sorted(b*inv%q for b in Y)
    rank=y+[z+q for z in y]
    total=0
    for a in X:
        if a>=n:
            break
        h=(n-1-a)//m
        begin=a*inv%q
        total+=bisect_right(rank,begin+h)-bisect_left(rank,begin)
    return total


def mask_in_window(start,n,s,route,tabs,geo,extra):
    left,right=(wheel(start,s,route,p,geo) for p in WHEELS)
    m,X=left
    q,Y=right
    Y=set(Y)
    base=group=0
    indices=[]
    for a in X:
        for i in range(a,n,m):
            if i%q not in Y:
                continue
            u=start+STEP*i
            base+=1
            if all(u%p in tabs[p] for p in (29,223)):
                group+=1
            if all(s*u%p in route[p] for p in (7,13)) and all(u%p in tabs[p] for p in extra):
                indices.append(i)
    return base,group,sorted(indices)


def validate_1_geometry(w,x,checkpoint,scope,grouped,route,tabs,geo,exact):
    # The independent CRT wheels have a different split. Rank-count the
    # entire eight tails without visiting their billions of base matches.
    byband=dict(checkpoint["indices"])
    assert len(byband)==len(checkpoint["indices"])==8
    chunks=checkpoint["chunks"]
    assert len(chunks)==16 and chunks==x["terminal_chunks"]
    assert checkpoint["independent_controls"]==x["independent_controls"] and len(x["independent_controls"])==4
    assert checkpoint["terminal_order"]==x["terminal_order"]
    assert scope["E"]==w["E"] and scope["u_inclusive"]==w["u_inclusive"] and scope["e_phase"]==w["e_phase"]
    assert scope["key"]==w["key"] and scope["stride"]==STEP and grouped["key"]==w["key"]
    assert grouped["moduli"]==[29,223] and grouped["allowed_counts"]==[len(tabs[p]) for p in (29,223)]
    sums=Counter()
    intervals={}
    for j,(b,sc,gr) in enumerate(zip(w["live_bands"],scope["bands"],grouped["bands"],strict=True)):
        r=b["r"]
        a,last,n=(b["live"][p] for p in ("first","last","count"))
        assert r==sc["r"]==gr["r"] and n==sc["addresses"]
        assert sorted([list(o) for o,(_,h) in exact[r].items() if not h])==sc["active_edges"]
        ix=byband[r]
        assert ix==sorted(set(ix)) and len(ix)==b["counts"][0] and geo["sha"](geo["canon"](ix))==b["old_index_sha256"]
        left,right=(wheel(a,1,route,p,geo) for p in WHEELS)
        P=left[0]*right[0]
        expect=len(left[1])*len(right[1])
        assert (P,expect)==(scope["period"],scope["period_visits"])==(239835013864787,3892838400)
        assert P<n<2*P and last==a+STEP*(n-1)
        for k,(p,offset,size) in enumerate((("first_chunk",0,P),("tail",P,n-P))):
            u0=a+STEP*offset
            z=u0+STEP*(size-1)
            ck=chunks[2*j+k]
            assert (ck["r"],ck["part"],ck["first"],ck["last"],ck["length"])==(r,p,u0,z,size)
            assert sc[p]==dict(first=u0,last=z,length=size,base_visits=ck["base"])
            if k:
                T1,T2=(wheel(u0,1,route,s,geo) for s in WHEELS)
                expect=base_count(T1,T2,size)
                assert expect==base_count(T2,T1,size)
                assert chunks[2*j]["last"]+STEP==u0 and z==last
            assert expect==ck["base"] and gr[p]==ck["group"]
            sliced=[i-offset for i in ix[bisect_left(ix,offset):bisect_left(ix,offset+size)]]
            assert len(sliced)==ck["terminal"] and geo["sha"](geo["canon"](sliced))==ck["index_sha256"]
            intervals[r,p]=(u0,z,size,offset,ck)
            sums.update(base=ck["base"],group=ck["group"],terminal=ck["terminal"])
        assert not a+STEP*n<=w["u_inclusive"][1]
    assert dict(sums)==dict(base=31826154982,group=2066951276,terminal=37849)
    assert (scope["exact_base_visits"],grouped["base_visits"],grouped["prefix_visits"])==(
           sums["base"],sums["base"],sums["group"])
    for c in x["independent_controls"]:
        start=c["first"]
        base,group,indices=mask_in_window(start,c["count"],1,route,tabs,geo,OLD)
        assert (base,group,len(indices),geo["sha"](geo["canon"](indices)))==(
               c["base"],c["group"],c["terminal"],c["index_sha256"])
    # A nonempty independent check in the last short tail. Use the first
    # sealed old index within it, not a guessed interval of lucky residues.
    last=w["live_bands"][-1]
    r=last["r"]
    a,z,n,offset,ck=intervals[r,"tail"]
    ix=byband[r]
    local=next(i for i in ix[bisect_left(ix,offset):]
               if (last["live"]["first"]+STEP*i)%239 in tabs[239])
    start_i=max(offset,local-25000000)
    stop=min(offset+n,start_i+50000000)
    begin=last["live"]["first"]+STEP*start_i
    base,group,indices=mask_in_window(begin,stop-start_i,1,route,tabs,geo,OLD)
    stopped=[i-start_i for i in ix[bisect_left(ix,start_i):bisect_left(ix,stop)]]
    assert indices==stopped and local-start_i in indices
    new_positive=[i for i in indices if (begin+STEP*i)%239 in tabs[239]]
    assert local-start_i in new_positive
    assert len(byband)==8
    print("16 exact chunk geometry/base tallies",dict(sums),"4 published short controls PASS")
    print("last short tail native",r,a,z,n,ck["terminal"],"fresh positive control",
          start_i,stop,base,group,indices,"mod239 positive",new_positive)
    return byband


def validate_stock(w,indices,route,tabs,a17,stocks,native,geo,is_last):
    E=w["E"]
    s,_=w["key"]
    M=stocks[31]
    gprod=1
    group_hash=sha256()
    n0=n1=0
    for b in w["live_bands"]:
        r=b["r"]
        ix=indices[r]
        assert ix==sorted(set(ix))
        a,z,n=(b["live"][v] for v in ("first","last","count"))
        prod1=1
        kept=[]
        h=sha256()
        hist=Counter()
        for i in ix:
            assert 0<=i<n
            u=a+STEP*i
            e=E*u
            assert u<=z and (e%32,e%M3)==tuple(w["e_phase"])
            assert u%17 in a17 and all(s*u%p in h0 for p,h0 in route.items() if p!=17)
            assert all(u%p in tabs[p] for p in OLD)
            if is_last:
                hist[u%239]+=1
                if u%239 not in tabs[239]:
                    continue
            assert gcd(u,M)==1
            rec=geo["canon"]([r,i,u,1])
            kept.append(i)
            h.update(rec)
            group_hash.update(rec)
            prod1=prod1*u%M
        if is_last:
            assert sorted(hist.items())==list(map(tuple,b["new_gate_histogram"]))
            assert b["counts"]==[len(ix),len(kept)]
        assert len(kept)==b["counts"][-1] and geo["sha"](geo["canon"](kept))==b["index_sha256"]
        assert h.hexdigest()==b["stock_stream_sha256"]
        assert prod1==int(b["product_residue_hex"],16) and gcd(prod1,M)==b["product_gcd"]==1 and not b["stock_nonunits"]
        n0+=len(ix)
        n1+=len(kept)
        gprod=gprod*prod1%M
    group,=w["groups"]
    assert group["candidates"]==n1==w["stock_tests"] and int(group["product_residue_hex"],16)==gprod
    assert gcd(gprod,M)==group["product_gcd"]==1 and group["stock_stream_sha256"]==group_hash.hexdigest()
    assert group["modulus_sha256"]==geo["fold_digest"](M) and group["blocks"]==[31]
    print("sealed-index exact scalar plus products",w["key"],n0,n1,"unit group gcd",gcd(gprod,M))
    return n0,n1


def combine(x,first,last,geo):
    independent=deepcopy(first)
    independent["windows"]+=last["windows"]
    independent["stock_tests"]=first["stock_tests"]+last["stock_tests"]
    independent["admitted"]=independent["stock_tests"]
    independent["open_after"]=0
    independent["policy"]["additional_gate_scope"]=[1,1]
    independent["gate_budget"]=dict(prime=239,candidates=14572,combined_cap=30000,
         per_key=[dict(key=[17,17],before=6327,after=6327),dict(key=[1,1],before=37849,after=8245)])
    independent["last_key_proof"]=dict(sha256=LAST,first_sha256=FIRST,exact_chunks=16,
         base_visits=31826154982,early_group_visits=2066951276,terminal_control_count=4,
         stock_provenance=last["stock_provenance"])
    raw=(PKG/"receipt.json").read_bytes()
    assert independent==x and geo["canon"](independent)==raw
    common={k:x[k] for k in ("source_commit","phase","original_height","original_N_sha256","stride")}
    common.update(collective_receipt_sha256=PIN,input_ledger_sha256=x["ledger_fold"]["new_keys_sha256"])
    signed=[dict(key=w["key"],sha256=geo["sha"](geo["canon"](dict(common,window=w)))) for w in x["windows"]]
    out=geo["canon"](dict(collective_receipt_sha256=PIN,projections=signed))
    assert out==read(PKG/"projection_digests.json","5f68e06f345a837374bad07dcdf36b12a34352b5b6fa9595def6541add028c9c")
    print("combined receipt byte-for-byte",PIN,"two true projections",signed)


def main():
    verify_public_transport()
    newer,older,geo=inputs()
    assert (PKG/"receipt.json").is_file()
    x=get("receipt.json",PIN)
    first=get("receipt_17_17.json",FIRST)
    last=get("receipt_1_1.json",LAST)
    assert last["prior_17_17_sha256"]==FIRST and x["source_commit"]==first["source_commit"]==last["source_commit"]==HEAD
    assert first["open_after"]==last["initially_open"]==1 and last["open_after"]==0
    scope=loads(read(ROOT/"D13_j9_scope_transfer"/"scope.json",
          "0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"))
    pj=loads(decompress(read(ROOT/"D13_j9_scope_transfer_work"/"projection.xz",
          "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144")))
    ledger(x,geo,newer,older,scope,pj)
    native=geo["receiver"](scope)
    g,H,N,A,L,U=native
    hand=geo["fixture"]("handoff.json","06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65")
    route=dict(geo["fixture"]("signed-route.json","761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551")["gate_data"])
    stocks={p:int(h,16) for p,h in geo["fixture"]("stocks.json",
                    "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa")}
    assert hand["e_inclusive"]==x["original_height"]==first["original_height"]==last["original_height"]
    assert hand["prime_floor"]==x["residual_floor"] and geo["fold_digest"](N)==hand["original_N_sha256"]==x["original_N_sha256"]
    for i,o in geo["ORDERS"].items():
        m=stocks[i]
        assert gcd(m,prod(v for k,v in stocks.items() if i!=k))==1
        assert pow(3,o,m)==1 and all(gcd(pow(3,o//q,m)-1,m)==1 for q in geo["prime_divisors"](o))
    assert x["policy"]["translated_unit_gates"]==list(OLD) and x["policy"]["additional_gate_scope"]==[1,1]

    w1,w2=x["windows"]
    E1,E2=w1["E"],w2["E"]
    assert (E1,E2)==(17*hand["denominator"],hand["denominator"])
    assert N%289==0 and N%4913 and E1%17==0 and E1%289 and E2%17
    assert N%E1==N%E2==0
    assert first["gate_budget"]["prime"] is None and "239" not in w1["unit_gates"]
    assert last["gate_budget"]["prime"]==239 and last["gate_budget"]["remaining_budget"]==30000-6327==23673
    allowed1={u for u in range(1,17) if all(older["square"](v,17)
             for v in newer["depth17"](native,E1,u,1)[0])}
    allowed2=older["accepted"](older["native_table"](native,E2,17),17)
    assert sorted(allowed1)==w1["allowed17"] and sorted(allowed2)==w2["allowed17"]
    assert (w1["depth17"],w2["depth17"])==(1,0)
    corr,unc=newer["depth17"](native,E1,3,1)
    assert corr==(9,14) and tuple(v%17 for v in unc)==(9,0)
    rawgeom=geometry(w1,x,pj,set(range(1,17)),route,geo)
    r=min(r for r in rawgeom if r%17==3)
    u=min(s["first"] for s,h in rawgeom[r].values())
    assert u%17==3 and (E1*u%32,E1*u%M3)==tuple(w1["e_phase"])
    assert newer["depth17"](native,E1,u,1)[0]==corr
    print("native depth one",r,u,"literal mod4913",unc,"normalized",corr,"wrong",(9,0))

    geo1=geometry(w1,x,pj,allowed1,route,geo)
    geo2=geometry(w2,x,pj,allowed2,route,geo)
    own1=reconstruct_bands(w1,geo1,stocks,N,geo)
    own2=reconstruct_bands(w2,geo2,stocks,N,geo)
    assert geo["fold_digest"](prod(stocks[p] for p in own1))==x["stock_provenance"]["windows"][0]["union_sha256"]
    assert own2=={30,31,33} and geo["fold_digest"](prod(stocks[p] for p in own2))==last["stock_provenance"]["union_sha256"]
    assert len(geo1)==23 and sum(b["live"]["count"] for b in w1["live_bands"])==331603620714430
    assert len(geo2)==8 and sum(b["live"]["count"] for b in w2["live_bands"])==1960786626833142

    trials=[(Fraction(len(older["accepted"](older["native_table"](native,1,p),p)),p),p)
            for p in range(83,258,2)
            if p not in route and p not in OLD and geo["prime_divisors"](p)==[p] and gcd(p,E2*STEP)==1]
    assert min(trials)==(Fraction(52,239),239)
    assert tuple(z%239 for z in (g*N,13*H,L,U))==(185,134,207,130)
    allow239=older["accepted"](older["native_table"](native,1,239),239)
    assert len(allow239)==52 and sorted(allow239)==last["gate_budget"]["allowed_e"]
    print("new unit mod239",min(trials),"constants",(185,134,207,130),"scope only (1,1)")
    tabs1=unit_tables(older,native,E1,OLD)
    tabs2=unit_tables(older,native,E2,OLD+(239,))
    assert {str(p):sorted(v) for p,v in tabs1.items()}==w1["unit_gates"]
    assert {str(p):sorted(v) for p,v in tabs2.items()}==w2["unit_gates"]
    assert {E2*u%239 for u in tabs2[239]}==allow239

    count=get("count_17_17.json","650e3a20f72f3efc5b431aee3eefe7a2541d9a9fda8a78c6ba0517ffdc620ad6")
    assert count["stock_tests_performed"]==0 and count["conditional_scope"]["ordered_keys"]==list(map(list,KEYS))
    assert first["census_sha256"]==x["census_sha256"]=="650e3a20f72f3efc5b431aee3eefe7a2541d9a9fda8a78c6ba0517ffdc620ad6"
    indices1=get("indices_17_17.json","8d5dc8a4281c5d7b8ef6f0c36db8e504af02c17bcb9d86e25d466202ba45697d")
    assert len(indices1)==len(dict(indices1))==23 and count["indices_sha256"]==x["indices_sha256"]
    scope1=get("scope_1_1.json","574db729dfa956e329e356048e122371c35da6167dbba066203e2a6e28557d50")
    grouped=get("join_29_223_1_1.json","ad631714eff979d1815f0d59abd1aad26fbdff7120720c8641d9439566b9fbc9")
    checkpoint=get("terminal_checkpoint_1_1.json",last["terminal_checkpoint_sha256"])
    indices2=validate_1_geometry(w2,last,checkpoint,scope1,grouped,route,tabs2,geo,geo2)
    a,b=validate_stock(w1,dict(indices1),route,tabs1,allowed1,stocks,native,geo,False)
    c,d=validate_stock(w2,indices2,route,tabs2,allowed2,stocks,native,geo,True)
    assert (a,b,c,d)==(6327,6327,37849,8245) and b+d==x["stock_tests"]==14572
    combine(x,first,last,geo)


if __name__=="__main__":
    main()
