#!/usr/bin/env python3
"""Wave 431 | #3144 原 D13 fixed-U、j=9 有符号固定范围复验。

运行 python3 -I -B A303656_Wave431.py [已装配工作区根目录]。
固定 b3031fab2bbddced4ebc673fb05d6ef6567f410f 与公开目录
analysis/d13_j9_post3134_mod227。各 Git blob 在 wave431-input，
按五片字节核验、解封压缩流及 canonical re-encode。两份新签名
为 (193,1)、(17,1)。本脚本独立重建原带方向、实际库存所有权、
模 17 与 227、短前缀和每级计数，重折叠固化产品并核签名投影。
没有重跑旧库存或 8039 个新逐候选 gcd。两开放键只属这个历史
固定范围；未执行 GitHub 或文件写入。
"""
from base64 import b85decode
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha1,sha256
from itertools import combinations,combinations_with_replacement
from json import loads
from lzma import decompress
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv
from zlib import decompressobj

ROOT=Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parent
DRAFT=ROOT/"wave431-input"
HEAD="b3031fab2bbddced4ebc673fb05d6ef6567f410f"
PRIOR="0f81c20d82e22a3968e5248894e7a52bc52e26e3"
RECEIPT="129c92df28a566ff5a7d388d11a58309224e88c08af1c10421cb866c957c7cd9"
OLD=([29,53,43,59,67,71,73,97,223,173])
KEYS=((193,1),(17,1))
STEP,M3=12013134522912,3**19
BLOBS={
    "README.md": "255f3aeb6b64e21d5df6a1fee2a30740617a2110",
    "SHA256SUMS": "2069fdc8125941744d881363e1fda3fbf1fd1f78",
    "TRANSPORT-SHA256SUMS.txt": "90d47b483ddbacb59b8ec3558825f43e0fa6e6fe",
    "census.cpp": "395482d0e26075aa72ce5c0ebb538ed442395f08",
    "projection_digests.json": "661167f6c503d26e88d2bb27961bd99a4c3aad2c",
    "receipt.b85.1": "d4b9abca6cea476a63900bed9c1f077eb752f9a5",
    "receipt.b85.2": "efdddaf4c27284b1a1645a7f8e2e0d7062fc3afc",
    "receipt.b85.3": "2fcb88993985a5869ed05579af4728c97759e093",
    "receipt.b85.4": "918c55287924963050fa6b1a53ca5d8230b91383",
    "receipt.b85.5": "be7d4f7f8a76c587e0e84f1381c5d3e0fa80d8df",
    "replay.py": "25d03b51da992087d1ea00db9874f3bf6b85a098",
    "unpack_receipt.py": "04778c9a8991af6549e398e8a5f4ab3b0aa4a6f2",
    "verify_projections.py": "66b111fc3dc8bebb96fac7e1d497e9d27a22c002"
}


def transport(geo):
    for filename,want in BLOBS.items():
        raw=(DRAFT/filename).read_bytes()
        assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==want,filename
    transport_manifest=(DRAFT/"TRANSPORT-SHA256SUMS.txt").read_text()
    for line in transport_manifest.splitlines():
        sha,fn=line.split()
        geo["pinned"](DRAFT/fn,sha)
    encoded=b"".join((DRAFT/f"receipt.b85.{i}").read_bytes() for i in range(1,6))
    rawstream=b85decode(b"".join(encoded.split()))
    inflater=decompressobj()
    raw=inflater.decompress(rawstream)+inflater.flush()
    assert inflater.eof and not inflater.unused_data and not inflater.unconsumed_tail
    s=loads(raw)
    # The collective producer sorts integer prime keys numerically
    # before JSON converts them to strings. The projection signs the
    # reparsed window and sorts those strings lexically.
    def typed(value,field=None):
        if isinstance(value,list):
            return [typed(v) for v in value]
        if isinstance(value,dict):
            numeric=field in ("unit_gates","residue_histograms")
            return {(int(k) if numeric else k):typed(v,k) for k,v in value.items()}
        return value
    assert raw==geo["canon"](typed(s))==geo["canon"](s,sort=False)==(DRAFT/"receipt.json").read_bytes()
    assert raw!=geo["canon"](s)
    assert len(raw)==1513085 and sha256(raw).hexdigest()==RECEIPT
    print("canonical bytes from five checked public pieces",len(raw),RECEIPT)
    return s


