#!/usr/bin/env python3
"""Positive-depth, variable-plus replay at actual receiver tag 337744603."""
from ast import literal_eval
from hashlib import sha256,sha1
from itertools import product
from json import dumps,loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv,stderr

AXES_SHA="9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
AXES_BLOB="08803af8305d7f7917a19729838fd394c43eda70"
PHASE_SHA="302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
PHASE_BLOB="e85e328f1bcddcdcb90921cb0ca5321649f68dec"
STOCK_SHA="5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
STOCK_BLOB="c8f959b80ef76d16674253bab3a9664d87db6e0a"
LAZY_SHA="9cb6bb05a11e579e05d720a4a299a5946130e392727dc9dc37a2b0ed4e4c6f2e"
P=577
MOD=13*P
B=3**92378
G3=3**22610
A,S=(B-G3)//2,(B+G3)//2
U_MAX=isqrt(2*B*B+25)
TAU=1431
EXPONENTS=(20748,45220,13260,184756,15708,20020,12540)
MARKERS=(73,1181,29,5501,53,956353,5301533)
INERT=(7,11,19,23,31,101399)


def need(ok,label):
    if not ok:
        raise ValueError(label)


def bytes_pin(file,digest,blob=None):
    data=Path(file).read_bytes()
    need(sha256(data).hexdigest()==digest,"SHA-256 "+Path(file).name)
    if blob is not None:
        need(sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==blob,"Git blob "+Path(file).name)
    return data


def hexhash(x):
    return sha256(format(x,"x").encode()).hexdigest()


def canon(x):
    return dumps(x,separators=(",",":"),sort_keys=True).encode("ascii")


def exact(x,q):
    u,r=divmod(x,q)
    need(r==0,"original nonintegral quotient")
    return u


