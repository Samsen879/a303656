#!/usr/bin/env python3
"""Owner-preserving unit-product transfer across the eight native D13 phases."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from json import dumps,loads
from math import gcd,prod
from pathlib import Path
from runpy import run_path
from subprocess import run

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BASE=ROOT/"D13_qp3_lower_phase_transfer"
OLD=ROOT/"D13_qp3_j8_one_key"
STREAM=ROOT/"D13_qp3_j8_55777_stream"
TILE=65536
KEY=(1268081,17)


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def digest(data):
    return sha256(data).hexdigest()


def canonical(data):
    return (dumps(data,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned(file,expected):
    data=file.read_bytes()
    need(digest(data)==expected,"wrong byte pin: "+str(file))
    return data


def module(file,expected):
    pinned(file,expected)
    return run_path(str(file))


def bands(G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old_lanes,native,key,j):
    g,H,N,_,sigma=native
    w=next(x for x in archive["windows"] if (x["s"],x["phase"])==key)
    saved=next(x for x in prior["phases"][j-1]["windows"] if tuple(x["key"])==key)
    E=F*key[0]
    L,U=w["physical"]
    Q=3**(2*j+1)
    D=10336*Q
    u3=archive["root"][str(key[1])]*(1+3**(2*j))*pow(E,-1,Q)%Q
    u32=key[1]*pow(E,-1,32)%32
    need([L,U]==[G["ceil"](EL,E),EU//E] and E<EL and F*B**3>EU and N%E==0 and g%Q==0,
         "wrong original parameters or physical endpoints")
    state_rows=[]
    live=[]
    pending=[]
    singleton=[]
    projected=0
    retired=Counter()
    all_rules=A["compatible_rules"](floors)
    for z,base,top,shallow,deep,alpha,gamma,counts in w["states"]:
        used=shallow if j==1 else deep
        u=base+10336*((u3-base)*pow(10336,-1,Q)%Q)
        need(u%32==u32 and u%323==z and top==(U-base)//10336 and
             (alpha+gamma*3**(2*j)-u//10336)%Q==0,
             "native phase root mismatch")
        labels=[]
        n=0
        for edge,m,floor in all_rules:
            first_ok=max(L,floor)
            cut=G["ceil"](first_ok-base,10336)
            if u%m!=1 or cut>top:
                continue
            labels.append([list(edge),cut])
            lo,hi=G["first"](first_ok,u,D),G["last"](U,u,D)
            if lo>hi:
                continue
            n=max(n,(hi-lo)//D+1)
            need(all(t*E%32==key[1] and (sigma-(13*H*E*t)**2)%Q==3**(2*j)
                     for t in (lo,hi)),"wrong original square phase")
            for role,hits in A["oriented_hits"](edge,U,u3%9,u32,z%17,floors,h30,h31,old_lanes).items():
                if hits:
                    retired["inherited"]+=1
                    continue
                dead,_=G["pair_status"](role,u3%9,u32,(u,D),B,lo,hi,h30,h31,old_lanes)
                if dead:
                    retired["prior_projection"]+=1
                    continue
                live.append([z,list(role)])
                if gcd(u,D)!=1:
                    retired["nonunit_product"]+=1
                    continue
                if len(role)==1:
                    singleton.append([z,role[0],lo,hi])
                    continue
                new=list(O["projection"](G,role,u,D,lo,hi,B,h30,h31,old_lanes))
                if not new:
                    retired["clipped"]+=1
                pending.extend(dict(state=z,**row) for row in new)
        need((used[1] if used else [])==labels and n==counts[j-1],
             "shallow/deep original allocation or count mismatch")
        state_rows.append(dict(state=z,residue=u%D,archived_allocations=labels,addresses=n))
        projected+=n
    need(projected==saved["projected"]==w["counts"][j-1] and
         len(live)==saved["open_orientation_count"] and
         digest(canonical(live))==saved["open_orientation_sha256"],
         "wrong archived live owner/orientation scope")
    lanes=[]
    for owner,r,W,fst,last,parts in O["union_lanes"](pending):
        lanes.append(dict(id=len(lanes),owner=owner,residue=r,step=W,first=fst,last=last,
                          terms=(last-fst)//W+1,partner_classes=parts))
    return dict(j=j,key=key,E=E,D=D,physical=[L,U],phase_mod27=u3%27,projected=projected,
                states=state_rows,old_live_orientations=live,singletons=singleton,retired=dict(retired),
                lanes=lanes,terms=sum(l["terms"] for l in lanes))


def retirements(old,stock):
    need(old["phase"]==8 and old["key"]==list(KEY) and old["tag"]==1694572635 and
         old["fold"]==dict(excluded=True,gaps=[],original_divisors=0,terms=633639,tiles=10),
         "wrong older complete receipt")
    out=[]
    for lane,s in zip(old["plan"]["lanes"],old["lane_summaries"],strict=True):
        owner,i=lane["owner"],lane["id"]
        need((s["owner"],s["lane"],s["whole_gcd"])==(owner,i,"1"),"old ownership or gcd changed")
        tiles=[t for t in old["tiles"] if t["lane"]==i]
        cursor=0
        product=1
        lines=[]
        for t in tiles:
            a,b=t["span"]
            need(a==cursor<b==min(a+TILE,lane["terms"]) and t["gcd"]=="1" and not t["hits"] and
                 t["first"]==lane["first"]+a*lane["step"] and
                 t["last"]==lane["first"]+(b-1)*lane["step"],"old tile coverage has a gap")
            v=int(t["product"],16)
            need(0<=v<stock[owner] and gcd(v,stock[owner])==1,"old numeric tile is nonunit")
            product=product*v%stock[owner]
            lines.append(f'{a} {b} {t["first"]} {t["last"]} {t["product"]} {t["gcd"]}\n')
            cursor=b
        need(cursor==lane["terms"] and format(product,"x")==s["product_hex"] and
             digest("".join(lines).encode("ascii"))==s["stream_sha256"],"old full-lane product mismatch")
        out.append(lane)
    return out


def subtract(lane,old_lanes):
    """Subtract sealed numeric intervals that contain the target progression."""
    a,m,N=lane["first"],lane["step"],lane["terms"]
    spans=[]
    for old in old_lanes:
        n=old["step"]
        if old["owner"]!=lane["owner"] or m%n or (a-old["first"])%n:
            continue
        left=max(0,-(-(old["first"]-a)//m))
        right=min(N,(old["last"]-a)//m+1)
        if left<right:
            spans.append((left,right,old["id"]))
    cuts=[]
    cur=0
    for left,right,i in sorted(spans):
        if cur<left:
            cuts.append([cur,left])
        cur=max(cur,right)
    if cur<N:
        cuts.append([cur,N])
    return dict(lane=lane["id"],matched=spans,gaps=cuts,
                terms_new=sum(r-l for l,r in cuts))


def first_partner(lane,p,D):
    for r in lane["partner_classes"]:
        if not r["p_first"]<=p<=r["p_last"]:
            continue
        lo=max(p+1,-(-r["band_first"]//p),r["q_first"])
        hi=min(r["q_last"],r["band_last"]//p)
        a=r["band_first"]*pow(p,-1,D)%D
        q=lo+(a-lo)%D
        if q<=hi:
            yield q,r


def adverse(plan,lane,p,native):
    _,_,N,_,_=native
    q,r=next(first_partner(lane,p,plan["D"]))
    u=p*q
    e=plan["E"]*u
    need(r["band_first"]<=u<=r["band_last"] and q%r["step"]==r["q_residue"] and
         N%e!=0,"invalid genuine signed nondivisor")
    return dict(state=r["state"],owners=r["owners"],p=p,q=q,u=u,e=e,N_mod_e=N%e)


def engine(binary,lane,stock,lo,hi):
    request=f'{stock:x} {lane["first"]} {lane["step"]} {lane["terms"]} {lo} {hi}\n'
    texts=[run([str(binary),mode],input=request,encoding="ascii",capture_output=True,
               timeout=20,check=True).stdout for mode in ("forward","retile")]
    need(texts[0]==texts[1],"independent product engines disagree")
    tiles=[]
    cursor=lo
    for line in texts[0].splitlines():
        a,b,p0,p1,value,common,*hits=line.split()
        a,b,p0,p1=map(int,(a,b,p0,p1))
        step=lane["step"]
        need(a==cursor<b==min(a+TILE,hi) and p0==lane["first"]+step*a and
             p1==lane["first"]+step*(b-1),"wrong real shortened tile")
        factors=range(p0,p1+1,step)
        independent=1
        for i in range(0,len(factors),128):
            independent=independent*prod(factors[i:i+128])%stock
        scalars=[p for p in factors if stock%p==0]
        need(int(value,16)==independent and int(common,16)==gcd(independent,stock) and
             list(map(int,hits))==scalars,"third, scalar product/ownership readback differs")
        tiles.append(dict(span=[a,b],first=p0,last=p1,parity=[(b-a+1)//2,(b-a)//2],
                          product_hex=value,gcd_hex=common,hits=scalars))
        cursor=b
    need(cursor==hi,"shortening lost true addresses")
    return dict(tiles=tiles,stream_sha256=digest(texts[0].encode("ascii")))


def test_mutation(plan,unit,tiles,expect):
    wanted=sum(x["terms"] for x in plan["lanes"])
    next_lo=0
    for t in tiles:
        a,b=t["span"]
        need(a==next_lo<b and t["gcd_hex"]=="1","new lane has a gap, duplicate or nonunit")
        next_lo=b
    remaining=expect-next_lo
    return dict(covered=unit+next_lo,gaps=[] if not remaining else [[0,next_lo,expect]],
                excluded=True if unit+next_lo==wanted else None)


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    p.add_argument("--engine",type=Path)
    p.add_argument("--compare",type=Path)
    a=p.parse_args()
    O=module(OLD/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(a.inputs/"scope-replay.py",G["SCOPE_SHA"])
    archive,F,B,EL,EU,floors,h30,h31,old_lanes=A["authenticate"](a.inputs)
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    native_values=module(a.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")["receiver"](a.inputs,A)
    need(native_values[-1]==[1694572635,337744603],"wrong original receiver")
    native=native_values[:-1]
    stock={i:int(h,16) for i,h in loads((a.inputs/"stocks.json").read_bytes())}
    old=loads(pinned(OLD/"receipt.json","d80f1e0a7f5d20868e61d3bfeaf472954b43e11279bf40ce0c387d32814efa01"))
    sealed=retirements(old,stock)
    def read(key,j):
        return bands(G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old_lanes,native,key,j)
    plans=[read(KEY,j) for j in range(1,9)]
    need(canonical(plans[-1]["lanes"])==canonical(sealed),"native j8 plan does not match old stream")
    E=F*KEY[0]
    mod=stock[31]*stock[33]
    need(gcd(E,mod)==1 and (native[2]//E)%mod==0,"bad original divisor ownership")
    summaries=[]
    for plan in plans:
        need(not plan["singletons"] and len(plan["lanes"])==5 and
             {tuple(o) for _,o in plan["old_live_orientations"]}=={(31,33),(33,31)},
             "new stock allocation cannot inherit")
        transfers=[subtract(l,sealed) for l in plan["lanes"]]
        plan["transfer"]=transfers
        needed=sum(x["terms_new"] for x in transfers)
        summaries.append(dict(j=plan["j"],projected=plan["projected"],terms=plan["terms"],
                              transfer_terms=plan["terms"]-needed,terms_new=needed))
    need([s["terms_new"] for s in summaries]==[126727,0,0,0,0,0,0,0],"unexpected transfer gaps")
    j1=plans[0]
    new=j1["lanes"][0]
    need((new["owner"],new["residue"],new["step"],new["terms"])==(31,217057,279072,126727)
         and j1["transfer"][0]["gaps"]==[[0,126727]],"wrong shallow stock class")
    control=adverse(j1,new,new["first"],native)
    need(not any(l["owner"]==31 and (control["p"]-l["first"])%l["step"]==0
                 and l["first"]<=control["p"]<=l["last"] for l in sealed)
         and control["u"]%27!=plans[1]["phase_mod27"],"missing native transfer countercontrol")
    # This unrelated native control checks the actual shallow allocation table.
    shallow,deep=read((193,1),1),read((193,1),2)
    q1=next(s for s in shallow["states"] if s["state"]==2)
    q2=next(s for s in deep["states"] if s["state"]==2)
    shallow_edges={tuple(c[0]) for c in q1["archived_allocations"]}
    deep_edges={tuple(c[0]) for c in q2["archived_allocations"]}
    need(shallow_edges-deep_edges=={(32,33)} and not deep_edges-shallow_edges,
         "shallow control lost its real allocation difference")
    ctl_lane=next(l for l in shallow["lanes"] if any(r["state"]==2 and r["owners"]==(32,33)
                   for r in l["partner_classes"]))
    labelled=[r for r in ctl_lane["partner_classes"] if r["state"]==2 and r["owners"]==(32,33)]
    extra=adverse(shallow,dict(ctl_lane,partner_classes=labelled),labelled[0]["p_first"],native)
    need(extra["u"]%27!=deep["phase_mod27"],"actual shallow-only pair also lies in deep class")
    data=dict(key=KEY,original_e_inclusive=[EL,EU],summary=summaries,phase_plans=plans,
              shallow_nondivisor=control,shallow_allocation_control=dict(j1=q1,j2=q2,
                 key=[193,1],numeric_nondivisor=extra))
    if a.engine:
        pinned(STREAM/"products.cpp","0e18e46b5dddaae64a8df78278bed8e81c49f9c79a51ccd4e9d47fb5d788a0af")
        evaluation=engine(a.engine.resolve(),new,stock[31],0,new["terms"])
        tiles=evaluation["tiles"]
        unit=summaries[0]["transfer_terms"]
        if any(t["gcd_hex"]!="1" for t in tiles):
            literal=module(STREAM/"replay.py","bf9c2e04fa5d7955ce9e89deece211092289d93ff6b7fd60543a5c4f6e0452af")["literal"]
            reached=[]
            for t in tiles:
                for p0 in t["hits"]:
                    for r in new["partner_classes"]:
                        if not r["p_first"]<=p0<=r["p_last"]:
                            continue
                        for q,_ in first_partner(dict(new,partner_classes=[r]),p0,j1["D"]):
                            # The helper gives the first q in this band. Complete the AP.
                            hi=min(r["q_last"],r["band_last"]//p0)
                            for v in range(q,hi+1,j1["D"]):
                                e=E*p0*v
                                if native[2]%e==0:
                                    reached.append(dict(owners=r["owners"],state=r["state"],p=p0,q=v,
                                                        literal=literal(e,native)))
            data.update(new_unit=False,new_products=evaluation,literal_divisors=reached,
                        excluded_phases=list(range(2,8)))
        else:
            whole=test_mutation(j1,unit,tiles,new["terms"])
            omitted=test_mutation(j1,unit,tiles[:-1],new["terms"])
            need(whole["excluded"] and omitted["excluded"] is None and
                 omitted["gaps"]==[[0,*tiles[-1]["span"]]] and
                 sum(tiles[-1]["parity"])<TILE,"omission did not reopen exact shortened tile")
            try:
                test_mutation(j1,unit,tiles+[tiles[-1]],new["terms"])
            except ValueError:
                pass
            else:
                raise ValueError("duplicate shortened tile accepted")
            rows=loads(canonical(old["ledger"]["by_phase"]))
            for row in rows[:7]:
                row["covered"]+=1
                row["open"]-=1
            totals={k:sum(row[k] for row in rows) for k in ("covered","empty","open")}
            data.update(new_unit=True,new_products=evaluation,whole=whole,omission=omitted,
                        duplicate_rejected=True,excluded_phases=list(range(1,8)),
                        original_j1_through_j8=dict(by_phase=rows,**totals))
    encoded=canonical(data)
    if a.compare:
        need(a.compare.read_bytes()==encoded,"cold receipt differs")
    print(encoded.decode("ascii"),end="")


if __name__=="__main__":
    main()
