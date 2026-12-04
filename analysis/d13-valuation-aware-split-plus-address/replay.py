#!/usr/bin/env python3
"""Valuation-aware reciprocal address checker and authenticated 17^2 replay."""
from ast import literal_eval
from hashlib import sha256
from itertools import product
from json import dumps,loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv,stderr

RETURN_SHA="4b3acc3df5702d054a1e74ed876e5998cc13d4030ff9a921dfa79e76e9f03381"
Q=17


def need(ok,label):
    if not ok:
        raise ValueError(label)


def exact(n,d):
    v,r=divmod(n,d)
    need(r==0,"inexact integer stock")
    return v


def adic(n,q):
    need(n!=0,"valuation of nonzero integer")
    a=0
    while n%q==0:
        a+=1
        n//=q
    return a,n


def lifts(f,df,q,n):
    """All unit roots modulo q^n, including every singular child."""
    need(n>=1,"positive lifted depth")
    roots=[x for x in range(1,q) if f(x)%q==0]
    modulus=q
    for _ in range(1,n):
        new=[]
        for x in roots:
            value=exact(f(x),modulus)%q
            slope=df(x)%q
            if slope:
                new.append(x+modulus*(-value*pow(slope,-1,q)%q))
            elif value==0:
                new.extend(x+j*modulus for j in range(q))
        roots=new
        modulus*=q
    return sorted(roots)


def model(q,N,c,h,core,s):
    E,N0=adic(N,q)
    need(0<=s<=E and core%q!=0 and N0%core==0,"legal normalized stock")
    i,c0=adic(13*c,q)
    j,h0=adic(h,q)
    return E,N0,i+s,j+E-s,c0*core,h0*exact(N0,core)


def trace_addresses(q,r,N,c,h,core,s,K):
    """Cylinder (depth, allowed unit bases), with owner and normalization data."""
    E,N0,a,b,u,v=model(q,N,c,h,core,s)
    m=2*min(a,b)
    row={"s":s,"q_exp_e_k":[s,E-s],"summand_depths":[2*a,2*b]}
    if K%q**min(r,m):
        return dict(row,case="forced_divisibility_failure",depth=0,roots=[])
    if r<=m:
        return dict(row,case="saturated",depth=0,roots=[0])
    n=r-m
    modulus=q**n
    K0=exact(K,q**m)%modulus
    A=pow(q,2*a-m,modulus)*pow(u,2,modulus)%modulus
    B=pow(q,2*b-m,modulus)*pow(v,2,modulus)%modulus
    kind="balanced" if a==b else "direct" if a<b else "reciprocal"
    AA,BB=(B,A) if kind=="reciprocal" else (A,B)

    def poly(x):
        return AA*x**4-K0*x*x+BB

    def derivative(x):
        return 4*AA*x**3-2*K0*x

    roots=lifts(poly,derivative,q,n)
    if kind=="reciprocal":
        roots=sorted(pow(x,-1,modulus) for x in roots)
    return dict(row,case=kind,depth=n,roots=roots,coefficients=[A,K0,B])


def independent_units(q,r,N,c,h,core,s,K,data):
    """Compare normalized cylinders using the unexpanded two-term trace."""
    _,_,a,b,u,v=model(q,N,c,h,core,s)
    # On a rejected forced divisor every possible trace has the forced divisor.
    if data["case"]=="forced_divisibility_failure":
        need(K%q**min(r,2*a,2*b)!=0,"native forced divisor comparison")
        return
    # Quotient precision is at most r; above this depth the omitted digits are free.
    n=data["depth"]
    if n==0:
        need(r<=min(2*a,2*b) and K%q**r==0 and data["roots"]==[0],
             "whole trace saturated")
        return
    modulus=q**n
    m=r-n
    if modulus<=10000:
        # Small native depths: exhaust all normalized units using the two terms.
        scan=[x for x in range(1,modulus) if x%q
              and (pow(q,2*a-m,modulus)*pow(u,2,modulus)*x*x
                   +pow(q,2*b-m,modulus)*pow(v,2,modulus)*pow(x,-2,modulus)
                   -exact(K,q**m))%modulus==0]
        need(scan==data["roots"],"normalized scalar trace differs from lift")
    else:
        # Independent lift in Y=X^2 and then its square roots.
        A,K0,B=data["coefficients"]
        ys=lifts(lambda y:A*y*y-K0*y+B,lambda y:2*A*y-K0,q,n)
        scan=sorted(x for y in ys for x in lifts(lambda x:x*x-y,lambda x:2*x,q,n))
        need(scan==data["roots"],"squared-address lift differs from quartic lift")


