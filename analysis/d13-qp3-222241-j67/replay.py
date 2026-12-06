#!/usr/bin/env python3
"""Shared rotated CRT wheels for the native (222241,1) j=6 and j=7 singleton keys."""
from argparse import ArgumentParser
from bisect import bisect_left
from hashlib import sha256
from json import dumps,loads
from math import gcd,prod
from pathlib import Path
from runpy import run_path
from subprocess import run

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BASE=ROOT/"D13_qp3_lower_phase_transfer"
TRANSFER=ROOT/"D13_qp3_1268081_phase_transfer"
J8=ROOT/"D13_qp3_j8_one_key"
J8S=ROOT/"D13_qp3_222241_j8_singleton"
STREAM=ROOT/"D13_qp3_j8_55777_stream"
PIN="ae3ea0c907d697d39cb731cfcfa0e4a9db849687ea1193c86b031d6777b7b805"
KEY=(222241,1)
PHASES=(6,7)
LEFT=(11,23,41,47,61,29)
RIGHT=(31,37,79,89,97)
LATE=(131,113,67,59,43,53,7,13)
STOCK_CAP=30000
EARLY_CAP=9000000


def need(ok,reason):
    if not ok:
        raise ValueError(reason)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned(path,expected):
    raw=path.read_bytes()
    need(digest(raw)==expected,"wrong source bytes: "+str(path))
    return raw


def module(path,pin):
    pinned(path,pin)
    return run_path(str(path))


def request(plan,allowed):
    D=plan["D"]
    lines=[]
    for wheel in (LEFT,RIGHT):
        lines.append(str(len(wheel)))
        for p in wheel:
            a=sorted(v*pow(D,-1,p)%p for v in allowed[p])
            lines.append(" ".join(map(str,(p,len(a),*a))))
    slices=plan["singletons"]
    lines.append(str(len(slices)))
    m,q=prod(LEFT),prod(RIGHT)
    for state,owner,lo,hi in slices:
        n=(hi-lo)//D+1
        need(owner==30 and (hi-lo)%D==0 and 0<n<=m*q,"wrong native singleton bounds")
        lines.append(" ".join(map(str,(state,n,lo*pow(D,-1,m)%m,lo*pow(D,-1,q)%q,len(LATE)))))
        for p in LATE:
            mask="".join("1" if (lo+D*x)%p in allowed[p] else "0" for x in range(p))
            lines.append(f"{p} {mask}")
    return "\n".join(lines)+"\n"


def engine(binary,arg,mode):
    results=[]
    for direction in ("forward","reverse"):
        p=run([str(binary),mode,direction],input=arg,text=True,capture_output=True,check=True,timeout=14)
        results.append(p.stdout)
    need(results[0]==results[1],"opposite exact CRT folds disagree")
    out=[]
    for line in results[0].splitlines():
        L,R=line.split("|")
        state,*counts=map(int,L.split())
        indexes=list(map(int,R.split()))
        need(len(counts)==len(LATE)+1 and indexes==sorted(set(indexes)) and
             (len(indexes)==counts[-1] if mode=="emit" else not indexes and not any(counts[1:])),
             "malformed exact CRT fold")
        out.append(dict(state=state,counts=counts,indexes=indexes))
    return out


def band_checks(plan,row,allowed):
    z,owner,lo,hi=next(x for x in plan["singletons"] if x[0]==row["state"])
    D=plan["D"]
    n=(hi-lo)//D+1
    idx=row["indexes"]
    need(all(0<=i<n for i in idx),"projected index outside the literal physical band")
    windows=[]
    spans=[(0,min(128,n)),(max(0,n-128),n)]
    if idx:
        spans.append((max(0,idx[0]-64),min(n,idx[0]+64)))
    def accept(i):
        u=lo+D*i
        return all(u%p in a for p,a in allowed.items())
    for a,b in spans:
        picked=[i for i in range(a,b) if accept(i)]
        need(picked==idx[bisect_left(idx,a):bisect_left(idx,b)],"direct native small interval disagrees")
        windows.append(dict(indices=[a,b],passing=picked))
    return dict(state=z,owner=owner,first=lo,last=hi,count=n,counts=row["counts"],
                index_sha256=digest(canonical(idx)),direct=windows)


