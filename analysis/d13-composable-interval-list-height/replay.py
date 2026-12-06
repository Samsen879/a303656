#!/usr/bin/env python3
"""Exact positive interval lists and a pinned D=13 fixed-U gap replay."""

from fractions import Fraction
from hashlib import sha256
from heapq import merge
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv
from ast import literal_eval

ENGINE_SHA = "446d1072a6d3e6cdc69c8e3d5b09bc94076c9fa2040a08d98cbcfb29a40db051"
PREVIOUS_SHA = "1072540e7148a05fa669cb4d767e07a6cdedb01eb5278a8344637a90e8418d64"
PINS_SHA = "944e59c69dc1da238366e11247d248979f29043fcf483df99d60aacba8d7bc75"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def canonical(pieces):
    """Combine sorted closed intervals, including touching endpoint equality."""
    result = []
    for lo, hi in pieces:
        require(0 < lo <= hi, "invalid positive interval")
        if result and lo <= result[-1][1]:
            if hi > result[-1][1]:
                result[-1] = (result[-1][0], hi)
        else:
            result.append((lo, hi))
    return tuple(result)


def gap_index(B):
    n = 1
    while n < len(B):
        n *= 2
    tree = [0] * (2 * n)
    for j in range(len(B)-1):
        tree[n+j] = Fraction(B[j+1][0], B[j][1])
    for j in range(n-1, 0, -1):
        tree[j] = max(tree[2*j], tree[2*j+1])
    return tree, n


def first_gap(tree, n, start, stop, width):
    def first(k, lo, hi):
        if hi <= start or stop <= lo or tree[k] <= width:
            return None
        if hi - lo == 1:
            return lo
        mid = (lo + hi) // 2
        found = first(2*k, lo, mid)
        return first(2*k+1, mid, hi) if found is None else found
    return first(1, 0, n)


def cover_product(A, B):
    """Canonical interval product plus the actual number of streamed row runs."""
    if not A or not B:
        return (), 0
    tree, n = gap_index(B)
    runs = 0

    def row(a, b):
        nonlocal runs
        i = 0
        width = Fraction(b, a)
        while i < len(B):
            gap = first_gap(tree, n, i, len(B)-1, width)
            j = len(B)-1 if gap is None else gap
            runs += 1
            yield a*B[i][0], b*B[j][1]
            i = j + 1

    answer = canonical(merge(*(row(a,b) for a,b in A)))
    return answer, runs


def window_pair_count(A, B, lo, hi):
    """Count unmerged Cartesian component pairs whose product hits [lo, hi]."""
    last_below = last_not_above = len(B)-1
    checks = hits = 0
    for a,b in A:
        while last_below >= 0:
            checks += 1
            if b*B[last_below][1] < lo:
                break
            last_below -= 1
        while last_not_above >= 0:
            checks += 1
            if a*B[last_not_above][0] <= hi:
                break
            last_not_above -= 1
        hits += max(0, last_not_above-last_below)
    return hits, checks


def keyed_product(A, B, modulus):
    output = {}
    for (d,r),a in A.items():
        for (e,s),b in B.items():
            new, _ = cover_product(a,b)
            output.setdefault((d+e,r*s%modulus), []).append(new)
    return {key: canonical(merge(*pieces)) for key,pieces in output.items()}


def brackets(tables, modulus):
    if len(tables) == 1:
        yield tables[0]
        return
    for n in range(1, len(tables)):
        for left in brackets(tables[:n], modulus):
            for right in brackets(tables[n:], modulus):
                yield keyed_product(left,right,modulus)


def inverse_cover(target, suffix):
    lo, hi = target
    return canonical(sorted((Fraction(lo,h),Fraction(hi,l)) for l,h in suffix))


def sha(data):
    return sha256(data).hexdigest()


def check_pin(path, expected):
    data = Path(path).read_bytes()
    require(sha(data) == expected, "SHA-256 " + Path(path).name)
    return data