def frontier(x,old,geo,scope,pj):
    pinned,canon,sha=geo["pinned"],geo["canon"],geo["sha"]
    before_raw=pinned(ROOT/"D13_j9_post3129_nonunit97"/"receipt.json",
               "a5168a63c25a81e06c85a93084512eef09bfa18bcdb113909342366bee14d490")
    before=loads(before_raw)
    old["ancestral_ledger"](before,geo,scope,pj)
    four=[(193,1),(17,1),(17,17),(1,1)]
    step=x["ledger_3134"]
    t=step["transition"]
    oldfold=before["ledger_fold"]
    new=x["ledger_fold"]
    assert step["id"]=="3134" and step["commit"]==PRIOR
    assert step["predecessor"]==oldfold["steps"][-1]["commit"]=="3ae033376562b42efa9d9826fa65db3a4591904d"
    assert t["old_keys_sha256"]==oldfold["new_keys_sha256"] and t["new_keys_sha256"]==sha(canon(four))
    assert step["receipt_sha256"]==sha(before_raw) and new["steps"]==oldfold["steps"]+[step]
    assert t["retired"]==[w["key"] for w in before["windows"]]==[[97,1],[97,17]]
    assert all(w["status"]=="signed_key_excluded" and not w["unresolved"]
               and all(b["product_gcd"]==1 and not b["stock_nonunits"] for b in w["live_bands"])
               for w in before["windows"])
    assert t["prior_stock_tests"]==before["stock_tests"]==9578
    assert step["cumulative_stock_tests"]==9578+oldfold["cumulative_stock_tests"]==298348
    assert new["retired"]==oldfold["retired"]+t["retired"] and len(new["retired"])==34
    assert tuple(map(tuple,new["retired"][-2:]))==((97,1),(97,17))
    assert (t["before"],t["after"],x["initially_open"],x["open_after"])==(6,4,4,2)
    assert [tuple(w["key"]) for w in x["windows"]]==four[:2]
    assert all(w["status"]=="signed_key_excluded" and not w["unresolved"] for w in x["windows"])
    print("fixed ordered frontier 6->4->2",four[2:],sha(canon(four[2:])))


