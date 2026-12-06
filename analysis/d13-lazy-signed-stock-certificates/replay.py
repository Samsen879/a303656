#!/usr/bin/env python3
"""D13 lazy exact stock support and failed-height certificates."""
from ast import literal_eval
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv, stderr

LIST_ENGINE_SHA="116eaa7fd1ee05c9d0b1f3e023502c437df09a578f31c4c44c745d4891fc3ee5"


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return sha256(data).hexdigest()


def integer_pin(n):
    return digest(format(n,"x").encode("ascii"))


def encoded(value):
    return dumps(value,sort_keys=True,separators=(",",":")).encode("ascii")


def read_pinned(file, sha):
    data=Path(file).read_bytes()
    need(digest(data)==sha,"source pin "+Path(file).name)
    return data


@dataclass(frozen=True,slots=True)
class Fork:
    arcs: tuple
    count: int
    low: int
    high: int


@dataclass(frozen=True,slots=True)
class Ref:
    scale: int
    mask: int
    fork: Fork | None = None

    @property
    def count(self):
        return 1 if self.fork is None else self.fork.count

    @property
    def low(self):
        return self.scale if self.fork is None else self.scale*self.fork.low

    @property
    def high(self):
        return self.scale if self.fork is None else self.scale*self.fork.high

    def children(self):
        need(self.fork is not None,"nontrivial support required")
        for arc in self.fork.arcs:
            need(self.mask&arc.mask==0,"overlapping owner provenance")
            yield Ref(self.scale*arc.scale,self.mask|arc.mask,arc.fork)


def bucket_dag(owners,modulus):
    level={(0,1):Ref(1,0)}
    sizes=[]
    forks=0
    for bit,C,w in owners:
        next_level={}
        for (d,r),ref in level.items():
            next_level.setdefault((d,r),[]).append(ref)
            use=Ref(C*ref.scale,ref.mask|(1<<bit),ref.fork)
            next_level.setdefault((d+w,r*C%modulus),[]).append(use)
        level={}
        for addr,arcs in next_level.items():
            need(1<=len(arcs)<=2,"unique predecessor for each take/leave decision")
            if len(arcs)==1:
                level[addr]=arcs[0]
            else:
                fork=Fork(tuple(arcs),sum(x.count for x in arcs),min(x.low for x in arcs),
                          max(x.high for x in arcs))
                level[addr]=Ref(1,0,fork)
                forks+=1
        sizes.append(len(level))
    need(sum(x.count for x in level.values())==2**len(owners),"half stock count conservation")
    return level,{"layer_buckets":sizes,"forks_created":forks}


def extremizer(ref, upper):
    while ref.fork is not None:
        expected=ref.high if upper else ref.low
        ref=next(c for c in ref.children() if (c.high if upper else c.low)==expected)
    return ref.scale,ref.mask


def witnesses(ref):
    if ref.fork is None:
        yield ref.scale,ref.mask
    else:
        for node in ref.children():
            yield from witnesses(node)


def certificate(left, right, lo, hi):
    """Return a disjoint frontier and the live rectangles; no leaf words emitted."""
    frontier=[]
    live=[]
    visited=0

    def visit(A,B,path):
        nonlocal visited
        visited+=1
        u,v=A.low*B.low,A.high*B.high
        n=A.count*B.count
        if v<lo:
            state="below"
        elif u>hi:
            state="above"
        elif lo<=u<=v<=hi:
            state="inside"
            live.append((A,B))
        else:
            need(n>1,"unclassifiable singleton")
            if A.count>=B.count:
                for i,child in enumerate(A.children()):
                    visit(child,B,path+str(i))
            else:
                for i,child in enumerate(B.children()):
                    visit(A,child,path+str(i))
            return
        frontier.append([path,state,n,integer_pin(u),integer_pin(v)])

    visit(left,right,"")
    return frontier,live,visited


def verify_certificate(A,B,lo,hi,frontier):
    """Read only the declared branches; reject missing, duplicate and changed bounds."""
    remaining={row[0]:row for row in frontier}
    need(len(remaining)==len(frontier),"duplicate failed-height leaf")
    prefixes={path[:i] for path in remaining for i in range(len(path))}
    todo=[("",A,B)]
    mass={"below":0,"above":0,"inside":0}
    while todo:
        path,l,r=todo.pop()
        if path not in remaining:
            need(l.count*r.count>1 and path in prefixes,
                 "missing certificate branch")
            if l.count>=r.count:
                todo.extend((path+str(i),c,r) for i,c in enumerate(l.children()))
            else:
                todo.extend((path+str(i),l,c) for i,c in enumerate(r.children()))
            continue
        row=remaining.pop(path)
        low,high=l.low*r.low,l.high*r.high
        state=row[1]
        need({"below":high<lo,"above":low>hi,"inside":lo<=low<=high<=hi}.get(state,False)
             and row[2:]==[l.count*r.count,integer_pin(low),integer_pin(high)],
             "false failed-height premise")
        mass[state]+=row[2]
    need(not remaining and sum(mass.values())==A.count*B.count,"unused or incomplete certificate")
    return mass


