#!/usr/bin/env python3
"""Monotone rotated CRT counting and the complete native (5,222241,1) result."""
from argparse import ArgumentParser
from bisect import bisect_left
from hashlib import sha256
from json import dumps,loads
from math import gcd,prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from sys import stderr
from time import perf_counter

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BASE=ROOT/"D13_qp3_lower_phase_transfer"
TRANSFER=ROOT/"D13_qp3_1268081_phase_transfer"
J8=ROOT/"D13_qp3_j8_one_key"
J8S=ROOT/"D13_qp3_222241_j8_singleton"
J67=ROOT/"D13_qp3_222241_j6_j7"
STREAM=ROOT/"D13_qp3_j8_55777_stream"
PIN="08a97654613cc2f8bd997c0159613b1d5022d96c1266c888887470fe62de29c4"
KEY=(222241,1)
STOCK_CAP=30000
EARLY_CAP=70000000


def need(ok,message):
    if not ok:
        raise ValueError(message)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def pinned(path,expected):
    raw=path.read_bytes()
    need(digest(raw)==expected,"wrong immutable source bytes: "+str(path))
    return raw


def module(path,pin):
    pinned(path,pin)
    return run_path(str(path))


def request(plan,allowed,left,right,late):
    D=plan["D"]
    lines=[]
    for wheel in (left,right):
        lines.append(str(len(wheel)))
        for p in wheel:
            a=sorted(v*pow(D,-1,p)%p for v in allowed[p])
            lines.append(" ".join(map(str,(p,len(a),*a))))
    m,q=prod(left),prod(right)
    lines.append(str(len(plan["singletons"])))
    for z,owner,lo,hi in plan["singletons"]:
        n=(hi-lo)//D+1
        need(owner==30 and 0<n<=m*q and (hi-lo)%D==0,"wrong native singleton span")
        lines.append(" ".join(map(str,(z,n,lo*pow(D,-1,m)%m,lo*pow(D,-1,q)%q,len(late)))))
        for p in late:
            mask="".join("1" if (lo+D*i)%p in allowed[p] else "0" for i in range(p))
            lines.append(f"{p} {mask}")
    return "\n".join(lines)+"\n"


def engine(binary,arg,mode,directions,late_count,timing,label):
    replies=[]
    for direction in directions:
        start=perf_counter()
        r=run([str(binary),mode,direction],input=arg,text=True,capture_output=True,
              check=True,timeout=12).stdout
        if timing:
            print(f"{label} {mode} {direction}: {perf_counter()-start:.3f} s",file=stderr,flush=True)
        replies.append(r)
    need(all(row==replies[0] for row in replies),"opposite exact CRT streams differ")
    out=[]
    for line in replies[0].splitlines():
        L,R=line.split("|")
        z,*counts=map(int,L.split())
        indexes=list(map(int,R.split()))
        need(len(counts)==late_count+1 and indexes==sorted(set(indexes)) and
             (len(indexes)==counts[-1] if mode=="emit" else not indexes and not any(counts[1:])),
             "unexpected CRT stream format")
        out.append(dict(state=z,counts=counts,indexes=indexes))
    return out


