#!/usr/bin/env python3
"""Exact independent #3175 audit. Recompute only the published shallow product."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations_with_replacement, product
from json import dumps, loads
from lzma import decompress
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys

KEY = (1268081,17)
W = 279072
BASIS = 10336
TILE = 65536
ORDERS = {29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
PINS = {
    "projection.xz":"c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144",
    "stocks.json":"4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "order-caps.zip":"0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957",
    "handoff.json":"06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
    "signed-bounds.json":"3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec",
    "block30-fold.json":"0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6",
    "block30-tail.json":"b445731e5bd79544d4c43b74311eac8edf7ae0e3e932329fd9bbfc8d7f5c8e0b",
    "block33-scope.json":"461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
    "block33-fold.json":"a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37",
}


def read(path,pin):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==pin, path
    return raw


def canonical(obj):
    return (dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode()


def encode(a,m,b,n):
    assert gcd(m,n)==1
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)


def ceil(a,b):
    return -(-a//b)


def first(a,r,m):
    return a+(r-a)%m


def last(a,r,m):
    return a-(a-r)%m


def pcount(lo,hi,step):
    return max(0,1+(hi-lo)//step)


def gates(e,native,p):
    g,H,N,A,sigma=native
    squares={a*a%p for a in range(p)}
    out=set()
    for u in range(1,p):
        if e%p:
            t=(g*N*pow(e*u,-1,p)-13*H*e*u)%p
            values=((sigma-t*t)%p,(sigma+52*A-t*t)%p)
        else:
            assert p==17 and e%p**2 and N%p**2==0 and (sigma+52*A)%p**2==0
            z=e//p*u
            t=(g*(N//p**2)*pow(z,-1,p)-13*H*z)%p
            values=(sigma%p,((sigma+52*A)//p**2-t*t)%p)
        if all(v in squares for v in values):
            out.add(u)
    return out


def phase_context(key,j,F,EL,EU,roots,native):
    s,phi=key
    e=F*s
    Q=3**(2*j+1)
    g,H,N,A,sigma=native
    rho=roots[str(phi)]
    assert N%e==0 and g%Q==0 and (sigma-(13*H*rho)**2)%Q==0
    u3=rho*(1+3**(2*j))*pow(e,-1,Q)%Q
    u32=phi*pow(e,-1,32)%32
    return e,Q,u3,u32,ceil(EL,e),EU//e


def band(r,ctx,rules):
    e,Q,u3,u32,L,U=ctx
    base=encode(u32,32,r,323)
    res=encode(base,BASIS,u3,Q)
    D=BASIS*Q
    labels=[(blocks,ceil(max(L,floor)-base,BASIS)) for blocks,m,floor in rules
            if res%m==1 and max(L,floor)<=U]
    lo,hi=first(L,res,D),last(U,res,D)
    return res,lo,hi,labels


def products_slots(res,u32,u3):
    # On this key the block 33 prime is 1 modulo 2*8208, so
    # the block 31 prime reads the product's 32 and 9 residues.
    x=encode(encode(1,323,u32,32),10336,u3%9,9)
    fits=[(a,b) for a in range(x,W,93024) for b in range(1,W,16416)
          if a*b%W==res%W]
    assert len(fits)==1 and all(gcd(t,W)==1 for t in fits[0])
    return fits[0]


def project(p,q,lo,hi,B):
    # Two genuine factors must satisfy these monotone smaller-slot bounds.
    p0,q0=first(B,p,W),first(B,q,W)
    qm=last(hi//p0,q,W)
    assert qm>=q0
    low=first(max(p0,ceil(lo,qm)),p,W)
    diff=(q-p-1)%W+1
    left,right=0,(hi//q0-p0)//W+1
    assert right>0
    while left<right:
        mid=(left+right)//2
        x=p0+mid*W
        if x*(x+diff)<=hi:
            left=mid+1
        else:
            right=mid
    upper=p0+(left-1)*W
    assert upper>=low
    return low,upper,q0,qm


def read_plan(j,F,B,EL,EU,proj,native,rules,cap30,covers,previous,expected):
    window=next(x for x in proj["windows"] if (x["s"],x["phase"])==KEY)
    ctx=phase_context(KEY,j,F,EL,EU,proj["root"],native)
    e,Q,u3,u32,L,U=ctx
    assert [L,U]==window["physical"] and [L,U]==expected["physical"]
    assert u32==1 and u3%27==(4 if j==1 else 22)
    states={row[0]:row for row in window["states"]}
    g,H,N,A,sigma=native
    found=[]
    records=defaultdict(list)
    live=[]
    expected_by_state={s["state"]:s for s in expected["states"]}
    residues=sorted(encode(a,17,b,19) for a,b in product(gates(e,native,17),gates(e,native,19)))
    total=0
    for r in residues:
        res,lo,hi,labels=band(r,ctx,rules)
        if not labels:
            continue
        row=states[r]
        assert labels==[(tuple(x),floor) for x,floor in row[3 if j==1 else 4][1]]
        assert [x for x,_ in labels]==[(30,31),(31,33)]
        assert L>=max(b for x,m,b in rules if x in ((30,31),(31,33)))
        count=pcount(lo,hi,BASIS*Q)
        assert lo<=hi and count==row[-1][j-1]==expected_by_state[r]["addresses"]
        assert all((e*z)%32==17 and (sigma-(13*H*e*z)**2)%Q==3**(2*j) for z in (lo,hi))
        total+=count
        found.append(r)

        # The order-30 lane covers either orientation at the whole closed cap.
        assert U//B<=cap30
        x,y=products_slots(res,u32,u3)
        assert x%93024!=56849
        if r%17 in covers:
            cover=covers[r%17]
            assert y==cover["residue"] and W==cover["step"]
            assert cover["first"]==first(B,y,W) and U//B<=cover["last"]
            continue
        for owner,partner,p,q in ((31,33,x,y),(33,31,y,x)):
            low,upper,q0,qm=project(p,q,lo,hi,B)
            records[owner,p].append(dict(state=r,owners=[owner,partner],p_residue=p,
                q_residue=q,step=W,p_first=low,p_last=upper,q_first=q0,q_last=qm,
                band_first=lo,band_last=hi))
            live.append([r,[owner,partner]])
    assert found==sorted(states)
    assert total==window["counts"][j-1]==expected["projected"]
    saved=next(w for w in previous["phases"][j-1]["windows"] if tuple(w["key"])==KEY)
    assert len(live)==saved["open_orientation_count"]==8
    assert sha256(canonical(live)).hexdigest()==saved["open_orientation_sha256"]
    rebuilt=[]
    for (owner,residue),parts in sorted(records.items()):
        parts.sort(key=lambda r:(r["p_first"],r["p_last"],r["state"]))
        lo,hi=parts[0]["p_first"],parts[0]["p_last"]
        for row in parts[1:]:
            assert row["p_first"]<=hi+W
            hi=max(hi,row["p_last"])
        rebuilt.append(dict(id=len(rebuilt),owner=owner,residue=residue,step=W,
            first=lo,last=hi,terms=pcount(lo,hi,W),partner_classes=parts))
    assert rebuilt==expected["lanes"] and not expected["singletons"]
    return rebuilt


def verify_old(old,stock,rebuilt):
    assert old["key"]==list(KEY) and old["phase"]==8 and old["tag"]==1694572635
    assert old["fold"]==dict(excluded=True,gaps=[],original_divisors=0,terms=633639,tiles=10)
    assert rebuilt==old["plan"]["lanes"] and len(old["tiles"])==10
    for lane,summary in zip(rebuilt,old["lane_summaries"],strict=True):
        m=stock[lane["owner"]]
        assert (summary["lane"],summary["owner"],summary["whole_gcd"])==(lane["id"],lane["owner"],"1")
        traces=[]
        aggregate=1
        stop=0
        for row in (r for r in old["tiles"] if r["lane"]==lane["id"]):
            a,b=row["span"]
            assert a==stop and b==min(a+TILE,lane["terms"]) and not row["hits"]
            assert row["gcd"]=="1" and row["first"]==lane["first"]+W*a
            assert row["last"]==lane["first"]+W*(b-1)
            v=int(row["product"],16)
            assert 0<v<m and gcd(v,m)==1
            aggregate=aggregate*v%m
            traces.append(f'{a} {b} {row["first"]} {row["last"]} {row["product"]} 1\n')
            stop=b
        assert stop==lane["terms"] and format(aggregate,"x")==summary["product_hex"]
        assert sha256("".join(traces).encode()).hexdigest()==summary["stream_sha256"]


def coverage(lanes,old):
    gaps=[]
    for lane in lanes:
        lo,hi=lane["first"],lane["last"]
        matching=[(i["first"],i["last"]) for i in old if i["owner"]==lane["owner"]
                  and lane["step"]%i["step"]==0 and (lo-i["first"])%i["step"]==0]
        cursor=lo
        for a,b in sorted(matching):
            start=first(max(a,lo),lo,lane["step"])
            end=last(min(b,hi),lo,lane["step"])
            if start>end:
                continue
            if cursor<start:
                gaps.append((lane["id"],(cursor-lo)//W,(start-lo)//W))
            cursor=max(cursor,end+W)
        if cursor<=hi:
            gaps.append((lane["id"],(cursor-lo)//W,lane["terms"]))
    return gaps


def new_product(shallow,mod,receipt):
    lane=shallow[0]
    assert (lane["owner"],lane["residue"],lane["first"],lane["last"],lane["terms"])==(
        31,217057,296728823425,332094501697,126727)
    pieces=receipt["new_products"]["tiles"]
    assert [t["span"] for t in pieces]==[[0,65536],[65536,126727]]
    for t in pieces:
        a,b=t["span"]
        lo,hi=lane["first"]+W*a,lane["first"]+W*(b-1)
        check=1
        for factor in range(hi,lo-1,-W):
            check=check*factor%mod
        assert (t["first"],t["last"],t["parity"])==(lo,hi,[(b-a+1)//2,(b-a)//2])
        assert not t["hits"] and t["gcd_hex"]=="1" and gcd(check,mod)==1
        assert format(check,"x")==t["product_hex"]
    assert sum(x["terms"] for x in shallow)==633638
    assert receipt["whole"]==dict(covered=633638,excluded=True,gaps=[])
    assert receipt["omission"]==dict(covered=506911+65536,excluded=None,gaps=[[0,65536,126727]])


def interval_receipts(rows,total):
    cursor=0
    seen=set()
    for row in rows:
        lo,hi=row["indices"]
        assert lo==cursor<hi and row["receipt_sha256"] not in seen
        cursor=hi
        seen.add(row["receipt_sha256"])
    assert cursor==total
    return seen


def main(data_dir,cap_dir,old_dir,prior_dir,helper):
    raw={name:read(data_dir/name,pin) for name,pin in PINS.items()}
    receipt=loads(read(cap_dir/"receipt.json","f2091173817da7c8ba31869e1f64e7d42d0eb1f3d6e26a2d3f86f6c07e028e55"))
    old=loads(read(old_dir/"receipt.json","d80f1e0a7f5d20868e61d3bfeaf472954b43e11279bf40ce0c387d32814efa01"))
    previous=loads(read(prior_dir/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    read(helper,"18ccaa8f96f42b31b108f68acd2bf381c6b10186c87075d2c476f2b966674385")
    independent=run_path(str(helper))
    native=independent["native"](raw["order-caps.zip"])
    proj=loads(decompress(raw["projection.xz"]))
    h=loads(raw["handoff.json"])
    F,B=h["denominator"],h["prime_floor"]
    EL,EU=h["e_inclusive"]
    E=F*KEY[0]
    assert E<EL and F*B**3>EU and [ceil(EL,E),EU//E]==[
        107964961121602426437934,110286894176241028509375]
    settings=loads(raw["signed-bounds.json"])
    covers={r["x_mod17"]:r for r in loads(raw["block33-scope.json"])["lanes"]}
    stock={i:int(h,16) for i,h in loads(raw["stocks.json"])}
    universe=prod(stock.values())
    g,H,N,A,sigma=native
    assert N%(E*universe)==0 and gcd(E,universe)==1
    assert 0<g*N-13*H*EU*EU and (g*N-13*H*EL*EL)**2<sigma*EL*EL
    for i,m in stock.items():
        order=ORDERS[i]
        assert gcd(m,universe//m)==1 and pow(3,order,m)==1
        assert all(gcd(pow(3,order//p,m)-1,m)==1 for p in independent["prime_factors"](order))
    fold30,tail30,fold33=(loads(raw[n]) for n in ("block30-fold.json","block30-tail.json","block33-fold.json"))
    lane30=settings["factor_intervals"]["30"]
    total30=lane30["count"]
    assert lane30["first"]==first(B,1,5472) and lane30["step"]==5472
    assert lane30["last"]==lane30["first"]+5472*(total30-1)
    assert fold30["covered_count"]==total30 and fold30["coverage"]==[[0,total30]]
    assert fold30["whole_branch_gcd"]==1 and not fold30["gaps"]
    interval_receipts(fold30["interval_receipts"],total30)
    assert fold30["interval_receipts"][-1]["receipt_sha256"]==PINS["block30-tail.json"]
    assert tail30["indices"][-1]==total30 and tail30["last"]==lane30["last"]
    assert gcd(int(tail30["primary"]["product_hex"],16),stock[30])==1
    assert gcd(int(fold33["covered_product_hex"],16),stock[33])==1
    assert fold33["whole_branch_gcd"]==1 and not fold33["remaining_addresses"]
    assert sum(lane["count"] for lane in covers.values())==fold33["covered_count"]
    all_pins=set()
    for residue,lane in covers.items():
        assert lane["first"]==first(B,lane["residue"],W) and lane["last"]==lane["first"]+W*(lane["count"]-1)
        assert (lane["residue"]%17,lane["residue"]%16416)==(residue,1)
        record=fold33["lanes"][str(residue)]
        assert record["coverage"]==[[0,lane["count"]]] and not record["gaps"]
        pins=interval_receipts(record["receipts"],lane["count"])
        assert not all_pins & pins
        all_pins.update(pins)
    assert len(all_pins)==160
    floors={i:first(B,1,order) for i,order in ORDERS.items()}
    rules=[((b,),ORDERS[b],floors[b]) for b in ORDERS]
    rules += [((b,c),gcd(ORDERS[b],ORDERS[c]),floors[b]*floors[c])
              for b,c in combinations_with_replacement(ORDERS,2)]
    result=[read_plan(j,F,B,EL,EU,proj,native,rules,settings["factor_intervals"]["30"]["last"],
                      covers,previous,expected)
            for j,expected in enumerate(receipt["phase_plans"],1)]
    verify_old(old,stock,result[7])
    assert [coverage(lanes,result[7]) for lanes in result]==[[(0,0,126727)]]+[[]]*7
    new_product(result[0],stock[31],receipt)
    sealed_new=[dict(owner=31,step=W,first=t["first"],last=t["last"])
                for t in receipt["new_products"]["tiles"]]
    assert coverage(result[0],result[7]+sealed_new[:1])==[(0,65536,126727)]
    assert coverage(result[0],result[7]+sealed_new)==[]
    assert coverage(result[0],result[7]+[dict(t,owner=33) for t in sealed_new])==[(0,0,126727)]

    # Exact adverse pair for the target. Recover q from the full signed band.
    shallow=result[0][0]
    context=phase_context(KEY,1,F,EL,EU,proj["root"],native)
    res,lo,hi,_=band(58,context,rules)
    D=BASIS*context[1]
    p=shallow["first"]
    q=first(max(p+1,ceil(lo,p)),res*pow(p,-1,D)%D,D)
    assert (p,q)==(296728823425,363850708321) and lo<=p*q<=hi
    assert p%W==217057 and p%27==4 and p%W!=result[7][0]["residue"]
    assert (q%W,(p*q)%27)==(262657,4)
    e=E*p*q
    assert native[2]%e==receipt["shallow_nondivisor"]["N_mod_e"]!=0

    # The one published out-of-key diagnostic, a single band only.
    states=[]
    for j in (1,2):
        ctx=phase_context((193,1),j,F,EL,EU,proj["root"],native)
        e0,Q,u3,u32,_,_=ctx
        assert 2 in gates(e0,native,17) and 2 in gates(e0,native,19)
        r,lo,hi,labels=band(2,ctx,rules)
        states.append((r%432,{s for s,_ in labels}))
        if j==1:
            x,y=296728621057,2390633939380897
            assert x%14688==y%16416==1 and lo<=x*y<=hi and (x*y-r)%(BASIS*Q)==0
            assert native[2]%(e0*x*y)==receipt["shallow_allocation_control"]["numeric_nondivisor"]["N_mod_e"]!=0
    assert [s[0] for s in states]==[1,289] and states[0][1]-states[1][1]=={(32,33)}
    assert not states[1][1]-states[0][1]
    ledger=old["ledger"]["by_phase"]
    after=[dict(row,covered=row["covered"]+(row["j"]<8),open=row["open"]-(row["j"]<8)) for row in ledger]
    assert [sum(x[k] for x in after) for k in ("covered","empty","open")]==[123,40,429]
    assert after==receipt["original_j1_through_j8"]["by_phase"]
    print("80 original phase/band records and 40 smaller-factor lanes independently rebuilt")
    print("j=1 inherited 506911, new 126727; j=2 through j=7 inherited 633639 each")
    print("Gap without the shallow unit: [0,126727); omitted final tile: [65536,126727)")
    print("Shallow actual control and 193 state 2:", (p,q), [s[0] for s in states])
    print("PASS: old units and both independently recomputed shallow units")


if __name__=="__main__":
    assert len(sys.argv)==6, "give native-inputs, #3175-dir, #3170-dir, #3158-dir, Wave435.py"
    main(*(Path(p) for p in sys.argv[1:]))