def stock_test(plan,record,indices,stock,primitive,native,EL,EU,literal):
    a=record["first"]
    E,D,j=plan["E"],plan["D"],plan["j"]
    N=native[2]
    v,w=1,1
    hit=[]
    for i in indices:
        u=a+D*i
        e=E*u
        need(EL<=e<=EU and e%32==1 and (e-E*a)%3**(2*j+1)==0,
             "exact singleton left original sign or height")
        v=v*u%stock
        w=w*u%primitive
        if gcd(u,stock)!=1:
            h=dict(i=i,u=u,N_mod_e=N%e,owned_gcd=gcd(u,stock),stock_mod_u=stock%u)
            if N%e==0:
                h["literal"]=literal(e,native)
            hit.append(h)
    direct=1
    for k in range(0,len(indices),128):
        direct=direct*prod(a+D*i for i in indices[k:k+128])%stock
    g,h=gcd(v,stock),gcd(w,primitive)
    need(v==direct and (g==1)==(not hit) and h==g*gcd(w,651169),
         "scalar/grouped product or actual stock factor differs")
    return dict(state=record["state"],gcd=g,primitive_gcd=h,
                stock_product_hex=format(v,"x"),primitive_product_hex=format(w,"x"),nonunits=hit)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    parser.add_argument("--engine",type=Path,required=True)
    parser.add_argument("--verify-stock",action="store_true")
    parser.add_argument("--compare",type=Path)
    args=parser.parse_args()
    S=module(J8S/"replay.py","dbf36829e2ac0b1e86ac0858146f295fc382eb732d2850f86e3453cde9da5d5b")
    T=module(TRANSFER/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=module(J8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    N0=module(args.inputs/"singleton-replay.py",G["N_SHA"])
    V=module(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    previous=loads(pinned(J8S/"receipt.json",PIN))
    need(previous["key"]==list(KEY) and previous["j"]==8 and previous["excluded"] and
         not previous["unresolved_states"],"wrong preceding native singleton scope")
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    archive,F,B,EL,EU,floors,h30,h31,old_lanes=A["authenticate"](args.inputs)
    r=V["receiver"](args.inputs,A)
    native=r[:-1]
    N=native[2]
    need(r[-1]==[1694572635,337744603] and N==N0["original_N"]() and B>max(LEFT+RIGHT+LATE),
         "wrong native N/receiver or prime floor")
    stocks_text=dict(loads(pinned(args.inputs/"stocks.json",A["PINS"]["stocks.json"])))
    M=int(stocks_text[30],16)
    C=S["primitive_stock"](M)
    E=F*KEY[0]
    need(E==previous["E"] and gcd(E,M)==1 and (N//E)%M==N%E==0 and
         previous["stock_sha256"]==digest(stocks_text[30].encode("ascii")),
         "wrong actual owner or quotient")
    plans=[T["bands"](G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old_lanes,native,KEY,j)
           for j in range(1,9)]
    scope=[dict(j=p["j"],singletons=p["singletons"],pair_lanes=len(p["lanes"]),
                phase_mod27=p["phase_mod27"],plan_sha256=digest(canonical(p))) for p in plans]
    need(loads(canonical(scope))==previous["phase_inventory"] and
         {(b,) for _,b,_,_ in plans[0]["singletons"]}=={(30,),(33,)} and
         {r["owners"] for l in plans[0]["lanes"] for r in l["partner_classes"]}=={(33,33)} and
         all(not p["lanes"] and len(p["singletons"])==8 and
             {b for _,b,_,_ in p["singletons"]}=={30} for p in plans[1:]),
         "shallow same-stock exception or deep singleton scope differs")
    chosen=[plans[j-1] for j in PHASES]
    route=loads(pinned(args.inputs/"signed-route.json",N0["PINS"]["signed-route.json"]))
    original=dict(route["gate_data"])
    V["inherited_gates"](F,original,native)
    a17=S["depth_two_17"](native,E,V)
    need(a17==previous["allowed17"],"wrong authentic depth-two gate")
    allowed={}
    for p in LEFT+RIGHT+LATE:
        need(all(gcd(E*row["D"],p)==1 for row in chosen),"unit gate used on a nonunit")
        if p in original:
            allowed[p]={x*pow(KEY[0],-1,p)%p for x in original[p]}
        else:
            allowed[p]=V["allowed"](V["unit_gate"](E,p,native),p)
            if str(p) in previous["extra_gates"]:
                need(sorted(allowed[p])==previous["extra_gates"][str(p)],
                     "transferred receiver table differs")
    need(len(set(LEFT+RIGHT+LATE))==len(allowed) and
         (prod(len(allowed[p]) for p in LEFT),prod(len(allowed[p]) for p in RIGHT))==(921600,844800),
         "wrong balanced CRT wheels")
    adverses=[]
    for p in chosen:
        need(all(lo%17 in a17 and KEY[0]*lo%19 in original[19] for _,_,lo,_ in p["singletons"]),
             "fixed native gate differs")
        z,_,lo,hi=p["singletons"][0]
        i=-lo*pow(p["D"],-1,651169)%651169
        u=lo+p["D"]*i
        e=E*u
        need(lo<=u<=hi and e%32==1 and gcd(u,C)==651169 and gcd(u,M)==1 and N%e,
             "original cyclotomic-only adverse failed")
        adverses.append(dict(j=p["j"],state=z,index=i,u=u,e=e,N_mod_e=N%e,primitive_gcd=651169,stock_gcd=1))
    plans_and_counts=[]
    for p in chosen:
        data=request(p,allowed)
        counts=engine(args.engine.resolve(),data,"count")
        need([r["state"] for r in counts]==[z for z,_,_,_ in p["singletons"]],"count lost a target band")
        plans_and_counts.append((p,data,counts))
    early=sum(r["counts"][0] for _,_,cs in plans_and_counts for r in cs)
    need(0<early<=EARLY_CAP,"exact early candidate budget exceeded")
    report=dict(key=KEY,tag=1694572635,source_ledger=PIN,E=E,prime_floor=B,
                original_e_endpoints=[EL,EU],physical=chosen[0]["physical"],
                stock_sha256=digest(stocks_text[30].encode("ascii")),primitive_quotient=651169,
                phase_inventory=scope,phases=PHASES,adverses=adverses,
                normalized_gates={p:sorted(a) for p,a in allowed.items()},
                wheels=dict(left=LEFT,right=RIGHT,late=LATE),
                early_total=early,early_counts=[
                   dict(j=p["j"],bands=[[r["state"],r["counts"][0]] for r in hits])
                   for p,_,hits in plans_and_counts])
    if args.verify_stock:
        planned=[]
        for p,data,want in plans_and_counts:
            rows=engine(args.engine.resolve(),data,"emit")
            need([(x["state"],x["counts"][0]) for x in rows]==
                 [(x["state"],x["counts"][0]) for x in want],"emit did not preserve exact early counts")
            planned.append((p,rows,[band_checks(p,r,allowed) for r in rows]))
        total=sum(len(r["indexes"]) for _,rows,_ in planned for r in rows)
        need(0<total<=STOCK_CAP,"exact stock admission budget exceeded")
        literal=module(STREAM/"replay.py","bf9c2e04fa5d7955ce9e89deece211092289d93ff6b7fd60543a5c4f6e0452af")["literal"]
        phases=[]
        for p,rows,bands in planned:
            evidence=[stock_test(p,b,row["indexes"],M,C,native,EL,EU,literal)
                      for row,b in zip(rows,bands,strict=True)]
            states={r["state"] for r in bands}
            def missing(items):
                return sorted(states-{r["state"] for r in items if r["gcd"]==1})
            gaps=missing(evidence)
            omissions=[]
            for i,r in enumerate(evidence):
                gap=missing(evidence[:i]+evidence[i+1:])
                need(gap==sorted(set(gaps)|{r["state"]}),"phase-specific omission failed")
                omissions.append(dict(omitted_state=r["state"],unresolved=gap,whole=None))
            phases.append(dict(j=p["j"],D=p["D"],candidates=sum(len(r["indexes"]) for r in rows),
                               bands=bands,stock=evidence,unresolved=gaps,excluded=not gaps,
                               omissions=omissions))
        ledger=loads(canonical(previous["original_j1_through_j8"]["by_phase"]))
        closed={p["j"] for p in phases if p["excluded"]}
        for row in ledger:
            if row["j"] in closed:
                row["covered"]+=1
                row["open"]-=1
            need(sum(row[k] for k in ("covered","empty","open"))==74,"wrong original ledger scope")
        report.update(candidates=total,results=phases,excluded_now=sorted(closed),
                      original_j1_through_j8=dict(by_phase=ledger,**{
                           k:sum(r[k] for r in ledger) for k in ("covered","empty","open")}))
    raw=canonical(report)
    if args.compare:
        need(raw==args.compare.read_bytes(),"cold receipt differs")
    print(raw.decode("ascii"),end="")


if __name__=="__main__":
    main()
