#!/usr/bin/env python3
"""
Metadata-only owner31 projection atlas for the original D13 shallow j=1 chart.

Usage:
  python3 -I -B d13-j1-owner31-projection-atlas.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY RECEIPT_279089 RECEIPT_148417

INPUTS contains the public byte-pinned #3021 original dependencies, with
scope-replay.py from #3021 and singleton-replay.py from #3024. PR3158 is its
analysis directory. PR3285_PROOF and PR3038_REPLAY are those commits'
proof and original receiver replay. The last two files are the separately
verified unit-product receipts. This audit rebuilds metadata only.

Projection theorem. Let B <= p,q, L <= p*q <= U, p=c mod D, q=a mod D
and p >= p0, q >= q0, with p0,q0 rounded to their respective classes.
Assume U-L >= (D+1)*floor(U/B). The interval [ceil(L/p),floor(U/p)]
then contains an address of the q class for every p within its possible
upper bound U/B. If p is the smaller factor, let e be the least
nonnegative offset with p+e in the q class (positive for strict order).
The other two lower bounds q0 and p+e fit iff
p <= min(floor(U/q0), floor((sqrt(e*e+4*U)-e)/2)).
If p is the larger factor, let e be the analogous backward offset.
The extra conditions are p <= floor(U/q0), p >= q0+e, and
p*(p-e) >= L. Each rule gives one closed interval rounded to c mod D.
This equality concerns the arithmetic projection. Primality, stock
divisibility, and the original integer norm equations remain mandatory
for any actual candidate. Singletons keep their full native interval.

Scope pins: #3021 afce35094cbf8d84491ebf1eda56d9ed6b516f84,
#3024 f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5,
#3038 cb142b18c2ef21124aa16a7814f331f4ce094673,
#3158 40a449374cda7627e899ea4259c0c81f906e428b,
#3285 d92dd047874722ffc07c0d06e0152343e672473d.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

FLOOR = 800000008705
ROOT_SHA = "43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280"
OLD_SHA = "04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"
STOCK_SHA = "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
FLOOR_SHA = "8017512ed98964e0bd59c890b0d74a3561ffee228c33b68d9381154d78d7296e"
M33_SHA = "9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
RECEIVER_SHA = "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b"

def need(ok, why):
    if not ok:
        raise ValueError(why)

def digest(x):
    return sha256(x).hexdigest()

def canonical(x):
    return (json.dumps(x, sort_keys=True, separators=(",", ":"))+"\n").encode()

def pin(path, expected):
    raw = path.read_bytes()
    need(digest(raw) == expected, f"wrong bytes for {path}")
    return raw

def exact(n, d):
    q,r = divmod(n,d)
    need(r == 0, "nonintegral quotient")
    return q

def first(lo, r, step):
    return lo + (r-lo)%step

def last(hi, r, step):
    return hi - (hi-r)%step

def ceil(a, b):
    return -(-a//b)

def hnum(n):
    return digest(format(n,"x").encode())


from collections import Counter, defaultdict
from itertools import combinations

D=279072
ORD={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
STOCK31_H="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
SCOPE_SHA="811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7"
RETIRED={(1268081,17),(1260097,17),(1260097,1),(951473,17),
         (951473,1),(1155169,1),(279089,17),(148417,1)}
PRODUCTS=[
    ((279089,17),124033,296728730401,626380297825,1181243,
     "c7fedb4c89248a55cd55208669d61e85b1f1b3fac698ce1d1f85904dcef26e73"),
    ((148417,1),62017,296728668385,1177869484897,3157397,
     "84709b20d7c31e86d191334dcee864e5198f0b47972bb36379703efb59a169e2"),
]

def ctr31(r):
    return r%323==1 and r%3!=0 and (r%32==(1 if r%3==1 else 17))

def merge(xs):
    out=[]
    for a,b in sorted(xs):
        if out and a<=out[-1][1]+D:
            out[-1]=(out[-1][0],max(out[-1][1],b))
        else:
            out.append((a,b))
    return out

def count(xs):
    return sum((b-a)//D+1 for a,b in xs)

def join(x,y):
    a,b=x
    c,d=y
    lo,hi=max(a,c),min(b,d)
    return (lo,hi) if a%D==c%D and lo<=hi else None

def intersect(xs,ys):
    return merge(z for x in xs for y in ys if (z:=join(x,y)))

def endpoint(L,U,c,a,p0,q0,small,strict):
    # Within each CRT class the round-ups due to relative order are fixed.
    dp=(a-c)%D if small else (c-a)%D
    if strict and dp==0:
        dp=D
    if small:
        lo=p0
        hi=min(U//q0,(isqrt(dp**2+4*U)-dp)//2)
    else:
        bound=(dp+isqrt(dp**2+4*L))//2
        bound+=bound*(bound-dp)<L
        lo=max(p0,q0+dp,bound)
        hi=U//q0
    lo,hi=first(lo,c,D),last(hi,c,D)
    if lo>hi:
        return None

    def feasible(p):
        if p<p0 or p<=0:
            return False
        q=first(max(q0,ceil(L,p),p+strict if small else 0),a,D)
        return p*q<=U and (small or q<=p-strict)

    need(feasible(lo) and feasible(hi) and not feasible(lo-D)
         and not feasible(hi+D),"direct endpoint check disagrees")
    return lo,hi

def native_gates(E,u,native):
    g,H,N,A,C,_=native
    e=E*u
    need(gcd(u,323)==1 and gcd(E,19)==1,"bad native unit data")
    h=0
    while E%17**(h+1)==0:
        h+=1
    need(h<=2 and N%17**h==0,"original norm quotient under 17")
    T19=(g*N*pow(e,-1,19)-13*H*e)%19
    s19=[(v-T19**2)%19 for v in (C,C+52*A)]
    d=17**h
    if h==1:
        t=(g*exact(N,289)*pow(exact(e,17),-1,17)-13*H*exact(e,17))%17
        s17=[C%17,(exact(C+52*A,289)-t*t)%17]
        T=(g*exact(N,d)*pow(exact(e,d),-1,4913)-13*H*e)%4913
        need(T%17==0 and T//17%17==t and (C+52*A-T**2)%4913==289*s17[1],
             "depth-one gate does not compare to literal mod 17^3")
    else:
        T=(g*exact(N,d)*pow(exact(e,d),-1,17)-13*H*e)%17
        s17=[(v-T*T)%17 for v in (C,C+52*A)]
    need(all(v in {x*x%17 for x in range(17)} for v in s17)
         and all(v in {x*x%19 for x in range(19)} for v in s19),
         "a literal band square gate failed")
    return h,s17,s19

def run(inputs,base,floor_path,receiver_path,cert1,cert2):
    pin(floor_path,FLOOR_SHA)
    stock={b:int(s,16) for b,s in json.loads(pin(inputs/"stocks.json",STOCK_SHA))}
    M=stock[31]
    m33=exact((3**4104+1)*(3**72+1),(3**1368+1)*(3**216+1)*34226703361)
    need(hnum(m33)==M33_SHA and stock[33]==m33 and hnum(M)==STOCK31_H,
         "wrong owner stocks")
    archived=json.loads(pin(base/"receipt.json",OLD_SHA))
    source=base/"replay.py"
    code=pin(source,ROOT_SHA).decode()
    loop="for j in range(1,9):"
    tap="                            refined.append(n)"
    need(code.count(loop)==code.count(tap)==1,"unexpected #3158 flow")
    code=code.replace(loop,"for j in (1,):").replace(tap,tap+
         "\n                            capture[(s, phi)].append((z, tuple(orient), start, lim, D))")
    stock_input=inputs/"scope-replay.py"
    pin(stock_input,SCOPE_SHA)
    scope=run_path(str(stock_input))
    _,F,B,EL,EU,_,h30,h31,lanes=scope["authenticate"](inputs)
    need([F,B,EL,EU]==[archived["original_denominator"],archived["source_floor"],
                       *archived["original_height"]],"source height differs")
    pin(receiver_path,RECEIVER_SHA)
    native=run_path(str(receiver_path))["receiver"](inputs,scope)
    g,H,N,A,C,tags=native
    need(tags==[1694572635,337744603] and F*B**3>EU and g%27==0
         and g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2,
         "wrong receiver, multiplicity bound or signed chart")
    n0=exact(N,F)
    need(gcd(n0,prod(stock.values()))==prod(stock.values()) and all(
         gcd(stock[b],exact(n0,stock[b]))==1 for b in stock),"native stock quotient")
    def run_source(apply_floor):
        capture=defaultdict(list)
        env={"__name__":"replay_local","__file__":str(source),"capture":capture}
        exec(compile(code,str(source),"exec"),env)
        old=env["covered_ceiling"]
        if apply_floor:
            def added(b,*args):
                x=old(b,*args)
                return max(x,FLOOR-1) if b==33 else x
            env["covered_ceiling"]=added
        phase=env["replay"](inputs,stock_input)["phases"][0]
        for row in phase["windows"]:
            a=[[z,list(h)] for z,h,*_ in capture[tuple(row["key"])]]
            need(len(a)==row["open_orientation_count"] and
                 digest(canonical(a))==row["open_orientation_sha256"],
                 "ordered native scope digest")
        return dict(capture),phase,env["covered_ceiling"]
    _,old,_=run_source(False)
    need(old==archived["phases"][0],"archived shallow ledger fails")
    native_rows,phase,covered=run_source(True)
    carried={}
    for (key,r,lo,hi,n,sha),path in zip(PRODUCTS,(cert1,cert2),strict=True):
        v=json.loads(pin(path,sha))
        need(tuple(v["key"])==key and v["j"]==1 and v["receiver"]==tags[0]
             and v["gcd"]==1 and v["excluded"] and v["stock31_sha256"]==STOCK31_H
             and (v["first"],v["last"],v["step"])==(lo,hi,D)
             and v.get("n",v.get("terms"))==count([(lo,hi)])==n
             and lo==first(B,r,D) and v["omission" if key[0]==148417 else "omit"]["whole_gcd"] is None,
             "prior unit prefix has the wrong stock, residue, endpoints or count")
        carried[r]=(lo,hi)
    live=sorted(k for k,v in native_rows.items() if v and k not in RETIRED)
    need(len(live)==47,"wrong remaining source key scope")
    classes=[r for x in range(1,27) if x%3 for y in [1 if x%3==1 else 17]
              for b in [x+27*((y-x)*pow(27,-1,32)%32)]
              for r in [1+323*((b-1)*pow(323,-1,864)%864)]]
    need(len(classes)==len(set(classes))==18 and all(ctr31(r) for r in classes),
         "owner31 reciprocity class inventory")
    classes.sort()

    by_key={}
    full_details=[]
    role_count=Counter()
    gate_depth=Counter()
    moved_rows=[]
    new_empty=[]
    for key in live:
        E=F*key[0]
        need(exact(N,E)>0 and gcd(E,prod(stock.values()))==1 and E<EL,
             "original e/N and owner31 quotient")
        oldproj=defaultdict(list)
        newproj=defaultdict(list)
        state_list=native_rows[key]
        with31=[row for row in state_list if 31 in row[1]]
        if not with31:
            continue
        gate_memo={}
        before_count=after_count=0
        for z,role,L,U,d in with31:
            R=L%D
            need(d==D and L<=U and R==U%D and R%323==z and
                 (E*R)%32==key[1] and ceil(EL,E)<=L<=U<=EU//E
                 and (C-(13*H*E*R)**2)%27==9,
                 "original signed phase, cuts or band")
            need(U-L>=(D+1)*(U//B),"height width insufficient for rounding lemma")
            if R not in gate_memo:
                gate_memo[R]=native_gates(E,R,native)
                need(gate_memo[R]==native_gates(E,U,native),"square residues not constant on band")
                gate_depth[gate_memo[R][0]]+=1
            opts=[]

            def floor_for(owner,r,use_new):
                f=max(B,covered(owner,r,D,h30,h31,lanes)+1)
                if use_new and owner==31 and r in carried:
                    lo,hi=carried[r]
                    need(first(f,r,D)>=lo,"new unit prefix starts above old floor")
                    f=max(f,hi+1)
                return first(f,r,D)

            if role==(31,):
                role_count["singleton"]+=1
                need(ctr31(R),"single owner31 class")
                lo=max(L,floor_for(31,R,False))
                q=max(L,floor_for(31,R,True))
                if lo<=U:
                    opts.append((R,None,(lo,U),(q,U) if q<=U else None))
            else:
                j=role[1] if role[0]==31 else role[0]
                role_count[j]+=1
                for r in classes:
                    a=R*pow(r,-1,D)%D
                    if (j!=31 and a%(2*ORD[j])!=1) or (j==31 and not ctr31(a)):
                        continue
                    oldspan,newspan=[
                        endpoint(L,U,r,a,floor_for(31,r,use_new),floor_for(j,a,use_new),
                                 role[0]==31,int(j!=31)) for use_new in (False,True)]
                    need(newspan is None or oldspan is not None and
                         oldspan[0]<=newspan[0]<=newspan[1]<=oldspan[1],
                         "prior units expanded a projection")
                    opts.append((r,a,oldspan,newspan))
            nold=sum(v[2] is not None for v in opts)
            nnew=sum(v[3] is not None for v in opts)
            before_count+=nold
            after_count+=nnew
            if nold and not nnew:
                moved_rows.append([key,z,role,"covered"])
            if not nold:
                new_empty.append([key,z,role])
            for r,a,o,n in opts:
                if o is not None:
                    oldproj[r].append(o)
                if n is not None:
                    newproj[r].append(n)
            full_details.append([key,z,role,L,U,gate_memo[R],opts])
        oldproj={c:merge(xs) for c,xs in oldproj.items()}
        newproj={c:merge(xs) for c,xs in newproj.items()}
        by_key[key]=dict(before=oldproj,after=newproj,
                          non31=len(state_list)-len(with31),
                          rows=len(with31),before_rects=before_count,after_rects=after_count)
    tables=[]
    prior_reuse=[]
    triples=[]
    for c in classes:
        prior={k:v["before"][c] for k,v in by_key.items() if c in v["before"]}
        after={k:v["after"][c] for k,v in by_key.items() if c in v["after"]}
        all_after=merge(x for v in after.values() for x in v)
        before_total=sum(count(v) for v in prior.values())
        after_total=sum(count(v) for v in after.values())
        tables.append(dict(residue=c,before_keys=len(prior),after_keys=len(after),
                     before_incidence=before_total,after_incidence=after_total,
                     after_union=count(all_after),retile_saving=after_total-count(all_after)))
        if c in carried:
            cov=carried[c]
            same=[(k,intersect(v,[cov])) for k,v in prior.items()]
            same=[(k,v) for k,v in same if v]
            prior_reuse.append(dict(c=c,interval=cov,affected_keys=len(same),
                                by_key=[(k,count(v)) for k,v in same]))
        eligible={k:v for k,v in after.items() if v}
        best=None
        for x,y,z in combinations(eligible,3):
            if len({x[0],y[0],z[0]})!=3:
                continue
            j=intersect(intersect(eligible[x],eligible[y]),eligible[z])
            if j and (best is None or count(j)>best["terms"]):
                best=dict(residue=c,keys=[x,y,z],intervals=j,terms=count(j))
        if best:
            triples.append(best)
    need(len(by_key)==42 and len(classes)==18,"live key count or projection classes")
    would_close=[k for k,v in by_key.items() if not v["non31"] and not v["after"]]
    candidates=[(k,c,v) for k,w in by_key.items() for c,v in w["after"].items() if v]
    overlap=next((x for x in candidates if x[0]==(1649,17) and x[1]==62017),None)
    bad=next((x for x in candidates if x[1]!=62017),None)
    need(overlap is not None and bad is not None and
         all(join(x,carried[62017]) is None for x in bad[2]),"wrong-residue negative control")
    chosen=[(1649,17),(55969,1),(74593,17)]
    shared_before=intersect(intersect(*(by_key[k]["before"][62017] for k in chosen[:2])),
                            by_key[chosen[2]]["before"][62017])
    shared_after=intersect(intersect(*(by_key[k]["after"][62017] for k in chosen[:2])),
                           by_key[chosen[2]]["after"][62017])
    need(intersect(shared_before,[carried[62017]]) == [carried[62017]]
         and shared_after==[(1177869763969,1369261248577)] and count(shared_after)==685815,
         "named three-key join differs")
    opposite=by_key[(1649,1)]["after"]
    need(set(opposite)=={25841} and not intersect(shared_after,opposite[25841])
         and max(shared_after[0][0],opposite[25841][0][0])<=
             min(shared_after[0][1],opposite[25841][0][1]),
         "numerically overlapping opposite sign must have disjoint CRT classes")
    same_class_far=max(by_key[(55969,1)]["after"][62017])
    need(same_class_far[0]%D==62017 and not join(same_class_far,shared_after[0])
         and same_class_far[0]>shared_after[0][1],
         "same-class but separate interval control")
    def size(w,side):
        return sum(count(v) for v in w[side].values())
    affected=[k for k,v in by_key.items() if size(v,"before")>size(v,"after")]
    direct=sum(n for p in prior_reuse for _,n in p["by_key"])
    net=sum(t["before_incidence"]-t["after_incidence"] for t in tables)
    need(net>=direct and len(affected)==35,
         "projection reduction conservation")
    covered_near=[k for k,v in by_key.items() if any(
        c in carried and intersect(xs,[carried[c]]) for c,xs in v["before"].items())]
    return dict(receiver=tags[0],j=1,anchors=tags,live_keys=len(live),owner31_keys=len(by_key),
                non31_only=[k for k in live if k not in by_key],typed_rows={str(k):v for k,v in role_count.items()},
                gate17_depths=dict(gate_depth),classes=tables,prior_reuse=prior_reuse,
                by_key=[[list(k),v] for k,v in sorted(by_key.items())],
                before_total=sum(t["before_incidence"] for t in tables),
                after_total=sum(t["after_incidence"] for t in tables),
                retile_saving=sum(t["retile_saving"] for t in tables),
                covered_near=covered_near,triple_control=dict(
                    keys=chosen,residue=62017,prior_unit=carried[62017],
                    fresh=shared_after,terms=count(shared_after),
                    separate_minus_key=(1649,1),separate_minus_residue=25841,
                    same_class_far=same_class_far),
                affected=affected,removed_incidence=net,
                directly_covered=direct,companion_floor_removed=net-direct,
                triples=triples,cut_empty=new_empty,
                completed_by_prior=moved_rows,new_closed_keys=would_close,
                no_intersection=[bad[0],bad[1],bad[2],62017,carried[62017]],
                detailed_sha256=digest(canonical(full_details)))

if __name__=="__main__":
    need(len(sys.argv)==7, "see verifier docstring")
    display=run(*map(Path,sys.argv[1:]))
    # Canonical receipt keeps each key's exact independently mergeable intervals.
    print(canonical(display).decode(),end="")