def test_reject(action,label):
    try:
        action()
    except ValueError:
        return
    raise ValueError("negative control unexpectedly accepted "+label)


def degrees(E,owners,modes):
    lower=upper=Fraction(1)
    for _,C,w,sign in owners:
        q=Fraction(C,3**w)**sign
        lower*=min(1,q)
        upper*=max(1,q)
    for removed,D,multiplier in modes:
        center,power=0,1
        while power*3<=D:
            center,power=center+1,power*3
        theta=power*multiplier
        need(Fraction(1,8)<theta*lower and theta*upper<6,"signed degree envelope")
        ok=[delta for delta in range(center-1,center+2)
            if delta%2==0 and Fraction(3)**delta*multiplier*lower<Fraction(11,10)
            and Fraction(3)**delta*multiplier*upper>Fraction(9,10)]
        need(len(ok)<=1,"native degree uniqueness")
        yield removed,D,ok[0] if ok else None


def direct_halves(owners,mod):
    """Independent tiny direct comparison, enabled only in --audit."""
    words=[(0,1,1,0)]
    for bit,C,w in owners:
        words += [(d+w,r*C%mod,x*C,m|(1<<bit)) for d,r,x,m in words]
    table={}
    for d,r,x,m in words:
        table.setdefault((d,r),[]).append((x,m))
    return table