def subset_words(choices, mod):
    """Exact independent half-support, used only for the selected fixture."""
    rows = [(0,1,1)]
    for _,C,w,_ in choices:
        rows += [(d+w,r*C%mod,x*C) for d,r,x in rows]
    out = {}
    for d,r,x in rows:
        out.setdefault((d,r), []).append(x)
    return {key:tuple(sorted(values)) for key,values in out.items()}


def seed_inputs(E, phase, axes, bridge, stock, upstream, label):
    A,S,B,g,j,A0 = (E[k] for k in ("A","S","B","G3","J","A0"))
    U,_,_,_,_,_,_,a,b = phase["anchor"](axes[0],A,S,B,g)
    require(E["hx"](U)==upstream["U_h"] and U%2**32==1694572635
            and U%64==27 and U%3==2 and B<U<=isqrt(2*B*B+25),
            "fixed complete receiver, both heads and ordinary height")
    cyc = phase["cyclo"]
    F,G = cyc(15504),E["exact"](cyc(139536),5302369)
    N = E["exact"](S,g*F*G)
    require(prod(stock)*g==S and stock[34]==F and stock[36]==G, "authentic plus owners")
    L0,L1 = (int(x,16) for x in bridge["bridge"])
    beta0 = 26*(U-B)
    t0=phase["bound_t"](beta0-L0*L0,S)[1]
    t1=phase["bound_t"](beta0-L1*L1,S)[0]
    cuts=(L0,L1,t0,t1)
    require({"L":list(map(E["hx"],cuts[:2])),"t":list(map(E["hx"],cuts[2:]))}
            ==upstream["original_cuts"], "all four literal cut endpoints")
    tag,ids,num,den = next(s for s in E["SEEDS"] if s[0]==label)
    K = prod(stock[i] for i in ids)
    z = E["exact"](N,K)
    d,t,e,k = (g*F*z,G*K,z,K) if tag=="F" else (G*K,g*F*z,K,z)
    require(t0<=t<=t1 and t>13*d and d*t==S and e*k==N
            and (tag=="G" or K%96==1),"actual signed axis and stock quotient")
    E["exact"](a,num)
    alpha = E["exact"](E["exact"](b,g),den)*num
    beta = E["exact"](A0,alpha)
    base_a,base_b=(j*alpha,3*beta) if tag=="F" else (3*beta,j*alpha)
    L,T=base_b-13*base_a,t-13*d
    require(L0<=L<=L1 and (3*L+2*T)%26==0 and (3*T-2*L)%26==0,"seed Gaussian")
    donors = [(i,cyc(i),ps) for i,ps in E["PARTIAL"]]
    D0=prod(C for _,C,_ in donors)
    require(all(C==prod(ps) for _,C,ps in donors) and beta%D0==0
            and all(gcd(C,D)==1 for l,(_,C,_) in enumerate(donors) for _,D,_ in donors[:l])
            and alpha%19==beta%19==0 and alpha%361!=0 and beta%361!=0,
            "three literal split donors and frozen 19")
    batches=[]
    for i in range(3,69769):
        if 69768%i or i in (54,18,19):
            continue
        C=cyc(i)
        if gcd(C,26)!=1:
            continue
        sign=-1 if beta%C==0 else 1 if alpha%C==0 else 0
        if sign:
            require(gcd(C,D0)==1 and all(gcd(C,V)==1 for _,V,_,_ in batches),
                    "disjoint movable owners")
            batches.append((i,C,E["phi"](i),sign))
    lo,hi=E["beta_box"](tag,L0,L1)
    # These comparisons independently check all four directed roundings.
    def lb(y):
        return 3*y-13*j*Fraction(A0,y) if tag=="F" else j*Fraction(A0,y)-39*y
    if tag=="F":
        require(lb(lo-1)<L0<=lb(lo) and lb(hi)<=L1<lb(hi+1),"both F integer boundaries")
    else:
        require(lb(lo-1)>L1>=lb(lo) and lb(hi)>=L0>lb(hi+1),"both G integer boundaries")
    require(S%577==0 and gcd(577,26*A)==1,"literal unit field for the trace")
    addresses=E["gate"](U,tag,d,t,577)
    return dict(U=U,N=N,d=d,t=t,e=e,k=k,beta=beta,owners=batches,donors=donors,
                cut=cuts,box=(lo,hi),addresses=addresses,K=K)