def ceil(x,q):
    return -((-x)//q)


def signed_cuts(L,c):
    tmax=isqrt(26*(U_MAX-B)-L*L)
    need(tmax>=1 and L!=0,"nonempty positive-T chart")

    def rounded(T,sign,den,up):
        q=T*T+52*S
        r=isqrt(q)
        numerator=r+sign*T
        return ceil(numerator+int(r*r!=q),den) if up else numerator//den

    e0=rounded(tmax,-1,26*c,True)
    e1=rounded(1,-1,26*c,False)
    t0=rounded(1,1,2,True)
    t1=rounded(tmax,1,2,False)

    def sign_e(e,T):
        d=c*e
        return S-13*d*d-T*d

    def sign_t(t,T):
        return t*t-13*S-T*t

    need(1<e0<=e1 and 1<t0<=t1
         and sign_e(e0-1,tmax)>0>=sign_e(e0,tmax)
         and sign_e(e1,1)>=0>sign_e(e1+1,1)
         and sign_t(t0-1,1)<0<=sign_t(t0,1)
         and sign_t(t1,tmax)<=0<sign_t(t1+1,tmax),"all four original directed endpoint roundings")
    return tmax,(e0,e1),(t0,t1)


def chart_addresses(c,h,N,core,d,U0,a,b,e0,i):
    # d with coefficient c and t with coefficient h. Exactly one contains 577.
    scale=core*P**i
    e13=e0*pow(scale,-1,13)%13
    if i==0:
        one=e0*pow(core,-1,P)%P
    else:
        one=h*(N//P)*pow(13*d*core,-1,P)%P
    formula=sorted(e13+13*((r-e13)*pow(13,-1,P)%P) for r in (one,-one))
    # Independent finite field read of the original trace and coordinate gate.
    direct=[]
    target=(26*U0-169*a*a-b*b)%P
    for r in range(1,MOD):
        if gcd(r,MOD)!=1:
            continue
        e=scale*r
        t13=h*N*pow(e,-1,13)%13
        if t13!=5*b%13:
            continue
        dd,tt=(c*e,0) if i==0 else (0,h*(N//P)*pow(core*r,-1,P))
        if (169*dd*dd+tt*tt)%P==target:
            direct.append(r)
    need(formula==direct and len(formula)==2,"both authentic normalized congruence formulas")
    return formula


def rows(U):
    out=[]
    for j,p in enumerate(MARKERS,1):
        ok=True
        square=pow(U,2,p*p)
        for i,e in enumerate(EXPONENTS,1):
            square_diff=(square-pow(3,e,p*p))%(p*p)
            wanted=(i&j).bit_count()%2
            ok &= square_diff!=0 and (square_diff%p==0)==bool(wanted)
        if ok:
            out.append(p)
    inert=all((pow(U,2,p)-pow(3,e,p))%p for e in EXPONENTS for p in INERT)
    return out,inert


def terminal(mask,i,c,h,core,X,N,a,b,U0,Tmax,ebox,tbox,owned):
    e=core*P**i*X
    k=exact(N,e)
    d,t=c*e,h*k
    need(ebox[0]<=e<=ebox[1] and tbox[0]<=t<=tbox[1] and e*k==N and d*t==S and a*b==A,
         "both exact directed windows and literal ek=N")
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    need(L<0 and 1<=T<=Tmax and V>T and T*T+52*S==V*V
         and (M-L)*(M+L)==52*A,"original signs and two square differences")
    x=exact(3*L+2*T,26)
    y=exact(3*T-2*L,26)
    W0=(x,y)
    W1=(x+3*a,y-2*a)
    W2=(x+2*d,y+3*d)
    W3=(x+3*a+2*d,y-2*a+3*d)
    U=exact(169*(a*a+d*d)+b*b+t*t,26)

    def norm(z):
        return z[0]*z[0]+z[1]*z[1]

    def twice(z,w):
        return (2*(z[0]*w[0]-z[1]*w[1]),2*(z[0]*w[1]+z[1]*w[0]))

    minus,plus=twice(W0,W3),twice(W1,W2)
    need(B<U<=U_MAX and (U%64,U%3)==(27,2)
         and tuple(2*norm(w) for w in (W0,W1,W2,W3))==(U-B,U-G3,U+G3,U+B)
         and (norm(minus),norm(plus))==(U*U-B*B,U*U-G3*G3)
         and tuple(v-u for u,v in zip(minus,plus))==(24*a*d,10*a*d),
         "literal orientation and both signed Gaussian norms")
    fixed=(U==U0)
    need(fixed==(L*L+T*T==26*(U0-B))==(M*M+V*V==26*(U0+B)),
         "fixed receiver original square gates")
    chosen=[j for j,factor in owned if mask>>j&1]
    need(X==prod(factor for j,factor in owned if j in chosen),"literal signed stock word")
    passed,inert=rows(U)
    return {"mode_577_to_e":bool(i),"whole_indices_to_e":chosen,"e_k_sha256":list(map(hexhash,(e,k))),
            "U_sha256":hexhash(U),"tag":U%2**32,"rows":passed,"all_42_inert":inert,"fixed_U":fixed}


def solve_phase(D,i,left,right,axes,stock_args,full_audit):
    c,h,N,core,a,b,e0,d0,U0,Tmax,ebox,tbox,owned=axes
    scale=core*P**i
    lo,hi=ceil(ebox[0],scale),ebox[1]//scale
    need(lo<=hi,"nonempty physical product window")
    allowed=chart_addresses(c,h,N,core,d0,U0,a,b,e0,i)
    receipts=sha256()
    total_cells=total_pairs=visits=0
    counts={"below":0,"above":0,"inside":0}
    hits=[]
    certified=set()
    negative=None
    for (_,r),l in sorted(left.items()):
        for address in allowed:
            s=address*pow(r,-1,MOD)%MOD
            rr=right.get((0,s))
            if rr is None:
                continue
            total_cells+=1
            total_pairs+=l.count*rr.count
            frontier,live,n=D["certificate"](l,rr,lo,hi)
            ledger=D["verify_certificate"](l,rr,lo,hi,frontier)
            visits+=n
            for label,n0 in ledger.items():
                counts[label]+=n0
            receipts.update(canon([r,s,address,frontier])+b"\n")
            if negative is None and n>1:
                D["test_reject"](lambda:D["verify_certificate"](l,rr,lo,hi,frontier[:-1]),
                                  "omit real subtree inside this 577 mode")
                negative=[r,s,address]
            for a0,b0 in live:
                for x,m in D["witnesses"](a0):
                    for y,nm in D["witnesses"](b0):
                        X=x*y
                        mask=m|nm
                        need(m&nm==0 and lo<=X<=hi and X%MOD==address and mask not in certified,
                             "exact lazy stock witness at matching key")
                        certified.add(mask)
                        hit=terminal(mask,i,c,h,core,X,N,a,b,U0,Tmax,ebox,tbox,owned)
                        hit["raw_product_crt_address"]=address
                        hits.append(hit)
    need(total_pairs==sum(counts.values()) and counts["inside"]==len(hits) and negative is not None,
         "entire native support and omission control")
    if full_audit:
        audit_l,audit_r=stock_args
        baseline=set()
        true_ledger={"below":0,"above":0,"inside":0}
        for (_,r),L in audit_l.items():
            for target in allowed:
                R=audit_r.get((0,target*pow(r,-1,MOD)%MOD),())
                for (x,m),(y,n) in product(L,R):
                    p=x*y
                    v="below" if p<lo else "above" if p>hi else "inside"
                    true_ledger[v]+=1
                    if v=="inside":
                        need(m|n not in baseline,"scalar baseline duplicate word")
                        baseline.add(m|n)
        need(true_ledger==counts and baseline==certified,
             "independent complete discrete paired support")
    return {"put_577_into_e":bool(i),"allowed_crt":allowed,"physical_product_cut_sha256":list(map(hexhash,(lo,hi))),
            "compatible_cells":total_cells,"represented_assignments":total_pairs,"visited_boxes":visits,
            "stock_counts":counts,"cold_certificate_stream_sha256":receipts.hexdigest(),
            "omission_control":negative,"whole_axis_reconstructions":len(hits),"physical_candidates":hits}


def main(paths,full_audit):
    ax,phase,stk,lazy=paths
    axes=loads(bytes_pin(ax,AXES_SHA,AXES_BLOB))
    bytes_pin(phase,PHASE_SHA,PHASE_BLOB)
    stock=[int(v,16)**n for v,n in literal_eval(bytes_pin(stk,STOCK_SHA,STOCK_BLOB).decode("ascii"))]
    bytes_pin(lazy,LAZY_SHA)
    Q=run_path(phase)
    D=run_path(lazy)
    U,L,M,T,V,d,t,a,b=Q["anchor"](axes[1],A,S,B,G3)
    F=Q["cyclo"](15504)
    G=exact(Q["cyclo"](139536),5302369)
    N=exact(S,G3*F*G)
    c=3**(22610-TAU)*F
    h=3**TAU*G
    e,k=exact(d,c),exact(t,h)
    need(e*k==N and c*h*N==S and gcd(F*G,N)==1
         and gcd(N,39)==1 and U%2**32==337744603 and Q["valuation"](a,3)==22610
         and Q["valuation"](d,3)==21179 and Q["valuation"](t,3)==TAU
         and T>0 and S%13!=0 and t%13==1,"genuine F return phase and native negative reflection control")
    need(N%P==0 and N%(P*P)!=0 and gcd(c*h*e,P)==1 and stock[3]==P
         and prod(stock)*G3==S and stock[34]==F and stock[36]==G,"original plus stock and exact nonunit split")
    movers=[(j,stock[j]) for j in range(1,27) if j!=3]
    need(len(movers)==25 and all(X>1 and int(e%X==0)+int(k%X==0)==1 and gcd(X,MOD)==1
                               for _,X in movers)
         and all(gcd(X,Y)==1 for j,X in movers for i,Y in movers if i<j),
         "all 25 genuine disjoint unit owner choices")
    e_ids=[j for j,X in movers if e%X==0]
    core=exact(e,prod(X for j,X in movers if j in e_ids))
    inventory=prod(X for _,X in movers)*P
    exact(N,core*inventory)
    Tmax,ebox,tbox=signed_cuts(L,c)
    need(1<=T<=Tmax and ebox[0]<=e<=ebox[1] and tbox[0]<=t<=tbox[1],
         "both directed actual anchor endpoints")
    words=[(i,X,0) for i,X in movers]
    split=len(words)//2
    left,ls=D["bucket_dag"](words[:split],MOD)
    right,rs=D["bucket_dag"](words[split:],MOD)
    direct=None
    if full_audit:
        direct=(D["direct_halves"](words[:split],MOD),D["direct_halves"](words[split:],MOD))
    result=[solve_phase(D,i,left,right,(c,h,N,core,a,b,e,d,U,Tmax,ebox,tbox,movers),direct,full_audit)
            for i in (0,1)]
    observed=[(q["represented_assignments"],q["stock_counts"]["below"],q["stock_counts"]["above"],
               q["stock_counts"]["inside"]) for q in result]
    need(observed==[(9685,8483,1192,10),(9761,8443,1299,19)]
         and set(result[0]["allowed_crt"]).isdisjoint(result[1]["allowed_crt"]),
         "native complete allocation cut and nonunit branch separation")
    candidates=[j for q in result for j in q["physical_candidates"]]
    fixed=[j for j in candidates if j["fixed_U"]]
    need(len(fixed)==1 and fixed[0]["whole_indices_to_e"]==e_ids
         and fixed[0]["rows"]==list(MARKERS) and fixed[0]["all_42_inert"],
         "actual exact P6 witness, not a merely local hit")
    controls=[j for j in result[1]["physical_candidates"] if j["all_42_inert"]]
    need(len(controls)==6 and all(not j["fixed_U"] for j in controls),
         "actual native nonunit-branch inert controls")
    if full_audit:
        print("AUDIT_19446_ACTUAL_STOCK_ASSIGNMENTS_AGREE",file=stderr)
    print(canon({"receiver_tag":337744603,"native_phase":{"label":"F","tau":TAU,"v3_a":22610,"v3_d":21179},
          "full_unprojected_stock_assignments":1<<26,"unit_source_order":[j for j,_ in movers],
          "anchor_whole_indices_to_e":e_ids,"directed_cut_sha256":{"L":hexhash(L),"T":list(map(hexhash,(1,Tmax))),
              "e":list(map(hexhash,ebox)),"t":list(map(hexhash,tbox))},"literal_N_sha256":hexhash(N),
          "opposite_signed_exact_energy_nonintegral_remainder_13":t%13,
          "half_setup":[ls,rs],"native_moved_577_inert_control":controls[0],"modes":result}).decode("ascii"))


if __name__=="__main__":
    args=argv[1:]
    audit=args[:1]==["--audit"]
    if audit:
        args=args[1:]
    if len(args)!=4:
        raise SystemExit("usage: replay.py [--audit] AXES PHASE COMPACT_STOCK LAZY_REPLAY")
    main(args,audit)