def materialize(E,ctx,label,removed,core,P,mask):
    A,A0,S,B,g,j=map(E.__getitem__,("A","A0","S","B","G3","J"))
    chosen=[i for bit,(i,_,_,_) in enumerate(ctx["owners"]) if mask>>bit&1]
    product_at_beta=prod(C for i,C,_,_ in ctx["owners"] if i in chosen)
    need(product_at_beta==P,"reconstructed actual owner word")
    beta=core*P
    alpha=E["exact"](A0,beta)
    for (_,donor,_),p in zip(ctx["donors"],removed):
        need(gcd(beta,donor)==donor//p and alpha%p==0,"actual signed donor transfer")
    need(alpha*beta==A0,"actual complement")
    a,b=(j*alpha,3*beta) if label=="F" else (3*beta,j*alpha)
    d,t,e,k=map(ctx.__getitem__,("d","t","e","k"))
    L,M=b-13*a,b+13*a
    T,V=t-13*d,t+13*d
    l0,l1,t0,t1=ctx["cut"]
    need(a*b==A and d*t==S and e*k==ctx["N"] and l0<=L<=l1 and t0<=t<=t1
         and T>0 and V>0 and M*M-L*L==52*A and V*V-T*T==52*S
         and (3*L+2*T)%26==0 and (3*T-2*L)%26==0 and beta%577 in ctx["addresses"],
         "both directed cuts, Gaussian direction, exact stock and ek=N")
    x,y=(3*L+2*T)//26,(3*T-2*L)//26
    W=(x,y)
    WA=(x+3*a,y-2*a)
    WD=(x+2*d,y+3*d)
    WAD=(WA[0]+2*d,WA[1]+3*d)

    def signed_product(P,Q):
        u,v=P
        r,s=Q
        return 2*(u*r-v*s),2*(u*s+v*r)

    minus=signed_product(W,WAD)
    plus=signed_product(WA,WD)
    U=ctx["U"]
    own=E["exact"](169*(a*a+d*d)+b*b+t*t,26)
    need(sum(q*q for q in minus)==own*own-B*B and sum(q*q for q in plus)==own*own-g*g
         and tuple(p-m for p,m in zip(plus,minus))==(24*a*d,10*a*d),"literal signed Gaussian products")
    fixed_lower=L*L+T*T==26*(U-B)
    fixed_upper=M*M+V*V==26*(U+B)
    need(fixed_lower==fixed_upper==(U==own),"same fixed-U square equation")
    return {"owner_word_hex":format(mask,"x"),"move_to_beta":[i for i,_,_,s in ctx["owners"] if s==1 and i in chosen],
            "move_to_alpha":[i for i,_,_,s in ctx["owners"] if s==-1 and i not in chosen],
            "removed_from_beta":removed,"axis_sha256":list(map(integer_pin,(a,b,d,t))),
            "own_ordinary_height":B<own<=isqrt(2*B*B+25),"original_fixed_U":fixed_lower}


def chart(E,ctx,old,label,full_audit):
    owners=ctx["owners"]
    mod=E["MOD0"]
    lo_beta,hi_beta=ctx["box"]
    need(Fraction(9,10)*ctx["beta"]<lo_beta<=hi_beta<Fraction(11,10)*ctx["beta"],
         "exact directed beta bracket")
    need(old["label"]==label and old["whole_owner_indices"]==[[i,w,s] for i,C,w,s in owners]
         and old["K_sha256"]==integer_pin(ctx["K"]),"same authenticated owner inventory")
    words=[(bit,C,w) for bit,(_,C,w,_) in enumerate(owners)]
    middle=len(words)//2
    left,setup_l=bucket_dag(words[:middle],mod)
    right,setup_r=bucket_dag(words[middle:],mod)
    if full_audit:
        literal_l,literal_r=direct_halves(words[:middle],mod),direct_halves(words[middle:],mod)
    P0=prod(C for _,C,w,s in owners if s==-1)
    D0=sum(w for _,C,w,s in owners if s==-1)
    frozen=E["exact"](ctx["beta"],P0)
    modes=E["donor_modes"]()
    all_pairs=boxes=visited=refinements=direct_checked=0
    counts={"below":0,"above":0,"inside":0}
    receipts=[]
    hits=[]
    ran_negative=False
    for (removed,D,degree),old_mode in zip(degrees(E,owners,modes),old["modes"],strict=True):
        need(list(removed)==old_mode["removed"] and degree==old_mode["degree"],"literal mode and degree")
        if degree is None:
            continue
        core=E["exact"](frozen,D)
        lo,hi=E["ceil"](lo_beta,core),hi_beta//core
        dir13=P0*D%13
        allowed=[dir13+13*((b*pow(core,-1,577)-dir13)*pow(13,-1,577)%577)
                 for b in ctx["addresses"]]
        mode_pairs=mode_cells=0
        for lk,A in sorted(left.items()):
            d,r=lk
            for address in allowed:
                rk=(D0+degree-d,address*pow(r,-1,mod)%mod)
                B=right.get(rk)
                if B is None:
                    continue
                mode_pairs+=A.count*B.count
                mode_cells+=1
                nodes,live,n=certificate(A,B,lo,hi)
                tally=verify_certificate(A,B,lo,hi,nodes)
                for key,value in tally.items():
                    counts[key]+=value
                visited+=n
                refinements+=int(n>1)
                boxes+=1
                receipts.append({"mode":removed,"left_key":lk,"right_key":rk,"target":address,
                                 "frontier":nodes,"pair_count":A.count*B.count})
                if not ran_negative and n>1:
                    test_reject(lambda:verify_certificate(A,B,lo,hi,nodes[:-1]),"omit real leaf")
                    test_reject(lambda:verify_certificate(A,B,lo,hi,nodes+nodes[-1:]),"duplicate real leaf")
                    bad=[row.copy() for row in nodes]
                    bad[0][3]="0"*64
                    test_reject(lambda:verify_certificate(A,B,lo,hi,bad),"mutate attained bound")
                    ran_negative=True
                current=[]
                for L,R in live:
                    for x,i in witnesses(L):
                        for y,j in witnesses(R):
                            need(i&j==0 and lo<=x*y<=hi,"exact live stock pair")
                            P,mask=x*y,i|j
                            current.append((P,mask))
                            hit=materialize(E,ctx,label,removed,core,P,mask)
                            hit["raw_product_address"]=address
                            hits.append(hit)
                if full_audit:
                    ls,rs=literal_l[lk],literal_r[rk]
                    need(len(ls)==A.count and len(rs)==B.count,"independent half count")
                    need(extremizer(A,False) in ls and extremizer(A,True) in ls
                         and extremizer(B,False) in rs and extremizer(B,True) in rs,
                         "extremal signed provenance")
                    need(A.low==min(x for x,_ in ls) and A.high==max(x for x,_ in ls)
                         and B.low==min(y for y,_ in rs) and B.high==max(y for y,_ in rs),
                         "attainable extrema from independent stock words")
                    baseline=[]
                    for (x,i),(y,j) in product(ls,rs):
                        direct_checked+=1
                        P,mask=x*y,i|j
                        beta=core*P
                        alpha=E["exact"](E["A0"],beta)
                        L=3*beta-13*E["J"]*alpha if label=="F" else E["J"]*alpha-39*beta
                        if ctx["cut"][0]<=L<=ctx["cut"][1]:
                            baseline.append((P,mask))
                    need(sorted(current)==sorted(baseline),"independent original-L exact support")
        expected=old_mode["stage_577"]
        need(mode_cells==expected["cells"] and mode_pairs==expected["represented_pairs"],
             "all original compatible cells")
        all_pairs+=mode_pairs
    need(sum(counts.values())==all_pairs and counts["inside"]==len(hits),"signed scope conservation")
    need(all(not h["original_fixed_U"] for h in hits),"no fixed-U witness in declared charts")
    need(len(set((tuple(x["removed_from_beta"]),x["owner_word_hex"]) for x in hits))==len(hits),
         "traversal never duplicates signed words")
    return {"slot":label,"half_setup":[setup_l,setup_r],"compatible_cells":boxes,
            "root_assignment_count":all_pairs,"visited_boxes":visited,"refined_cells":refinements,
            "retired_or_live_stock_counts":counts,"whole_axis_reconstructions":len(hits),
            "exact_geometric_hits":hits,"original_endpoint_sha256":list(map(integer_pin,ctx["cut"])),
            "e_k_N_sha256":list(map(integer_pin,(ctx["e"],ctx["k"],ctx["N"]))),
            "negative_controls_exercised":ran_negative,"certificate_cells":receipts},direct_checked


def order_control():
    small=(3,5,7,11,13,17,19)
    S=prod(small)
    large=2*S+1
    target=S+2
    base=Ref(1,0)
    results=[]
    for order in ((large,*small),(*small,large)):
        owners=[(i,C,0) for i,C in enumerate(order)]
        table,_=bucket_dag(owners,2)
        root=table[(0,1)]
        proof,live,n=certificate(root,base,target,target)
        tally=verify_certificate(root,base,target,target,proof)
        need(not live and tally=={"below":128,"above":128,"inside":0},
             "synthetic true support with no hits")
        results.append((n,len(proof)))
    need(results==[(511,256),(3,2)],"exact adverse split-order cost")
    return {"assignments":256,"visited_and_certificate_leaves_large_first":results[0],
            "visited_and_certificate_leaves_large_last":results[1]}


def main(paths,full_audit):
    list_path,old_path,old_receipt,axes,bridge,phase,up,stock=map(Path,paths)
    read_pinned(list_path,LIST_ENGINE_SHA)
    L=run_path(str(list_path))
    read_pinned(old_path,L["ENGINE_SHA"])
    read_pinned(old_path.with_name("sources.json"),L["PINS_SHA"])
    previous=loads(read_pinned(old_receipt,L["PREVIOUS_SHA"]))
    E=run_path(str(old_path))
    E["pin"]("phase",phase)
    P=run_path(str(phase))
    ax=loads(E["pin"]("axes",axes))
    br=loads(E["pin"]("bridge",bridge))
    up_data=loads(E["pin"]("upstream_receipt",up))
    stock_data=[int(x,16)**e for x,e in literal_eval(E["pin"]("stock",stock).decode("ascii"))]
    result=[]
    audited=0
    for i,label in enumerate(("F","G")):
        ctx=L["seed_inputs"](E,P,ax,br,stock_data,up_data,label)
        row,n=chart(E,ctx,previous["labels"][i],label,full_audit)
        result.append(row)
        audited+=n
    need(sum(x["root_assignment_count"] for x in result)==82
         and sum(x["whole_axis_reconstructions"] for x in result)==8,"complete native cost comparison")
    if full_audit:
        need(audited==82,"independent bounded full baseline")
        print("AUDIT_82_LITERAL_ASSIGNMENTS_AGREE",file=stderr)
    print(encoded({"prior_receipt_sha256":L["PREVIOUS_SHA"],"labels":result,
                   "synthetic_split_order_control":order_control()}).decode("ascii"))


if __name__=="__main__":
    args=argv[1:]
    audit=bool(args and args[0]=="--audit")
    if audit:
        args=args[1:]
    if len(args)!=8:
        raise SystemExit("usage: replay.py [--audit] INTERVAL_REPLAY PREVIOUS_REPLAY PREVIOUS_RECEIPT AXES BRIDGE PHASE UPSTREAM STOCK")
    main(args,audit)
