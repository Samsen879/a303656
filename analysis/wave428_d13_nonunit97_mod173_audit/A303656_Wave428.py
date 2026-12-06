#!/usr/bin/env python3
"""Wave 428. 原 D13 固定 U、j=9 的 #3134 独立紧凑复验。

运行 python3 -I -B A303656_Wave428.py [已装配的工作区根目录]。
锁定 #3134 0f81c20d82e22a3968e5248894e7a52bc52e26e3 和其原始六文件
analysis/d13_j9_post3129_nonunit97，使用已经固定的公开本地材料。
Wave 426 只提供接收者、原带几何及旧账本解析，未运行旧库存。
这里重建两份新签名的 50,000,000 下标控制前缀、旧门/新增门读数、
所有新带直方图、块 31 产品折叠及完整前序转移。全 9,578 个候选
的独立逐候选 gcd 仍是发布版数值输入。两键各 21 个原活带，
分别由 23,042→4,793、23,068→4,785 计入块 31。四键仅是此历史
快照：(193,1)、(17,1)、(17,17)、(1,1)。
只读取文件。无网络或 GitHub 写入。
"""
from fractions import Fraction
from hashlib import sha1, sha256
from json import loads
from lzma import decompress
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from sys import argv

ROOT = Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parent
DRAFT = ROOT/"D13_j9_post3129_nonunit97"
HEAD = "0f81c20d82e22a3968e5248894e7a52bc52e26e3"
PARENT = "3ae033376562b42efa9d9826fa65db3a4591904d"
GRANDPARENT = "9cd9412d5d799cec6fc5c13763d3d837a3f1115e"
RECEIPT = "a5168a63c25a81e06c85a93084512eef09bfa18bcdb113909342366bee14d490"
BLOBS = {
    "README.md": "f9758a1f4af911b7ae1e6f318de3dd5b82be7e41",
    "SHA256SUMS": "af67db89a95c9e0a926b8a00f26e7fe27f2234d2",
    "projection_digests.json": "bafb5b5fb1c73c2c9dfdab171fa5605a156f3dda",
    "receipt.json": "450d2c2fe775b3f9aa36ddf5f1c988f48ed73046",
    "replay.py": "306aa0b29df7cfd8b38fe417a24c4df7bb2bef91",
    "verify_projections.py": "6d4fe31e972631438acece11d5228178140c7478"
}
OLD_ORDERS = [29,53,43,59,67,71,73,97,223]
STEP, M3 = 12013134522912, 3**19
KEYS = [(97,1),(97,17)]
CONTROL_CAP = 50000000


def load_audit():
    path=ROOT/"wave426-input"/"independent.py"
    assert sha256(path.read_bytes()).hexdigest()=="7e66e6b701f9485da9b2f56c180406ee34575ec637fc8d2b85342a3591dce293"
    return run_path(str(path))