def forward_pair(q,r,N,core,s,X):
    E,N0=adic(N,q)
    need(0<=s<=E and X%q!=0 and core%q!=0 and N0%core==0,"legal unit source")
    mod=q**r
    return q**s*core*X%mod,q**(E-s)*exact(N0,core)*pow(X,-1,mod)%mod


def backward_pair(q,r,N,core,s,e_raw,k_raw):
    """Return one compatible unit cylinder, or None for inconsistent raw addresses."""
    E,N0=adic(N,q)
    need(0<=s<=E and core%q!=0 and N0%core==0,"legal ownership")
    readings=[]
    modulus=q**r
    for power,raw,is_e in ((s,e_raw,True),(E-s,k_raw,False)):
        raw%=modulus
        if power>=r:
            if raw:
                return None
            continue
        if raw%q**power:
            return None
        unit=raw//q**power
        if unit%q==0:
            return None
        depth=r-power
        mod=q**depth
        word=unit*pow(core,-1,mod) if is_e else exact(N0,core)*pow(unit,-1,mod)
        readings.append((depth,word%mod))
    if not readings:
        return (0,0)
    deep,x=max(readings)
    if any(x%q**n!=value for n,value in readings):
        return None
    return deep,x


def check_pair(q,r,N,core,s,X,e,k):
    need(e*k==N and e==q**s*core*X and adic(e,q)[0]==s,
         "actual ek=N and owner word")
    raw=forward_pair(q,r,N,core,s,X)
    need(raw==(e%q**r,k%q**r),"exact forward addresses")
    pair=backward_pair(q,r,N,core,s,*raw)
    need(pair is not None and X%q**pair[0]==pair[1],"exact backward addresses")
    return pair


def terminal(R,axes,s,mask,X,owners,core):
    U,L,c,h,N,a,b,Tmax,ebox,tbox=axes
    e=core*Q**s*X
    k=exact(N,e)
    d,t=c*e,h*k
    A,S,B,G3,U_MAX=map(R.__getitem__,("A","S","B","G3","U_MAX"))
    T,V=t-13*d,t+13*d
    M=b+13*a
    need(a*b==A and L==b-13*a and d*t==S and e*k==N
         and (adic(e,Q)[0],adic(k,Q)[0])==(s,2-s)
         and ebox[0]<=e<=ebox[1] and tbox[0]<=t<=tbox[1]
         and L<0 and 1<=T<=Tmax and V>T and V*V-T*T==52*S and M*M-L*L==52*A,
         "actual stock, return phase, roots and both directed windows")
    x=exact(3*L+2*T,26)
    y=exact(3*T-2*L,26)
    corners=((x,y),(x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d))

    def norm(z):
        return z[0]*z[0]+z[1]*z[1]

    def signed(u,v):
        return (2*(u[0]*v[0]-u[1]*v[1]),2*(u[0]*v[1]+u[1]*v[0]))

    own=exact(169*(a*a+d*d)+b*b+t*t,26)
    minus=signed(corners[0],corners[3])
    plus=signed(corners[1],corners[2])
    need(B<own<=U_MAX and (own%64,own%3)==(27,2)
         and tuple(2*norm(z) for z in corners)==(own-B,own-G3,own+G3,own+B)
         and (norm(minus),norm(plus))==(own*own-B*B,own*own-G3*G3)
         and tuple(p-m for m,p in zip(minus,plus))==(24*a*d,10*a*d),"exact signed Gaussian products")
    fixed=(own==U)
    need(fixed==(L*L+T*T==26*(U-B))==(M*M+V*V==26*(U+B)),"literal fixed-U equations")
    chosen=[j for j,C in owners if mask>>j&1]
    need(X==prod(C for j,C in owners if j in chosen),"selected signed stock word")
    marked,inert=R["rows"](own)
    data={"s":s,"tag":own%2**32,"U_sha256":R["hexhash"](own),
          "chosen_units":chosen,"e_k_sha256":list(map(R["hexhash"],(e,k))),
          "fixed_U":fixed,"rows":marked,"all_42_inert":inert}
    return data,e,k,d,t


