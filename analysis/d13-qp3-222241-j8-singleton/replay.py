#!/usr/bin/env python3
"""Exact singleton/owned-stock certificate for original (j,s,phi)=(8,222241,1)."""
from argparse import ArgumentParser
from bisect import bisect_left
from hashlib import sha256
from json import dumps,loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BASE=ROOT/"D13_qp3_lower_phase_transfer"
TRANSFER=ROOT/"D13_qp3_1268081_phase_transfer"
J8=ROOT/"D13_qp3_j8_one_key"
J9=ROOT/"D13_j9_post3056_input_cover"
LATEST=ROOT/"D13_qp3_1155169_owner31"
STREAM=ROOT/"D13_qp3_j8_55777_stream"
PIN_LEDGER="4ccc9517dda206eee77053e6e944cff043171b8eaac588e46d8a290f1211123f"
KEY=(222241,1)
EXTRA=(29,53,43,97)
CAP=30000


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned(path,expected):
    raw=path.read_bytes()
    need(digest(raw)==expected,"wrong immutable input: "+str(path))
    return raw


def module(path,pin):
    pinned(path,pin)
    return run_path(str(path))


def primitive_stock(M):
    # Phi_{2736}(3)=Phi_{114}(3^24), and Phi_{114}(x)=Phi_{57}(-x).
    x=3**24
    C,rem=divmod((x**57+1)*(x+1),(x**19+1)*(x**3+1))
    need(rem==0 and C==651169*M and gcd(651169,M)==1,"wrong literal primitive stock quotient")
    # Independently compute the full Moebius product with the exact
    # prime divisors of 2736 and verify the owned order exclusions.
    n=2736
    num,den=1,1
    for mask in range(8):
        d=prod(p for i,p in enumerate((2,3,19)) if mask>>i&1)
        term=3**(n//d)-1
        if mask.bit_count()%2:
            den*=term
        else:
            num*=term
    need(num==C*den and pow(3,n,M)==1 and
         all(gcd(pow(3,n//p,M)-1,M)==1 for p in (2,3,19)),
         "independent original order identity differs")
    return C


def depth_two_17(native,E,V):
    p=17
    g,_,N,A,sigma=native
    w,n=E//p**2,N//p**2
    need(E%p**2==N%p**2==0 and w%p and n%p,
         "the true depth-two quotient does not cancel exactly")
    squares=V["square_residues"](p)
    allowed=[]
    for u in range(1,p):
        d=w*u%p
        c=g*n%p
        t=c*pow(d,-1,p)%p
        lows=[(C-t*t)%p for C in (sigma,sigma+52*A)]
        cleared=[(C*d*d-c*c)%p for C in (sigma,sigma+52*A)]
        need([x*d*d%p for x in lows]==cleared and
             all(x in squares for x in lows)==all(x in squares for x in cleared),
             "depth-two cleared square residue differs")
        if all(x in squares for x in lows):
            allowed.append(u)
    return allowed


def band_sieve(A,G,lo,hi,D,archived,extra,allowed17):
    s=KEY[0]
    n=(hi-lo)//D+1
    need((hi-lo)%D==0 and lo%17 in allowed17 and s*lo%19 in archived[19],
         "fixed signed singleton gates differ")
    wheel_primes=A["LEFT"]+A["RIGHT"]
    allowed={p:tuple(sorted((r-s*lo)*pow(s*D,-1,p)%p for r in archived[p]))
             for p in wheel_primes}
    m,L,k=A["wheel"](A["LEFT"],allowed)
    q,R,j=A["wheel"](A["RIGHT"],allowed)
    need((m,q,len(L),len(R),k+j)==(34757393,6900259,73728,52800,134166),
         "wrong native sparse CRT cardinality")
    indexes=sorted(A["join"](m,L,q,R,n))
    need(indexes==sorted(A["join"](q,R,m,L,n)) and
         len(indexes)==len(set(indexes))==G["count_join"](m,L,q,R,n),
         "opposite or count-only sparse CRT traversal disagrees")
    counts=[len(indexes),0]+[0]*len(EXTRA)
    found=[]
    for i in indexes:
        u=lo+D*i
        if any(s*u%p not in archived[p] for p in A["SECOND"]):
            continue
        counts[1]+=1
        for k,p in enumerate(EXTRA):
            if u%p not in extra[p]:
                break
            counts[k+2]+=1
        else:
            found.append(i)
    checks=[]
    for i,j in ((0,min(n,128)),(max(0,found[0]-64),min(n,found[0]+64)),
                (max(0,n-128),n)) if found else ((0,min(n,128)),(max(0,n-128),n)):
        direct=[k for k in range(i,j)
                if all(s*(lo+D*k)%p in g for p,g in archived.items() if p!=17) and
                   all((lo+D*k)%p in extra[p] for p in EXTRA)]
        need(direct==found[bisect_left(found,i):bisect_left(found,j)],
             "direct native window differs from the sparse selection")
        checks.append(dict(span=[i,j],indexes=direct))
    return found,dict(first=lo,last=hi,raw_terms=n,counts=counts,
                      index_sha256=digest(canonical(found)),direct_controls=checks)


def stock_tests(E,lo,D,indices,M,C,native,physical,literal):
    N=native[2]
    v=1
    w=1
    nonunits=[]
    for i in indices:
        u=lo+D*i
        e=E*u
        need(physical[0]<=e<=physical[1] and e%32==1 and (e-E*lo)%3**17==0,
             "candidate left the original signed physical interval")
        v=v*u%M
        w=w*u%C
        common=gcd(u,M)
        if common!=1:
            record=dict(index=i,u=u,N_mod_e=N%e,stock_gcd=common,stock_mod_u=M%u)
            if N%e==0:
                record["literal"]=literal(e,native)
            nonunits.append(record)
    independent=1
    for j in range(0,len(indices),128):
        independent=independent*prod(lo+D*i for i in indices[j:j+128])%M
    g,h=gcd(v,M),gcd(w,C)
    need(v==independent and (g==1)==(not nonunits) and h==g*gcd(w,651169),
         "exact scalar, primitive, and grouped stock products disagree")
    return dict(product_mod_stock_hex=format(v,"x"),product_gcd=g,
                product_mod_primitive_hex=format(w,"x"),primitive_gcd=h,nonunits=nonunits)


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    p.add_argument("--verify-stock",action="store_true")
    p.add_argument("--compare",type=Path)
    args=p.parse_args()
    G=module(BASE/"replay.py","43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280")
    T=module(TRANSFER/"replay.py","03c87ffae15ca2fb042cd0943440ce37f9b482f5b8a46a085adc6bb50620ef26")
    O=module(J8/"replay.py","d6db78c9e37f2f685e9e45db275e0aee61f3488f22183a172112ada879aef8e6")
    A=module(args.inputs/"scope-replay.py",G["SCOPE_SHA"])
    S=module(args.inputs/"singleton-replay.py",G["N_SHA"])
    W=module(args.inputs/"shortlist-replay.py","67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19")
    V=module(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    cert9=loads(pinned(J9/"receipt.json","3245971b2dcd24f65b12105c00c1eab8a2f8b85f335b8ad58c70042db306d985"))
    ref=next(r for r in cert9["windows"] if r["key"]==list(KEY))
    prior=loads(pinned(BASE/"receipt.json","04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"))
    latest=loads(pinned(LATEST/"receipt.json",PIN_LEDGER))
    need(latest["key"]==[1155169,1] and latest["excluded_phases"]==list(range(1,9)) and
         not latest["unresolved"],"wrong preceding lower-phase scope")
    archive,F,B,EL,EU,floors,h30,h31,old_lanes=A["authenticate"](args.inputs)
    n=V["receiver"](args.inputs,A)
    native=n[:-1]
    N=native[2]
    need(n[-1]==[1694572635,337744603] and N==S["original_N"](),"wrong original N or receiver")
    text=dict(loads(pinned(args.inputs/"stocks.json",A["PINS"]["stocks.json"])))
    M=int(text[30],16)
    C=primitive_stock(M)
    plans=[T["bands"](G,O,A,archive,prior,F,B,EL,EU,floors,h30,h31,old_lanes,native,KEY,j)
           for j in range(1,9)]
    target=plans[-1]
    E,D=target["E"],target["D"]
    need(E==F*KEY[0]==ref["E"] and gcd(E,M)==1 and (N//E)%M==N%E==0 and B>97,
         "wrong literal ownership or unit prime floor")
    need([(len(f["singletons"]),len(f["lanes"]),f["phase_mod27"]) for f in plans]==
         [(16,1,1)]+[(8,0,19)]*7 and all(b==30 for _,b,_,_ in target["singletons"]) and
         len(target["singletons"])==8 and not target["lanes"],
         "owner-30 singleton is not the whole remaining j=8 scope")
    need({tuple(r) for _,r in plans[0]["old_live_orientations"]}=={(30,),(33,),(33,33)},
         "discarded authentic shallow exception")
    route=loads(pinned(args.inputs/"signed-route.json",S["PINS"]["signed-route.json"]))
    gates=dict(route["gate_data"])
    V["inherited_gates"](F,gates,native)
    a17=depth_two_17(native,E,V)
    need(ref["depth17"]==2 and a17==ref["allowed17"],"native nonunit branch differs from original")
    extra={p:V["allowed"](V["unit_gate"](E,p,native),p) for p in EXTRA}
    need(all(gcd(p,E*D)==1 for p in EXTRA) and
         all(sorted(extra[p])==ref["unit_gates"][str(p)] for p in EXTRA[:-1]) and len(extra[97])==20,
         "wrong native translated gate or nonunit")
    retained=[]
    for state,_,lo,hi in target["singletons"]:
        q,record=band_sieve(S,W,lo,hi,D,gates,extra,a17)
        retained.append((state,q,record))
    total=sum(len(q) for _,q,_ in retained)
    need(0<total<=CAP and sum(r["raw_terms"] for _,_,r in retained)==79405148652,
         "exact new stock budget or singleton count changed")
    state,qs,r=retained[0]
    lo=r["first"]
    i=-lo*pow(D,-1,651169)%651169
    u=lo+D*i
    e=E*u
    need(i<r["raw_terms"] and gcd(C,u)==651169 and gcd(M,u)==1 and N%e!=0 and
         EL<=e<=EU and e%32==1,"native primitive-but-unowned adverse failed")
    a=lo+D*qs[0]
    need(N%(E*a)!=0,"native gate-surviving nondivisor control differs")
    report=dict(key=KEY,j=8,tag=1694572635,source_ledger=PIN_LEDGER,E=E,D=D,prime_floor=B,
                original_e_endpoints=[EL,EU],physical=target["physical"],owner=30,
                stock_sha256=digest(text[30].encode("ascii")),literal_order=2736,
                primitive_quotient=651169,allowed17=a17,
                extra_gates={p:sorted(q) for p,q in extra.items()},
                phase_inventory=[dict(j=f["j"],singletons=f["singletons"],
                                      pair_lanes=len(f["lanes"]),phase_mod27=f["phase_mod27"],
                                      plan_sha256=digest(canonical(f))) for f in plans],
                candidates=total,adverse=dict(state=state,i=i,u=u,e=e,primitive_gcd=651169,
                                               stock_gcd=1,N_mod_e=N%e),
                passing_nondivisor=dict(state=state,i=qs[0],u=a,e=E*a,N_mod_e=N%(E*a)))
    if args.verify_stock:
        literal=module(STREAM/"replay.py","bf9c2e04fa5d7955ce9e89deece211092289d93ff6b7fd60543a5c4f6e0452af")["literal"]
        results=[]
        for z,q,r in retained:
            result=stock_tests(E,r["first"],D,q,M,C,native,[EL,EU],literal)
            results.append(dict(state=z,**result))
        states={z for z,_,_ in retained}
        def open_bands(rows):
            need(len({r["state"] for r in rows})==len(rows) and
                 all(r["state"] in states for r in rows),"duplicate or foreign singleton proof")
            return sorted(states-{r["state"] for r in rows if r["product_gcd"]==1})
        unresolved=open_bands(results)
        excluded=not unresolved
        omissions=[]
        for i,row in enumerate(results):
            left=open_bands(results[:i]+results[i+1:])
            need(left==sorted(set(unresolved)|{row["state"]}),"missing band did not reopen")
            omissions.append(dict(omitted_state=row["state"],unresolved=left,whole=None))
        ledger=loads(canonical(latest["original_j1_through_j8"]["by_phase"]))
        if excluded:
            ledger[-1]["covered"]+=1
            ledger[-1]["open"]-=1
        need(all(sum(r[k] for k in ("covered","empty","open"))==74 for r in ledger),
             "wrong signed scope")
        report.update(stock=results,excluded=excluded,unresolved_states=unresolved,
                      omissions=omissions,
                      original_j1_through_j8=dict(by_phase=ledger,**{
                         k:sum(r[k] for r in ledger) for k in ("covered","empty","open")}))
    report["bands"]=[dict(state=z,**r) for z,_,r in retained]
    raw=canonical(report)
    if args.compare:
        need(raw==args.compare.read_bytes(),"cold receipt differs")
    print(raw.decode("ascii"),end="")


if __name__=="__main__":
    main()