def depth17(native,E,u,depth):
    g,H,N,A,L,U=native
    q,rem=divmod(N,E)
    assert rem==0 and N%289==0 and N%4913
    T=(g*q*pow(u,-1,4913)-13*H*E*u)%4913
    low,high=(L-T*T)%4913,(U-T*T)%4913
    if depth==1:
        assert E%17==T%17==0 and E%289 and high%289==0
        norm=(g*(q//17)*pow(u,-1,17)-13*H*(E//17)*u)%17
        assert q%17==0 and (T//17)%17==norm
        assert high//289==(U//289-norm*norm)%17
        return (low%17,high//289),(low,high)
    assert depth==0 and E%17
    return (low%17,high%17),(low,high)


def signed_class(E,root,r,geo):
    u3=root*pow(E,-1,M3)%M3
    u32=pow(E,-1,32)
    return geo["crt"](geo["crt"](r,323,u32,32),10336,u3,M3)


def geometry(w,x,pj,a17,route,geo):
    E=w["E"]
    s,sign=w["key"]
    a,z=x["original_height"]
    lo,hi=-(-a//E),z//E
    root=pj["root"][str(sign)]*(1+3**18)%M3
    assert sign==1 and root==390121420 and w["e_phase"]==[1,root] and [lo,hi]==w["u_inclusive"]
    floor=x["residual_floor"]
    assert E<a and z<E*floor**3
    orders=geo["ORDERS"]
    first=geo["first"]
    pmin={p:first(floor,1,b) for p,b in orders.items()}
    h30,h31,h33=geo["stock_bounds"]()
    u3=root*pow(E,-1,M3)%M3
    u32=pow(E,-1,32)

    def covered(block,partner,k,r):
        if block==30:
            return k<=h30
        if block==31:
            return partner!=31 and (u3%9,u32)==(5,17) and k<=h31
        return block==33 and (partner is None or orders[partner]%17==0) and k<=h33.get(r%17,0)

    def span(v,m):
        assert v<=m and (m-v)%STEP==0
        return dict(first=v,last=m,count=(m-v)//STEP+1)

    rows={}
    for r in range(323):
        if r%17 not in a17 or s*r%19 not in route[19]:
            continue
        u=signed_class(E,root,r,geo)
        last=hi-(hi-u)%STEP
        choices={}
        for edge in [(b,) for b in orders]+list(combinations_with_replacement(orders,2)):
            joint=gcd(*(orders[b] for b in edge))
            if u%joint!=1:
                continue
            assert STEP%joint==0
            begin=first(max(lo,prod(pmin[b] for b in edge)),u,STEP)
            if begin>last:
                continue
            for oriented in {edge,edge[::-1]}:
                if len(oriented)==1:
                    b,=oriented
                    claims=[(b,None,hi)]
                else:
                    b,c=oriented
                    claims=[(b,c,min(isqrt(hi),hi//pmin[c])),(c,b,hi//pmin[b])]
                cover=sorted({b for b,c,k in claims if covered(b,c,k,r)})
                choices[oriented]=(span(begin,last),cover)
        if choices:
            rows[r]=choices
    return rows


def native_prefix(band,route,s,tabs,steps,end,geo):
    start=band["live"]["first"]
    wheel=(11,23,31,37,41)
    remaining=sorted(set(route)-{7,13,17,19,*wheel})
    m,roots=1,[0]
    for p in wheel:
        allowed=[(v*pow(s,-1,p)-start)*pow(STEP,-1,p)%p for v in route[p]]
        roots=[geo["crt"](a,m,b,p) for a in roots for b in allowed]
        m*=p
    assert len(roots)==len(set(roots))
    counts=[0]*(2+len(steps))
    ids=[]
    for a in roots:
        for i in range(a,end,m):
            u=start+STEP*i
            if any(s*u%p not in route[p] for p in remaining):
                continue
            counts[0]+=1
            if any(s*u%p not in route[p] for p in (7,13)):
                continue
            counts[1]+=1
            for j,p in enumerate(steps,2):
                if u%p not in tabs[p]:
                    break
                counts[j]+=1
            else:
                ids.append(i)
    return counts,sorted(ids)


def span_check(w,band,i):
    assert 0<=i<band["live"]["count"]
    u=band["live"]["first"]+STEP*i
    e=w["E"]*u
    assert u<=band["live"]["last"] and w["u_inclusive"][0]<=u<=w["u_inclusive"][1]
    assert (e%32,e%M3)==tuple(w["e_phase"]) and u%323==band["r"]
    return u,e


def check_band_stock(w,x,rows,stocks,N,geo):
    observed={b["r"]:b for b in w["live_bands"]+w["inherited_bands"]}
    assert set(observed)==set(rows) and len(observed)==len(w["live_bands"])+len(w["inherited_bands"])
    live_by=defaultdict(lambda:[0,0,0,1])
    inherited_count=inherited_volume=full=0
    active_blocks=set()
    covered_blocks=set()
    prior=set()
    all_live_edges=set()
    E=w["E"]
    steps=x["policy"]["translated_unit_gates"]
    totals=Counter()
    for r,choices in rows.items():
        b=observed[r]
        got={tuple(o["edge"]):(o["span"],o["prior_cover"]) for o in b["orientations"]}
        assert choices==got and len(got)==len(b["orientations"])
        a=min(v["first"] for v,_ in choices.values())
        z=max(v["last"] for v,_ in choices.values())
        span=dict(first=a,last=z,count=(z-a)//STEP+1)
        assert span==b["original"]
        full+=span["count"]
        for edge,(_,cover) in choices.items():
            prior.update(cover)
            if cover:
                covered_blocks.update(edge)
            else:
                active_blocks.update(edge)
        active={edge for edge,(_,cover) in choices.items() if not cover}
        for u in (a,z):
            assert w["u_inclusive"][0]<=u<=w["u_inclusive"][1]
            assert [E*u%32,E*u%M3]==w["e_phase"] and u%323==r
        if not active:
            assert b in w["inherited_bands"] and b["prior_covered_prefix"]==span and "live" not in b
            inherited_count+=1
            inherited_volume+=span["count"]
            continue
        assert b in w["live_bands"] and b["live"]==span and b["prior_covered_prefix"] is None
        all_live_edges.update(tuple(sorted(edge)) for edge in active)
        allowed_covers=(c for n in range(1,len(stocks)+1) for c in combinations(sorted(stocks),n)
                        if all(set(edge)&set(c) for edge in active))
        cover=min(allowed_covers,key=lambda c:(sum(stocks[p].bit_length() for p in c),c))
        assert list(cover)==b["cover"]["blocks"]
        for j,p in enumerate(steps,2):
            raw=b["residue_histograms"][str(p)]
            hist=dict(raw)
            assert len(raw)==len(hist) and all(0<=u<p and count>0 for u,count in hist.items())
            passed=sum(hist.get(u,0) for u in w["unit_gates"][str(p)])
            assert (sum(hist.values()),passed)==tuple(b["counts"][j-1:j+1])
        M=prod(stocks[p] for p in cover)
        value=int(b["product_residue_hex"],16)
        assert 0<=value<M and gcd(value,M)==b["product_gcd"]==1 and not b["stock_nonunits"]
        agg=live_by[cover]
        agg[0]+=1
        agg[1]+=span["count"]
        agg[2]+=b["counts"][-1]
        agg[3]=agg[3]*value%M
        totals.update(dict(enumerate(b["counts"])))
    assert sorted(all_live_edges)==list(map(tuple,w["original_allocation_signature"]))
    assert w["counts"]==[totals[j] for j in range(len(totals))] and len(live_by)==1
    for row in w["groups"]:
        cover=tuple(row["blocks"])
        M=prod(stocks[b] for b in cover)
        a,n,c,h=live_by[cover]
        assert (a,n,c)==(row["bands"],row["addresses"],row["candidates"])
        assert h==int(row["product_residue_hex"],16) and gcd(h,M)==row["product_gcd"]==1
        assert geo["fold_digest"](M)==row["modulus_sha256"]
    cover,=live_by
    owned=active_blocks|covered_blocks|prior|set(cover)
    union=prod(stocks[b] for b in owned)
    q,rem=divmod(N,E)
    owner=next(o for o in x["stock_provenance"]["windows"] if o["key"]==w["key"])
    mod=prod(stocks[b] for b in cover)
    assert not rem and q%union==q%mod==0 and gcd(E,union)==1
    assert owner==dict(key=w["key"],current_cover_blocks=list(cover),
             live_allocation_blocks=sorted(active_blocks),prior_cover_blocks=sorted(prior),
             prior_covered_allocation_blocks=sorted(covered_blocks),union_sha256=geo["fold_digest"](union))
    live=full-inherited_volume
    assert full==live_by[cover][1]+inherited_volume
    print("exact full/live/inherited stock",w["key"],full,live,inherited_volume,
          "bands",len(w["live_bands"]),inherited_count,"group",cover,
          "actual owner blocks",sorted(owned),"gcd",1)
    return len(w["live_bands"]),inherited_count,live,inherited_volume,cover


def stock_control(x,by_key,stocks,geo):
    for name in ("cover_negative","multiblock_negative"):
        check=x[name]
        k=tuple(check["key"])
        edges={o for o,(_,prior) in by_key[k][check["r"]].items() if not prior}
        assert all(set(edge)&set(check["valid"]) for edge in edges)
        for entry in check["tests"]:
            mutant=set(entry["mutant"])
            delete=entry["deleted"]
            missing=sorted(o for o in edges if not mutant&set(o))
            assert missing==list(map(tuple,entry["missing"])) and missing
            assert check["omitted_stock_sha256"][str(delete)]==geo["fold_digest"](stocks[delete])
            print("actual stock deletion",k,check["r"],delete,sorted(mutant),"loses",missing)
        if name=="cover_negative":
            assert k==(17,1) and check["tests"][0]["mutant"]==[29] and (31,) in missing
            assert gcd(stocks[31],stocks[29])==1
            assert check["substitute_stock_sha256"]==geo["fold_digest"](stocks[29])
        else:
            assert k==(193,1) and [t["missing"] for t in check["tests"]]==[[[29,33]],[[32,30]]]


def main():
    path=ROOT/"A303656_Wave428.py"
    assert sha256(path.read_bytes()).hexdigest()=="4b6dc8f6d5c5004a6490d73914f0f5e7e4e2a108244536b5eda96497f83dd8fb"
    old=run_path(str(path))
    geo=old["load_audit"]()
    x=transport(geo)
    scope=loads(geo["pinned"](ROOT/"D13_j9_scope_transfer"/"scope.json",
               "0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"))
    pj=loads(decompress(geo["pinned"](ROOT/"D13_j9_scope_transfer_work"/"projection.xz",
               "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144")))
    frontier(x,old,geo,scope,pj)
    hand=geo["fixture"]("handoff.json","06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65")
    route=dict(geo["fixture"]("signed-route.json","761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551")["gate_data"])
    native=geo["receiver"](scope)
    g,H,N,A,L,U=native
    assert geo["fold_digest"](N)==x["original_N_sha256"]==hand["original_N_sha256"]
    assert x["original_height"]==hand["e_inclusive"] and x["residual_floor"]==hand["prime_floor"]==296728550909
    assert x["phase"]==9 and x["stride"]==STEP and x["source_commit"]==x["policy"]["source_commit"]==PRIOR
    assert x["native_source_sha256"]==geo["sha"]((DRAFT/"census.cpp").read_bytes())
    assert (L%17,U%4913,N%289)==(9,289,0) and N%4913
    E=[w["E"] for w in x["windows"]]
    primes=OLD+[227]
    assert x["policy"]["translated_unit_gates"]==primes and not x["policy"].get("nonunit_gates")
    trials=[]
    for p in range(83,258,2):
        if p in route or p in OLD or geo["prime_divisors"](p)!=[p] or gcd(p,prod(E)*STEP)!=1:
            continue
        allowed=old["accepted"](old["native_table"](native,1,p),p)
        trials.append((Fraction(len(allowed),p),p))
    assert min(trials)==(Fraction(48,227),227)
    true227=old["native_table"](native,1,227)
    e227=old["accepted"](true227,227)
    assert sorted(e227)==x["gate_budget"]["allowed_e"] and len(e227)==48
    assert tuple(c%227 for c in (g*N,13*H,L,U))==(110,39,161,150)
    assert x["gate_budget"]["receiver_constants"]==[110,39,161,150] and x["gate_budget"]["prime"]==227
    print("native mod227 retained",len(e227),"of 226 units, density score",min(trials),
          "tested prime choices",len(trials),"native constants",(110,39,161,150))

    stocks={i:int(h,16) for i,h in geo["fixture"]("stocks.json",
             "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa")}
    for b,M in stocks.items():
        assert gcd(M,prod(w for p,w in stocks.items() if p!=b))==1
        if str(b) not in x["stock_provenance"]["blocks"]:
            continue
        o=geo["ORDERS"][b]
        assert pow(3,o,M)==1 and all(gcd(pow(3,o//p,M)-1,M)==1 for p in geo["prime_divisors"](o))
        proof=x["stock_provenance"]["blocks"][str(b)]
        assert proof==dict(order=o,bits=M.bit_length(),modulus_sha256=geo["fold_digest"](M),
                           first_floor_in_order_class=geo["first"](x["residual_floor"],1,o))
    signed=[]
    wrong_signed=[]
    by_key={}
    stage_counts=[]
    common={k:x[k] for k in ("source_commit","phase","original_height","original_N_sha256","stride")}
    common.update(collective_receipt_sha256=RECEIPT,input_ledger_sha256=x["ledger_fold"]["new_keys_sha256"])
    for depth,w in enumerate(x["windows"]):
        key=tuple(w["key"])
        s,sign=key
        E=w["E"]
        assert key==KEYS[depth] and E==hand["denominator"]*s and N%E==0
        assert E%97 and E%227 and E%17**depth==0 and E%17**(depth+1) and w["depth17"]==depth
        t17={u:depth17(native,E,u,depth)[0] for u in range(1,17)}
        a17=old["accepted"](t17,17)
        assert sorted(a17)==w["allowed17"]
        cert=dict(key=w["key"],E=E,v17_E=depth,v17_N=2,allowed_u=sorted(a17))
        tabs={p:old["accepted"](old["native_table"](native,E,p),p) for p in primes}
        assert {str(p):sorted(a) for p,a in tabs.items()}==w["unit_gates"]
        assert {E*u%227 for u in tabs[227]}==e227
        rows=geometry(w,x,pj,a17,route,geo)
        by_key[key]=rows
        shape=check_band_stock(w,x,rows,stocks,N,geo)
        assert shape==[(112,0,142233226816912,0,(29,30)),
                       (19,4,273933425807570,57670194906857,(31,))][depth]

        ctl=next(c for c in x["python_controls"] if c["E"]==E)
        band=next(b for b in w["live_bands"] if b["r"]==ctl["r"])
        assert ctl["count"]==50_000_000
        counts,ids=native_prefix(band,route,s,tabs,OLD,ctl["count"],geo)
        assert counts==ctl["counts"] and geo["sha"](geo["canon"](ids))==ctl["index_sha256"]
        print("fresh native prefix",w["key"],band["r"],ctl["count"],counts)

        def pass_before(u):
            return (u%17 in a17 and all(s*u%p in a for p,a in route.items() if p!=17)
                    and all(u%p in tabs[p] for p in OLD))

        checked=wrong_total=0
        for b in w["live_bands"]:
            for small in b["direct_controls"]:
                lo,hi=small["indices"]
                assert 0<=lo<=hi<=b["live"]["count"]
                a=b["live"]["first"]
                actual=[i for i in range(lo,hi) if pass_before(a+STEP*i)]
                assert actual==small["passing"]
                checked+=hi-lo
            wrong_total+=sum(n for r,n in b["residue_histograms"]["227"] if r in e227)
        expected=(12807,2851) if depth==0 else (24650,5188)
        assert tuple(w["counts"][-2:])==expected and w["stock_tests"]==expected[1]
        assert wrong_total==(2734 if depth==0 else 5112) and wrong_total!=expected[1]
        stage_counts.append(expected)
        print("histogram/native checks",key,expected,"untranslated 227",wrong_total,"old gate sample",checked)

        if depth==0:
            negative=x["gate_budget"]["native_negative"]
            assert negative["key"]==w["key"]
            b=next(b for b in w["live_bands"] if b["r"]==negative["r"])
            u,e=span_check(w,b,negative["index"])
            assert u==negative["u"] and e==negative["e"] and N%e==negative["N_mod_e"]!=0
            assert pass_before(u)
            assert true227[e%227]==(174,163) and list(true227[e%227])==negative["radicands"]
            assert not all(old["square"](z,227) for z in true227[e%227]) and u%227 not in tabs[227]
            print("native mod227 reject",b["r"],negative["index"],"u/e classes",(u%227,e%227),
                  "squares",tuple(old["square"](z,227) for z in true227[e%227]))
        else:
            u=3
            correct,unscaled=depth17(native,E,u,depth)
            assert correct==(9,14) and tuple(r%17 for r in unscaled)==(9,0)
            assert u not in a17
            cert.update(negative=dict(u_mod17=u,correct_scaled_radicals=list(correct),
                                     wrong_unscaled_radicals=[9,0]))
            all17=geometry(w,x,pj,set(range(1,17)),route,geo)
            r=min(r for r in all17 if r%17==3)
            u0=min(v["first"] for v,_ in all17[r].values())
            e=E*u0
            assert u0%17==3 and x["original_height"][0]<=e<=x["original_height"][1]
            assert [e%32,e%M3]==w["e_phase"] and s*u0%19 in route[19]
            assert depth17(native,E,u0,depth)[0]==(9,14)
            print("native signed depth-one control",r,u0,"unscaled mod4913",
                  depth17(native,E,u0,depth)[1],"correct",correct,"wrong",(9,0))
        assert cert==x["mod17_control"][depth]
        digest=geo["sha"](geo["canon"](dict(common,window=w)))
        signed.append(dict(key=w["key"],sha256=digest))
        # This section of the sealed projection takes parsed string keys,
        # unlike the collective serialization of typed sieve maps.
        numeric=dict(w,unit_gates={int(p):rs for p,rs in w["unit_gates"].items()})
        mutant=geo["sha"](geo["canon"](dict(common,window=numeric)))
        assert mutant!=digest
        wrong_signed.append(mutant)
    assert sum(a for a,b in stage_counts)==x["gate_budget"]["baseline"]==37457
    assert sum(b for a,b in stage_counts)==x["gate_budget"]["candidates"]==x["stock_tests"]==8039<30000
    assert geo["canon"](dict(collective_receipt_sha256=RECEIPT,projections=signed))==(DRAFT/"projection_digests.json").read_bytes()
    store_counts=(sum(a for a,b in stage_counts),sum(b for a,b in stage_counts))
    stock_control(x,by_key,stocks,geo)
    print("both complete signed projections",signed,"admission",store_counts)
    print("wrong numeric-order projection digests",wrong_signed)


if __name__=="__main__":
    main()