def independent_dag(D,scoped,core,mod,addresses,cut,axes,R,owners,full_audit):
    mid=len(scoped)//2
    left,_=D["bucket_dag"](scoped[:mid],mod)
    right,_=D["bucket_dag"](scoped[mid:],mod)
    if full_audit:
        audit_left=D["direct_halves"](scoped[:mid],mod)
        audit_right=D["direct_halves"](scoped[mid:],mod)
    lo,hi=cut
    visits=cells=0
    tally={"below":0,"above":0,"inside":0}
    stream=sha256()
    direct_tally=tally.copy()
    seen=set()
    hits=[]
    omission=None
    K=26*axes[0]-169*axes[5]*axes[5]-axes[6]*axes[6]
    for (_,r),l in sorted(left.items()):
        for a in addresses:
            s=a*pow(r,-1,mod)%mod
            rr=right.get((0,s))
            if rr is None:
                continue
            cells+=1
            proof,live,n=D["certificate"](l,rr,lo,hi)
            visits+=n
            totals=D["verify_certificate"](l,rr,lo,hi,proof)
            if omission is None and n>1:
                D["test_reject"](lambda:D["verify_certificate"](l,rr,lo,hi,proof[:-1]),"real split chart omission")
                omission=[r,s,a]
            for region,value in totals.items():
                tally[region]+=value
            stream.update(R["canon"]([r,s,a,proof])+b"\n")
            found=set()
            for u,v in live:
                for x,i in D["witnesses"](u):
                    for y,j in D["witnesses"](v):
                        X,mask=x*y,i|j
                        need(mask not in seen and X%mod==a and lo<=X<=hi,"real surviving unit word")
                        found.add((X,mask))
                        seen.add(mask)
                        data,e,k,d,t=terminal(R,axes,1,mask,X,owners,core)
                        data["backward_address"]=check_pair(Q,4,axes[4],core,1,X,e,k)
                        K_actual=169*d*d+t*t
                        need((K_actual-K)%Q**4==0,"actual reconstructed depth-four trace")
                        data["trace_matches_at_depth_5"]=(K_actual-K)%Q**5==0
                        hits.append(data)
            if full_audit:
                direct_found=set()
                for (x,i),(y,j) in product(audit_left[(0,r)],audit_right[(0,s)]):
                    X=x*y
                    region="below" if X<lo else "above" if X>hi else "inside"
                    direct_tally[region]+=1
                    if region=="inside":
                        direct_found.add((X,i|j))
                need(found==direct_found,"independent exact signed support")
    if full_audit:
        need(tally==direct_tally,"all actual assignments audited")
    need(tally=={"below":2292,"above":268,"inside":7}
         and cells==1547 and visits==1901 and omission is not None,"complete declared balanced chart")
    need([x["tag"] for x in hits if x["fixed_U"]]==[337744603]
         and [x["tag"] for x in hits if x["trace_matches_at_depth_5"]]==[337744603],
         "unique original receiver and exact depth-five native survivor")
    return {"actual_stock_counts":tally,"compatible_cells":cells,"visited_boxes":visits,
            "certificate_sha256":stream.hexdigest(),"omitted_real_leaf_control":omission,"terminals":hits}