def checks(plan,row,allowed):
    z,owner,lo,hi=next(x for x in plan["singletons"] if x[0]==row["state"])
    n=(hi-lo)//plan["D"]+1
    idx=row["indexes"]
    need(all(0<=i<n for i in idx),"escaped the literal signed interval")
    spans=[(0,min(128,n)),(max(0,n-128),n)]
    if idx:
        spans.append((max(0,idx[0]-64),min(n,idx[0]+64)))
    direct=[]
    for a,b in spans:
        got=[i for i in range(a,b) if all((lo+plan["D"]*i)%p in s for p,s in allowed.items())]
        need(got==idx[bisect_left(idx,a):bisect_left(idx,b)],"native direct gate control differs")
        direct.append(dict(indices=[a,b],passing=got))
    return dict(state=z,owner=owner,first=lo,last=hi,count=n,counts=row["counts"],
                index_sha256=digest(canonical(idx)),direct=direct)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    parser.add_argument("--engine",type=Path,required=True)
    parser.add_argument("--legacy",type=Path,required=True)
    parser.add_argument("--verify-stock",action="store_true")
    parser.add_argument("--compare",type=Path)
    parser.add_argument("--timing",action="store_true")
    args=parser.parse_args()
    P=module(J67/"replay.py","1a8acd4bdd49694bd158010ebdfd3ed316a48c301aacb1f82b6f11d82964d929")
    pinned(J67/"wheel.cpp","c2ffc7d9d6f98e6b65af9634fd1d704fe3245bcb951b1adb622b8fcf64158937")
    S=module(J8S/"replay.py","dbf36829e2ac0b1e86ac0858146f295fc382eb732d2850f86e3453cde9da5d5b")
    T=module(TRANSFER/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=module(J8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    A=module(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    N0=module(args.inputs/"singleton-replay.py",G["N_SHA"])
    V=module(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    previous=loads(pinned(J67/"receipt.json",PIN))
    need(previous["key"]==list(KEY) and previous["excluded_now"]==[6,7] and
         all(p["excluded"] and not p["unresolved"] for p in previous["results"]),
         "wrong sealed signed ancestry")
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    archive,F,B,EL,EU,floors,h30,h31,old_lanes=A["authenticate"](args.inputs)
    r=V["receiver"](args.inputs,A)
    native=r[:-1]
    N=native[2]
    need(r[-1]==[1694572635,337744603] and N==N0["original_N"]() and B>223,
         "wrong native receiver or residual prime floor")
    stocks_text=dict(loads(pinned(args.inputs/"stocks.json",A["PINS"]["stocks.json"])))
    M=int(stocks_text[30],16)
    C=S["primitive_stock"](M)
    E=F*KEY[0]
    need(E==previous["E"] and gcd(E,M)==1 and (N//E)%M==N%E==0 and
         digest(stocks_text[30].encode("ascii"))==previous["stock_sha256"],
         "wrong native owner, quotient or stock fingerprint")
    plans=[T["bands"](G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old_lanes,native,KEY,j)
           for j in range(1,9)]
    scope=[dict(j=p["j"],singletons=p["singletons"],pair_lanes=len(p["lanes"]),
                phase_mod27=p["phase_mod27"],plan_sha256=digest(canonical(p))) for p in plans]
    need(loads(canonical(scope))==previous["phase_inventory"] and
         {b for _,b,_,_ in plans[0]["singletons"]}=={30,33} and
         {r["owners"] for l in plans[0]["lanes"] for r in l["partner_classes"]}=={(33,33)} and
         all(not p["lanes"] and len(p["singletons"])==8 and
             {b for _,b,_,_ in p["singletons"]}=={30} for p in plans[1:]),
         "different native singleton scope or shallow owner33 exception")
    candidates=plans[1:5]
    route=loads(pinned(args.inputs/"signed-route.json",N0["PINS"]["signed-route.json"]))
    original=dict(route["gate_data"])
    V["inherited_gates"](F,original,native)
    a17=S["depth_two_17"](native,E,V)
    left,right,late=P["LEFT"],P["RIGHT"],(223,)+P["LATE"]
    gates={}
    for p in left+right+late:
        need(all(gcd(E*plan["D"],p)==1 for plan in candidates),"unit mask on a nonunit phase")
        if p in original:
            gates[p]={v*pow(KEY[0],-1,p)%p for v in original[p]}
        else:
            gates[p]=V["allowed"](V["unit_gate"](E,p,native),p)
    need({str(p):sorted(x) for p,x in gates.items() if p!=223}==previous["normalized_gates"] and
         len(gates[223])==42,"common native gate tables or new 223 gate differ")
    engine_path=args.engine.resolve()
    counts=[]
    for p in candidates:
        need(all(lo%17 in a17 and KEY[0]*lo%19 in original[19] for _,_,lo,_ in p["singletons"]),
             "fixed native order/19 or nonunit 17 gate differs")
        arg=request(p,gates,left,right,late)
        result=engine(engine_path,arg,"count",("forward","reverse"),len(late),args.timing,f"j={p['j']}")
        need([r["state"] for r in result]==[z for z,_,_,_ in p["singletons"]],
             "exact count lost a native band")
        counts.append((sum(r["counts"][0] for r in result),p,arg,result))
    best,plan,arg,expected=min(counts,key=lambda pair:pair[0])
    need(plan["j"]==5 and 0<best<=EARLY_CAP and
         all(n>EARLY_CAP for n,p,_,_ in counts if p["j"]!=5),
         "wrong admitted native phase set")
    legacy=engine(args.legacy.resolve(),arg,"count",("forward",),len(late),args.timing,"j=5 legacy")
    need(legacy==expected,"legacy binary-search counts differ on the entire selected native phase")
    z,_,lo,hi=plan["singletons"][0]
    i=-lo*pow(plan["D"],-1,651169)%651169
    u=lo+plan["D"]*i
    e=E*u
    need(lo<=u<=hi and e%32==1 and gcd(C,u)==651169 and gcd(M,u)==1 and N%e,
         "native primitive-but-unowned control differs")
    report=dict(key=KEY,tag=1694572635,E=E,source_ledger=PIN,stock_sha256=previous["stock_sha256"],
                original_e_endpoints=[EL,EU],physical=plan["physical"],phase_inventory=scope,
                prime_floor=B,wheels=dict(left=left,right=right,late=late),new_gate223=sorted(gates[223]),
                early_limit=EARLY_CAP,stock_limit=STOCK_CAP,legacy_count_matches=True,
                early_counts=[dict(j=p["j"],total=n,bands=[[r["state"],r["counts"][0]] for r in rows])
                              for n,p,_,rows in counts],
                selected=5,adverse=dict(j=5,state=z,i=i,u=u,e=e,N_mod_e=N%e,
                                        primitive_gcd=651169,stock_gcd=1))
    if args.verify_stock:
        rows=engine(engine_path,arg,"emit",("forward","reverse"),len(late),args.timing,"j=5")
        need([(r["state"],r["counts"][0]) for r in rows]==
             [(r["state"],r["counts"][0]) for r in expected],"early exact count changed during emission")
        bands=[checks(plan,r,gates) for r in rows]
        total=sum(len(r["indexes"]) for r in rows)
        need(0<total<=STOCK_CAP,"exact complete stock budget failed")
        literal=module(STREAM/"replay.py","bf9c2e04fa5d7955ce9e89deece211092289d93ff6b7fd60543a5c4f6e0452af")["literal"]
        evidence=[P["stock_test"](plan,b,r["indexes"],M,C,native,EL,EU,literal)
                  for b,r in zip(bands,rows,strict=True)]
        passing_false_stock=[]
        for b,r in zip(bands,rows,strict=True):
            for i in r["indexes"]:
                u=b["first"]+plan["D"]*i
                if u%651169:
                    continue
                e=E*u
                need(all(u%p in values for p,values in gates.items()) and
                     gcd(C,u)==651169 and gcd(M,u)==1 and N%e!=0 and EL<=e<=EU and e%32==1,
                     "fully admitted primitive-only control differs")
                passing_false_stock.append(dict(state=b["state"],i=i,u=u,e=e,N_mod_e=N%e,
                                                primitive_gcd=651169,stock_gcd=1))
        need(any(c["state"]==267 for c in passing_false_stock),
             "missing native all-gates false-stock witness")
        states={b["state"] for b in bands}
        def open_states(records):
            return sorted(states-{r["state"] for r in records if r["gcd"]==1})
        gaps=open_states(evidence)
        omissions=[]
        for k,r in enumerate(evidence):
            omitted=open_states(evidence[:k]+evidence[k+1:])
            need(omitted==sorted(set(gaps)|{r["state"]}),"omitted band did not reopen exact scope")
            omissions.append(dict(j=5,omitted_state=r["state"],unresolved=omitted,whole=None))
        ledger=loads(canonical(previous["original_j1_through_j8"]["by_phase"]))
        if not gaps:
            ledger[4]["covered"]+=1
            ledger[4]["open"]-=1
        need(all(sum(p[k] for k in ("covered","empty","open"))==74 for p in ledger),
             "wrong original signed ledger scope")
        report.update(candidates=total,bands=bands,stock=evidence,unresolved=gaps,omissions=omissions,
                      passing_false_stock=passing_false_stock,
                      excluded_now=[] if gaps else [5],
                      original_j1_through_j8=dict(by_phase=ledger,**{
                         k:sum(r[k] for r in ledger) for k in ("covered","empty","open")}))
    result=canonical(report)
    if args.compare:
        need(result==args.compare.read_bytes(),"cold receipt differs")
    print(result.decode("ascii"),end="")


if __name__=="__main__":
    main()