def fixture_rows(E, ctx, removed, degree):
    mod = E["MOD0"]
    D=prod(removed)
    owners=ctx["owners"]
    P0=prod(C for i,C,w,s in owners if s==-1)
    target_degree=sum(w for i,C,w,s in owners if s==-1)+degree
    frozen=E["exact"](ctx["beta"],P0)
    core=E["exact"](frozen,D)
    lo,hi=E["ceil"](ctx["box"][0],core),ctx["box"][1]//core
    require(lo<=hi,"nonempty product cut")
    cut=len(owners)//2
    left,right=subset_words(owners[:cut],mod),subset_words(owners[cut:],mod)
    direction=P0*D%13
    required={direction+13*((a*pow(core,-1,577)-direction)*pow(13,-1,577)%577)
              for a in ctx["addresses"]}
    rows=[]
    for key, vals in sorted(left.items()):
        d,r=key
        for z in sorted(required):
            rk=target_degree-d,z*pow(r,-1,mod)%mod
            if rk in right:
                rows.append((z,key,rk,vals,right[rk]))
    return target_degree,core,frozen,(lo,hi),required,rows


def native(E, ctx, prior):
    H = E["hx"]
    mod = E["MOD0"]
    removed=(19441,37,363889)
    degree=24
    owners=ctx["owners"]
    prior_f=prior["labels"][0]
    require(prior_f["label"]=="F" and len(owners)==26
            and [[i,w,s] for i,C,w,s in owners]==prior_f["whole_owner_indices"]
            and list(map(H,ctx["box"]))==prior_f["beta_box_sha256"]
            and H(ctx["K"])==prior_f["K_sha256"], "pinned original F inventory and geometry")
    target_degree,core,frozen,(lo,hi),required,rows=fixture_rows(E,ctx,removed,degree)
    matches=[]
    thin=[]
    left_live={}
    right_live={}
    native_roles=[]
    for z,key,rk,vals,values in rows:
        matches.append((vals[0]*values[0],vals[-1]*values[-1]))
        thin.extend(a*b for a,b in product(vals,values))
        left_live[key]=((vals[0],vals[-1]),)
        right_live[rk]=((values[0],values[-1]),)
        native_roles.append([list(key),list(rk),z,len(vals),len(values)])
    static=canonical(sorted(matches))
    require(len(thin)==len(set(thin))==6 and len(matches)==len(static)==2
            and static[0][1]<lo<=hi<static[1][0],"native strict interval gap")
    certified=[H(static[0][1]),H(lo),H(hi),H(static[1][0])]
    require(certified==prior_f["separated_native_gap"]["gap_endpoint_sha256"],"native gap pin")
    # Use the frozen beta scale in the two half keys and keep each true donor separate.
    half_l={k:tuple((a*frozen,b*frozen) for a,b in pieces) for k,pieces in left_live.items()}
    donor_tables=[{(0,1):((Fraction(1,p),Fraction(1,p)),)} for p in removed]
    leaves=[half_l,right_live,*donor_tables]
    target=(ctx["box"][0],ctx["box"][1])
    beta_at_ends=tuple((core*a,core*b) for a,b in static)
    count=0
    for group_order in (leaves,leaves[::-1],[*donor_tables,half_l,right_live]):
        for out in brackets(group_order,mod):
            cover=canonical(merge(*(out.get((target_degree,r),()) for r in sorted(required))))
            require(cover==beta_at_ends,"native rebracketing including three literal donors")
            hits, _ = window_pair_count(cover,((1,1),),*target)
            require(hits==0 and not any(a<=target[1] and target[0]<=b
                                        for a,b in cover),"all exact interval-list paths reject the cut")
            count+=1
    require(count==42 and beta_at_ends[0][1]<target[0]<=target[1]<beta_at_ends[1][0],
            "coalesced hull accepts the full native cut")
    l0,l1,t0,t1=ctx["cut"]
    A,A0,j,S,B,g=(E[k] for k in ("A","A0","J","S","B","G3"))
    details=[]
    for P in sorted(thin):
        beta=core*P
        alpha=E["exact"](A0,beta)
        require(all(gcd(beta,C)==C//p for (_,C,_),p in zip(ctx["donors"],removed)),
                "actual proper part of each donor")
        a,b,d,t=j*alpha,3*beta,ctx["d"],ctx["t"]
        L,T=b-13*a,t-13*d
        require(a*b==A and d*t==S and ctx["e"]*ctx["k"]==ctx["N"] and t0<=t<=t1
                and T>0 and (3*L+2*T)%26==0 and (3*T-2*L)%26==0
                and beta%577 in ctx["addresses"] and (L<l0 or L>l1),"literal rejected stock tuple")
        own=E["exact"](169*a*a+b*b+169*d*d+t*t,26)
        require(own!=ctx["U"],"projected false acceptance is not fixed-U")
        details.append([H(beta),"below_L" if L<l0 else "above_L",beta%577,B<own<=isqrt(2*B*B+25)])
    return dict(leaf_groups=5,orders=3,binary_trees_checked=count,product_cut_gap=certified,
                matching_rows=native_roles,six_actual_choices=details,exact_interval_components=len(static),
                global_hull_accepts=True,interval_list_accepts=False)


def same_address(E,ctx,prior):
    H=E["hx"]
    G=prior["labels"][1]
    require(G["label"]=="G" and len(ctx["owners"])==27
            and [[i,w,s] for i,C,w,s in ctx["owners"]]==G["whole_owner_indices"]
            and list(map(H,ctx["box"]))==G["beta_box_sha256"]
            and H(ctx["K"])==G["K_sha256"],"pinned original G inventory and geometry")
    removed=(19441,37,363889)
    mod=E["MOD0"]
    r=4343
    _,core,_,(lo,hi),addresses,rows=fixture_rows(E,ctx,removed,24)
    require(r in addresses,"literal same-address CRT")
    support=sorted(tuple(a*b for a,b in product(X,Y)) for z,_,_,X,Y in rows if z==r)
    intervals=canonical(sorted((min(xs),max(xs)) for xs in support))
    require(len(support)==len(intervals)==2 and [len(x) for x in support]==[3,3],
            "two distinct hull pieces for the same original terminal address")
    products={x for xs in support for x in xs}
    require(len(products)==6 and all(x%mod==r and E["A0"]%(core*x)==0 for x in products),
            "exact stock products and same residue")
    in_cut=sum(lo<=x<=hi for x in products)
    require(in_cut==3,"exact native in-cut multiplicity")
    low=max(lo,intervals[0][1]+1)
    high=min(hi,intervals[1][0]-1)
    stride=6*mod
    address=r+mod*((1-r)*pow(mod,-1,6)%6)
    start=low+(address-low)%stride
    require(start+stride<=high and start%mod==r and start%6==1
            and all(b<start or high<a for a,b in intervals),"gap within original physical cut")
    count=1+(high-start)//stride
    beta=core*start
    A0,J,A,B=map(E.__getitem__,("A0","J","A","B"))
    a=3*beta
    b=Fraction(J*A0,beta)
    L=b-13*a
    d,t=ctx["d"],ctx["t"]
    require(a*b==A and ctx["cut"][0]<=L<=ctx["cut"][1]
            and ctx["cut"][2]<=t<=ctx["cut"][3] and ctx["e"]*ctx["k"]==ctx["N"]
            and beta%577 in ctx["addresses"] and A0%beta!=0 and beta%3!=0
            and b.denominator%13!=0 and (t*b.denominator-5*b.numerator)%13==0,
            "relaxed in-cut integer beta with exact CRT, but no actual minus quotient")
    own_energy_num=169*(a*a+d*d)+b*b+t*t
    in_real_height=26*B<own_energy_num<=26*isqrt(2*B*B+25)
    pin=G["stock_and_cuts_577_control"]
    C={i:v for i,v,_,_ in ctx["owners"]}
    attained=prod(C[i] for i in pin["assigned_whole_to_beta"])
    require(attained in products and lo<=attained<=hi
            and H(core*attained)==pin["beta_sha256"],"actual original-stock in-cut control")
    bound97=E["gate"](ctx["U"],"G",d,t,97)
    mask=sum(1<<k for k,(i,_,_,_) in enumerate(ctx["owners"]) if i in pin["assigned_whole_to_beta"])
    observed=E["control"]("G",(attained,mask),core,ctx["owners"],ctx["donors"],removed,ctx["U"],
                          d,t,ctx["e"],ctx["k"],ctx["N"],ctx["cut"],ctx["addresses"],bound97)
    require(observed==pin,"original G literal stock and physical control")
    require(in_real_height,"relaxed G real ordinary height")
    return dict(removed=removed,raw_product_address=r,modulus=mod,native_interval_components=2,
                same_address_discrete_products=6,actual_in_cut_products=in_cut,
                strict_gap_count_bit_length=count.bit_length(),
                strict_gap_count_sha256=H(count),gap_stride=stride,
                gap_first_last_sha256=[H(start),H(start+stride*(count-1))],
                first_gap_beta_sha256=H(beta),first_gap_not_divisor=True,first_gap_in_real_height=in_real_height,
                actual_in_cut_beta_sha256=pin["beta_sha256"],original_ek_N=True)


def controls():
    # Exact 80x100 Cartesian interval product, with 80 row runs and one component.
    A=tuple((8*i,8*i+5) for i in range(1,81))
    B=tuple((1000+3*i,1001+3*i) for i in range(100))
    actual,runs=cover_product(A,B)
    brute=canonical(sorted((a*c,b*d) for a,b in A for c,d in B))
    require(actual==brute==((8000,645*1298),) and runs==80,"run-compressed dense Cartesian control")
    # Equality controls for the closed-endpoint filter.
    C=((2,3),(5,7),(9,10))
    D=((1,2),(4,5))
    windows=((6,6),(7,8),(9,9),(11,11),(50,50),(51,52))
    counts=[]
    for lo,hi in windows:
        direct=sum(a*c<=hi and b*d>=lo for (a,b),(c,d) in product(C,D))
        result,checks=window_pair_count(C,D,lo,hi)
        require(result==direct and checks<=2*(len(C)+len(D)), "linear closed-target count")
        counts.append(result)
    require(inverse_cover((8,9),((1,2),(5,7)))==((Fraction(8,7),Fraction(9,5)),(Fraction(4),Fraction(9))),
            "inverse two-piece exact support")
    return dict(dense_cartesian_pairs=len(A)*len(B),streamed_row_runs=runs,final_components=len(actual),
                exact_equality_window_counts=counts)


def main(paths):
    replay, old_receipt, axes, bridge, phase, up, stock=map(Path,paths)
    check_pin(replay, ENGINE_SHA)
    check_pin(replay.with_name("sources.json"), PINS_SHA)
    previous=loads(check_pin(old_receipt, PREVIOUS_SHA))
    E=run_path(str(replay))
    E["pin"]("phase",phase)
    axes_data=loads(E["pin"]("axes",axes))
    bridge_data=loads(E["pin"]("bridge",bridge))
    phase_data=run_path(str(phase))
    upstream=loads(E["pin"]("upstream_receipt",up))
    stocks=[int(value,16)**e for value,e in literal_eval(E["pin"]("stock",stock).decode("ascii"))]
    f=seed_inputs(E,phase_data,axes_data,bridge_data,stocks,upstream,"F")
    g=seed_inputs(E,phase_data,axes_data,bridge_data,stocks,upstream,"G")
    print(dumps(dict(prior_receipt_sha256=PREVIOUS_SHA,controls=controls(),native=native(E,f,previous),
                     same_address_G=same_address(E,g,previous)),
                sort_keys=True,separators=(",",":")))


if __name__=="__main__":
    if len(argv)!=8:
        raise SystemExit("usage: replay.py PREVIOUS_REPLAY PREVIOUS_RECEIPT AXES BRIDGE PHASE UPSTREAM STOCK")
    main(argv[1:])