def square(a,p):
    return pow(a%p,(p-1)//2,p) in (0,1)


def native_table(native,E,p):
    g,H,N,A,S,V=native
    Q,r=divmod(N,E)
    assert r==0
    c,h,g1,g2=g*Q%p,13*H*E%p,S%p,V%p
    table={}
    for u in range(1,p):
        t=(c*pow(u,-1,p)-h*u)%p
        pair=((g1-t*t)%p,(g2-t*t)%p)
        cleared=tuple((C*u*u-(c-h*u*u)**2)%p for C in (g1,g2))
        assert tuple(x*u*u%p for x in pair)==cleared
        assert all(square(x,p) for x in pair)==all(square(x,p) for x in cleared)
        table[u]=pair
    return table


def accepted(table,p):
    return {u for u,rads in table.items() if all(square(r,p) for r in rads)}


def span_check(w,b,i,u,receipt):
    e=w["E"]*u
    a,z,n=(b["live"][k] for k in ("first","last","count"))
    low,high=receipt["original_height"]
    assert 0<=i<n and u==a+STEP*i<=z and low<=e<=high
    assert [e%32,e%M3]==w["e_phase"] and u%323==b["r"]
    return e


def ancestral_ledger(receipt,geo,scope,projection):
    canon,pinned,sha=geo["canon"],geo["pinned"],geo["sha"]
    older=loads(pinned(ROOT/"D13_j9_post3117_stock"/"receipt.json",
             "d74a3e5ee9bb9f223443ed4cbd6378dfde85c309f85ddf341ead5618effb4cc0"))
    geo["ledger"](older,scope,projection)
    keys=[(289,1),(769,1),(97,1),(97,17),(193,1),(17,1),(17,17),(1,1)]
    path=ROOT/"D13_j9_post3124_stock"
    prior_raw=pinned(path/"receipt.json","ae5d2f5dbd222c2a7595348ef465e33584ec1e357b115f787624754c3aabb192")
    prior=loads(prior_raw)
    oldfold=prior["ledger_fold"]
    a,b=receipt["ledger_fold"]["steps"][-2:]
    assert receipt["ledger_fold"]["steps"][:-1]==oldfold["steps"]
    assert a==receipt["ledger_3124"] and b==receipt["ledger_3129"]
    assert (a["commit"],b["predecessor"],b["commit"])==(GRANDPARENT,GRANDPARENT,PARENT)
    assert (a["id"],b["id"],b["receipt_sha256"])==("3124","3129",sha(prior_raw))
    earlier,trans=a["transition"],b["transition"]
    assert oldfold["new_keys_sha256"]==earlier["new_keys_sha256"]==sha(canon(keys))==trans["old_keys_sha256"]
    assert earlier["retired"]==[w["key"] for w in older["windows"]] and earlier["prior_stock_tests"]==9400
    assert (prior["initially_open"],prior["open_after"],prior["stock_tests"])==(8,6,23398)
    assert trans["retired"]==[w["key"] for w in prior["windows"]]==[list(k) for k in keys[:2]]
    assert all(w["status"]=="signed_key_excluded" and w["unresolved"]==[]
               and all(x["product_gcd"]==1 and not x["stock_nonunits"] for x in w["live_bands"])
               for w in prior["windows"])
    assert trans["before"]==8 and trans["after"]==6
    assert trans["prior_stock_tests"]==23398 and b["cumulative_stock_tests"]==288770
    assert a["cumulative_stock_tests"]+prior["stock_tests"]==b["cumulative_stock_tests"]
    keep=keys[2:]
    assert sha(canon(keep))==trans["new_keys_sha256"]==receipt["ledger_fold"]["new_keys_sha256"]
    assert keep[:2]==KEYS and len(keep)==receipt["initially_open"] and len(keep[2:])==receipt["open_after"]==4
    print("historical ordered 8->6->4",keep[2:],sha(canon(keep[2:])))


def prefix(band,route,s,allowed,end,geo,legacy):
    # Rebuild the small control independently by one five-prime index wheel.
    start=band["live"]["first"]
    base={p for p in route if p not in (7,13,17,19)}
    wheel=(41,37,31,23,11)
    remainder=sorted(base-set(wheel))
    modulus,roots=1,[0]
    for p in wheel:
        rs=[(v*pow(s,-1,p)-start)*pow(STEP,-1,p)%p for v in route[p]]
        roots=[geo["crt"](a,modulus,b,p) for a in roots for b in rs]
        modulus*=p
    assert len(roots)==len(set(roots))
    survivors=[]
    prev97=[]
    counts=[0]*(2+len(OLD_ORDERS))
    for r in roots:
        for i in range(r,end,modulus):
            u=start+STEP*i
            if any(s*u%p not in route[p] for p in remainder):
                continue
            counts[0]+=1
            if any(s*u%p not in route[p] for p in (7,13)):
                continue
            counts[1]+=1
            for j,p in enumerate(OLD_ORDERS,2):
                if p==97:
                    prev97.append((i,u,u%97 in allowed[97],u%97 in legacy))
                if u%p not in allowed[p]:
                    break
                counts[j]+=1
            else:
                survivors.append(i)
    return counts,sorted(survivors),sorted(prev97)


def main():
    geo=load_audit()
    canon,pinned,sha=geo["canon"],geo["pinned"],geo["sha"]
    for name,blob in BLOBS.items():
        raw=(DRAFT/name).read_bytes()
        assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==blob,name
    x=loads(pinned(DRAFT/"receipt.json",RECEIPT))
    scope=loads(pinned(ROOT/"D13_j9_scope_transfer"/"scope.json",
         "0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"))
    pj=loads(decompress(pinned(ROOT/"D13_j9_scope_transfer_work"/"projection.xz",
         "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144")))
    ancestral_ledger(x,geo,scope,pj)
    native=geo["receiver"](scope)
    g,H,N,A,S,V=native
    hand=geo["fixture"]("handoff.json","06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65")
    E=97*hand["denominator"]
    floor=x["residual_floor"]
    assert x["original_height"]==hand["e_inclusive"] and floor==hand["prime_floor"]==296728550909
    assert len(x["windows"])==2 and [tuple(w["key"]) for w in x["windows"]]==KEYS
    assert geo["fold_digest"](N)==x["original_N_sha256"]==hand["original_N_sha256"]
    assert x["phase"]==9 and x["stride"]==STEP and x["source_commit"]==x["policy"]["source_commit"]==PARENT
    assert E<x["original_height"][0] and E*floor**3>x["original_height"][1]
    assert all(w["E"]==E for w in x["windows"]) and (N%97,N%97**2,E%97,E%97**2)==(0,3007,0,4171)
    Q,r=divmod(N,E)
    assert r==0 and E%17 and V==S+52*A
    assert tuple(a%97 for a in (g*Q,13*H*E,S,V))==(11,0,23,40)
    nz=native_table(native,E,97)
    a97=accepted(nz,97)
    wrong=native_table(native,1,97)
    legacy=accepted(wrong,97)
    assert len(a97)==20 and sorted(a97)==x["nonunit97"]["allowed_u"]
    assert (nz[2],wrong[2],2 in a97,2 in legacy)==((17,34),(1,18),False,True)
    print("native mod97 allowed",sorted(a97),"legacy",sorted(legacy))

    route=dict(geo["fixture"]("signed-route.json","761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551")["gate_data"])
    possible=[]
    for p in range(83,258,2):
        if p in route or p in OLD_ORDERS or geo["prime_divisors"](p)!=[p] or gcd(p,E*STEP)!=1:
            continue
        possible.append((Fraction(len(accepted(native_table(native,1,p),p)),p),p))
    assert min(possible)==(Fraction(36,173),173)
    assert tuple(t%173 for t in (g*N,13*H,S,V))==(70,158,113,61)
    table173=native_table(native,1,173)
    e173=accepted(table173,173)
    assert len(e173)==36 and sorted(e173)==x["gate_budget"]["allowed_e"]
    assert x["gate_budget"]["prime"]==173 and x["policy"]["translated_unit_gates"]==OLD_ORDERS+[173]
    assert x["policy"]["nonunit_gates"]==[97]
    a17=accepted(native_table(native,E,17),17)
    assert sorted(a17)==x["mod17_control"]["allowed17"] and x["mod17_control"]["depth"]==0
    allowed={p:accepted(native_table(native,E,p),p) for p in OLD_ORDERS+[173]}
    assert allowed[97]==a97 and {E*u%173 for u in allowed[173]}==e173
    print("native mod173 optimum among",len(possible),"ratio",min(possible),"allowed_e",sorted(e173))

    stocks={i:int(h,16) for i,h in geo["fixture"]("stocks.json",
             "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa")}
    for b,M in stocks.items():
        o=geo["ORDERS"][b]
        assert pow(3,o,M)==1 and all(gcd(pow(3,o//d,M)-1,M)==1 for d in geo["prime_divisors"](o))
        assert gcd(M,prod(v for i,v in stocks.items() if b!=i))==1
        block=x["stock_provenance"]["blocks"][str(b)]
        assert (block["order"],block["modulus_sha256"],block["first_floor_in_order_class"])==(
            o,geo["fold_digest"](M),geo["first"](floor,1,o))
    physical={}
    aliases={}
    all_counts=[]
    pos=[]
    common={k:x[k] for k in ("source_commit","phase","original_height","original_N_sha256",
                             "stride","engine_source_sha256")}
    common.update(collective_receipt_sha256=RECEIPT,input_ledger_sha256=x["ledger_fold"]["new_keys_sha256"])
    signed=[]
    for w in x["windows"]:
        key=tuple(w["key"])
        assert not w["inherited_bands"] and len(w["live_bands"])==21
        assert w["depth17"]==0 and sorted(a17)==w["allowed17"]
        assert {p:sorted(a) for p,a in allowed.items()}=={int(p):a for p,a in w["unit_gates"].items()}
        geom,used=geo["geometry"](w,x,pj["root"],a17,route,stocks)
        cover=[o for o,(_,old) in geom[1].items() if not old]
        if key==(97,1):
            missing=sorted(e for e in cover if 29 not in e)
            neg=x["cover_negative"]
            assert neg["key"]==[97,1] and neg["r"]==1 and neg["valid"]==[31] and (31,) in missing
            assert neg["tests"]==[dict(deleted=31,mutant=[29],missing=list(map(list,missing)))]
            assert neg["omitted_stock_sha256"]["31"]==geo["fold_digest"](stocks[31])
            assert neg["substitute_stock_sha256"]==geo["fold_digest"](stocks[29]) and gcd(stocks[29],stocks[31])==1
            print("real block29 replacement loses",missing)
        U=prod(stocks[i] for i in used)
        owner=next(z for z in x["stock_provenance"]["windows"] if z["key"]==w["key"])
        assert Q%U==0 and gcd(E,U)==1 and geo["fold_digest"](U)==owner["union_sha256"]
        assert owner["current_cover_blocks"]==[31]
        controls=x["native_census"]["python_controls"]
        b=w["live_bands"][0]
        u0=b["live"]["first"]
        k32=u0%32
        assert k32==key[1]
        a=next(c for c in controls if c["u_mod32"]==k32)
        assert a["count"]==CONTROL_CAP and a["r"]==b["r"] and a["E"]==E
        counts,indices,p97=prefix(b,route,97,allowed,CONTROL_CAP,geo,legacy)
        assert counts==a["counts"] and sha(canon(indices))==a["index_sha256"]
        print("fresh signed prefix",key,"r",b["r"],"start",u0,"count",CONTROL_CAP,"all counts",counts)
        # Two genuine signed addresses found by an independent extended
        # bounded probe. Recheck just the witnesses during standard replay.
        j={(97,1):153463138,(97,17):382546413}[key]
        witness_u=u0+STEP*j
        witness_e=span_check(w,b,j,witness_u,x)
        assert witness_u%17 in a17
        assert all(97*witness_u%p in rs for p,rs in route.items() if p!=17)
        assert all(witness_u%p in allowed[p] for p in OLD_ORDERS[:OLD_ORDERS.index(97)])
        assert witness_u%97==96 and 96 in a97 and 96 not in legacy and N%witness_e
        print("true-only native mod97",key,b["r"],j,96,nz[96],"wrong table",wrong[96])
        for i,u,correct,incorrect in p97:
            assert u%97!=0
            if correct:
                e=span_check(w,b,i,u,x)
                pos.append((key,b["r"],i,u%97,nz[u%97],N%e,incorrect))
        before=after=untranslated=checked=0
        for b in w["live_bands"]:
            a0=b["live"]["first"]
            indexkey=(E,a0)
            assert indexkey not in physical
            physical[indexkey]=key
            aliases.setdefault((E,b["r"]),[]).append(indexkey)
            for j,p in enumerate(OLD_ORDERS+[173],2):
                h0=b["residue_histograms"][str(p)]
                hist=dict(h0)
                assert len(hist)==len(h0) and all(0<=v<p and n>0 for v,n in hist.items())
                passing=sum(n for v,n in hist.items() if v in allowed[p])
                assert (sum(hist.values()),passing)==tuple(b["counts"][j-1:j+1])
                if p==173:
                    before+=sum(hist.values())
                    after+=passing
                    untranslated+=sum(n for v,n in hist.items() if v in e173)
            for c in b["direct_controls"]:
                lo,hi=c["indices"]
                actual=[]
                for i in range(lo,hi):
                    u=a0+STEP*i
                    if (u%17 in a17 and all(97*u%p in rs for p,rs in route.items() if p!=17)
                        and all(u%p in allowed[p] for p in OLD_ORDERS)):
                        actual.append(i)
                assert actual==c["passing"]
                checked+=hi-lo
        all_counts.append((before,after))
        assert (before,after)==tuple(w["counts"][-2:]) and w["stock_tests"]==after
        assert w["status"]=="signed_key_excluded" and not w["unresolved"]
        print("new rank",key,before,after,"untranslated",untranslated,"bounded direct addresses",checked)
        signed.append(dict(key=w["key"],sha256=sha(canon(dict(common,window=w)))))
    assert len(physical)==42 and len(aliases)==21 and all(len(v)==2 for v in aliases.values())
    assert all_counts==[(23042,4793),(23068,4785)] and x["gate_budget"]["baseline"]==46110
    assert sum(v for _,v in all_counts)==x["stock_tests"]==x["gate_budget"]["candidates"]==9578<30000
    assert pos
    print("actual positive mod97 in checked prefix",[(k,r,i,u,rad,old,rem!=0) for k,r,i,u,rad,rem,old in pos])

    for label,record in (("nonunit97",x["nonunit97"]["negative"]),("unit173",x["gate_budget"]["native_negative"])):
        w=next(w for w in x["windows"] if w["key"]==record["key"])
        b=next(b for b in w["live_bands"] if b["r"]==record["r"])
        i,u=record["index"],record["u"]
        e=span_check(w,b,i,u,x)
        assert e==record["e"] and N%e==record["N_mod_e"]!=0
        if label=="nonunit97":
            assert u%97==2 and list(nz[2])==record["exact_radicals"]
            assert list(wrong[2])==record["wrong_unit_radicals"]
        else:
            assert u%17 in a17 and all(97*u%p in rs for p,rs in route.items() if p!=17)
            assert all(u%p in allowed[p] for p in OLD_ORDERS)
            assert all(square(v,97) for v in nz[u%97])
            rad=table173[e%173]
            assert list(rad)==record["radicands"]==[112,60] and u%173 not in allowed[173]
            print("mod173 native rejection admits true mod97",u%97,nz[u%97],"false reading",wrong[u%97],
                  "at mod173",u%173,e%173,rad)
        print("literal signed control",label,record["key"],record["r"],i,"e",e)
    assert canon(dict(collective_receipt_sha256=RECEIPT,projections=signed))==(DRAFT/"projection_digests.json").read_bytes()
    print("both signatures",signed,"stock intake",9578,"cache aliases caught",len(aliases))


if __name__=="__main__":
    main()