def singular_control():
    sample=trace_addresses(2,6,1,1,1,1,0,170)
    independent_units(2,6,1,1,1,1,0,170,sample)
    need(len(sample["roots"])>4
         and any((4*169*x**3-2*170*x)%2==0 for x in sample["roots"]),
         "synthetic singular binary lift")
    # Both raw addresses are zero at depth two, but the unit part remains free.
    need(backward_pair(3,2,3**4,1,2,0,0)==(0,0),"saturated backward inputs")
    return {"q":2,"modulus":64,"roots":sample["roots"]}


def main(paths,full_audit):
    ax,phase,stk,lazy,prior=paths
    need(sha256(Path(prior).read_bytes()).hexdigest()==RETURN_SHA,"pinned directed-return verifier")
    R=run_path(prior)
    raw=loads(R["bytes_pin"](ax,R["AXES_SHA"],R["AXES_BLOB"]))
    R["bytes_pin"](phase,R["PHASE_SHA"],R["PHASE_BLOB"])
    R["bytes_pin"](lazy,R["LAZY_SHA"])
    stock=[int(v,16)**n for v,n in literal_eval(R["bytes_pin"](stk,R["STOCK_SHA"],R["STOCK_BLOB"]).decode("ascii"))]
    P=run_path(phase)
    D=run_path(lazy)
    A,S,B,g=map(R.__getitem__,("A","S","B","G3"))
    F=P["cyclo"](15504)
    G=exact(P["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    need(prod(stock)*g==S and stock[34]==F and stock[36]==G and stock[0]==Q*Q
         and adic(N,Q)[0]==2 and gcd(N,39)==1 and all(x%Q for x in stock[1:]),
         "authentic 17 square owner, both physical label cofactors and exact N")
    anchor_checks=[]
    context=None
    for i in (0,1):
        U,L,M,T,V,d,t,a,b=P["anchor"](raw[i],A,S,B,g)
        c,h=3**raw[i]["ell"]*F,3**(22610-raw[i]["ell"])*G
        e,k=exact(d,c),exact(t,h)
        Tmax,ebox,tbox=R["signed_cuts"](L,c)
        need(ebox[0]<=e<=ebox[1] and tbox[0]<=t<=tbox[1]
             and (adic(e,Q)[0],adic(k,Q)[0])==(1,1),"published middle-plus directions and full quotient")
        K=26*U-169*a*a-b*b
        status=[]
        for r in (1,2,3,4,5):
            for s in (0,1,2):
                data=trace_addresses(Q,r,N,c,h,1,s,K)
                independent_units(Q,r,N,c,h,1,s,K,data)
                if s==1:
                    check_pair(Q,r,N,1,1,exact(e,Q),e,k)
                    need(exact(e,Q)%Q**data["depth"] in data["roots"],"actual split anchor lift")
                else:
                    need(not data["roots"],"the unsplit owner cannot hit either fixed receiver")
                status.append([r,s,data["case"],data["depth"],len(data["roots"])])
        anchor_checks.append({"tag":U%2**32,"vq_K":adic(K,Q)[0],"modes":status,
                              "endpoints_sha256":list(map(R["hexhash"],(*ebox,*tbox)))})
        if i==1:
            context=(U,L,c,h,N,a,b,Tmax,ebox,tbox)
            e0,k0,d0,t0=e,k,d,t
    need([z["vq_K"] for z in anchor_checks]==[2,3],"actual equal-depth trace cancellation")
    U,L,c,h,N,a,b,Tmax,ebox,tbox=context
    owners=[(i,stock[i]) for i in range(1,22)]
    need(all(gcd(C,13*Q)==1 and int(e0%C==0)+int(k0%C==0)==1 for _,C in owners)
         and all(gcd(X,Y)==1 for i,X in owners for j,Y in owners if i<j),
         "actual independent 21 unit owners")
    core=exact(exact(e0,Q),prod(C for _,C in owners if e0%C==0))
    exact(N,Q**2*core*prod(C for _,C in owners))
    K=26*U-169*a*a-b*b
    trace=trace_addresses(Q,4,N,c,h,core,1,K)
    m=Q**trace["depth"]
    orientation=e0*pow(Q*core,-1,13)%13
    addresses=sorted(orientation+13*((x-orientation)*pow(13,-1,m)%m) for x in trace["roots"])
    need(trace["roots"]==[72,86,203,217] and addresses==[86,203,1373,2673],
         "actual balanced nonunit address table")
    cut=(R["ceil"](ebox[0],Q*core),ebox[1]//(Q*core))
    balanced=independent_dag(D,[(i,C,0) for i,C in owners],core,13*m,addresses,cut,
                             context,R,owners,full_audit)
    controls=[]
    for s,mask,tag in ((0,4169872,3629494363),(2,3657878,2069244635)):
        X=prod(C for i,C in owners if mask>>i&1)
        data,e,k,d,t=terminal(R,context,s,mask,X,owners,core)
        need(not data["fixed_U"] and data["tag"]==tag,"actual opposite ownership control")
        ownK=169*d*d+t*t
        lift=trace_addresses(Q,5,N,c,h,core,s,ownK)
        independent_units(Q,5,N,c,h,core,s,ownK,lift)
        need(lift["case"]==("direct" if s==0 else "reciprocal")
             and X%Q**lift["depth"] in lift["roots"],"own-U exact directed lift")
        data["backward_address"]=check_pair(Q,5,N,core,s,X,e,k)
        smaller=169*d*d if s==0 else t*t
        need(adic(ownK-smaller,Q)[0]==4,"suppressed nonunit term changes the first exposed digit")
        data["first_wrong_drop_term_depth"]=5
        controls.append(data)
    r=4
    qmod=Q**r
    bad_k=k0+26*Q**(r-1)
    bad_t=h*bad_k
    X0=exact(e0,Q*core)
    delta=bad_k-k0
    need(e0*bad_k%qmod==N%qmod and (bad_t*bad_t-t0*t0)%qmod==0
         and tbox[0]<=bad_t<=tbox[1] and (bad_t-t0)%26==0
         and backward_pair(Q,r,N,core,1,e0,bad_k) is None
         and e0*bad_k!=N and adic(delta,Q)[0]==r-1 and adic(bad_k,Q)[0]==1,
         "real raw nonunit product/trace/orientation pass but no simultaneous backward lift")
    check_pair(Q,r,N,core,1,X0,e0,k0)
    if full_audit:
        print("AUDIT_2567_REAL_ASSIGNMENTS_AGREE",file=stderr)
    print(R["canon"]({"fixed_receiver_anchors":anchor_checks,"stock_square":[0,17,2],
          "whole_unit_indices":[i for i,_ in owners],"balanced_trace":trace,"balanced_crt":addresses,
          "balanced_native_join":balanced,"actual_unbalanced_own_U_controls":controls,
          "synthetic_singular_control":singular_control(),
          "nonunit_adverse":{"depth":r,"raw_product_and_trace_match":True,
               "orientation_and_both_endpoints_pass":True,"backward_empty":True,"literal_ek_N":False,
               "wrong_k_sha256":R["hexhash"](bad_k)},"literal_N_sha256":R["hexhash"](N)}).decode("ascii"))


if __name__=="__main__":
    args=argv[1:]
    audit=args[:1]==["--audit"]
    if audit:
        args=args[1:]
    if len(args)!=5:
        raise SystemExit("usage: replay.py [--audit] AXES PHASE STOCK LAZY_REPLAY RETURN_REPLAY")
    main(args,audit)
