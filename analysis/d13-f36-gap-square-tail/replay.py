#!/usr/bin/env python3
"""Native f36 square-gap tail on the two known signed lines."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from time import perf_counter

PHASE_SHA = "302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
STOCK_SHA = "3b3ee0a04e20c9890d499e1ea87b76f930cf784cc143816d17ee926e61c16207"
STOCK_RECEIPT_SHA = "db2b749a3217bd87096fa1446b261bbf7fc9f3f50c9ac55ac0dce3eff647e448"
TRANSFER_SHA = "b4cb4a7b98a7f4a6f64d9564335cbb617f228b143178f92326f2d4cdaaec003b"
OUTSIDE_SHA = "fd5a1fe0e7226552f2fb65221b0a61207de56835a2b8338ad6435ebe5a8f68ee"

def need(ok,why):
    if not ok:
        raise ValueError(why)

def pin(path,digest):
    data=path.read_bytes()
    need(sha256(data).hexdigest()==digest,"wrong source SHA: "+path.name)
    return data

def divide(n,d):
    q,r=divmod(n,d)
    need(r==0,"nonintegral native quotient")
    return q

def exact_coverage(expected,actual):
    need(len(actual)==len(expected) and list(actual)==list(expected),
         "wrong aligned address count or coverage")

def scalar_product(terms,mod):
    value=1
    for x in terms:
        value=value*x%mod
    return value

def chunk_product(terms,mod,chunk=64):
    return scalar_product((prod(terms[i:i+chunk])%mod
                           for i in range(0,len(terms),chunk)),mod)

def direct_rooms(H,K,ks,T,V):
    p,q=17**3,19**4
    ss={i*i%17 for i in range(1,17)}
    units=sorted(set(range(1,17))-ss)
    need({pow(19,i,17) for i in range(8)}==ss and
         70*pow(10,-1,17)%17 in units,"wrong square coset")
    H1,K1,ks1=H,divide(K,17**2),divide(ks,17)
    roots=[ks1%p,K1*pow(H1*ks1,-1,p)%p]
    roots=sorted({sgn*r%p for r,sgn in product(roots,(-1,1))})
    need(len({r%17 for r in roots})==4,"coincident zero roots at 17")
    shifted={}
    for r in roots:
        val=(H1*r+K1*pow(r,-1,p))%p
        der=(H1-K1*pow(r*r,-1,17))%17
        need(val%17 and der and (val*val-(V//17)**2)%p==0,
             "wrong 17-adic zero root derivative")
        for d in units:
            t=d*pow(2*val*der,-1,17)%17
            x=(r+17**2*t)*pow(13,-1,p)%p
            need(x not in shifted,"duplicate signed 17 root")
            val1=(H1*13*x+K1*pow(13*x,-1,p))%p
            need((val1*val1-(V//17)**2-17**2*d)%p==0,
                 "wrong direct 17-adic affine digit")
            shifted[x]=d
    roots=[ks%q,K*pow(H*ks,-1,q)%q]
    need(T%19 and V%19==0 and V%19**2 and
         (roots[0]+roots[1])%19==0 and (roots[0]+roots[1])%19**2,
         "wrong separation of paired 19-adic roots")
    roots19=sorted({sgn*r*pow(221,-1,q)%q
                    for r,sgn in product(roots,(-1,1))})
    need(len(shifted)==32 and len(roots19)==4,"incomplete stock rooms")
    for x in roots19:
        z=221*x
        val=(H*z+K*pow(z,-1,q))%q
        need(val%19==0 and (val*val-V*V)%19**5==0,"wrong direct 19 root")
    return shifted,roots19

def run(raw,phase,stock,receipt,transfer,outside):
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    anchors=[phase["anchor"](row,A,S,B,g) for row in loads(raw["axes.json"])]
    tags=[x[0]%2**32 for x in anchors]
    need(tags==receipt["anchors"]==transfer["anchors"]==[1694572635,337744603],
         "wrong two anchors")
    U,L,M,T,V,d,t,_,_=anchors[0]
    alpha,beta=52*A,26*(U-B)
    F=phase["cyclo"](15504)
    G=divide(phase["cyclo"](139536),5302369)
    H,J=3**3124*G,3**19486*F
    N=divide(S,H*J)
    C=divide(N,17)
    K,ks=13*J*N,divide(t,H)
    need(N%17**2==0 and N%17**3 and N%19 and H%17 and H%19 and
         ks%17==0 and ks%19 and phase["valuation"](H,3)==3124
         and phase["valuation"](K,3)==19486 and ks%3 and
         H*ks+divide(K,ks)==V and H*ks-divide(K,ks)==T,
         "wrong stock/anchor slot conditions")
    L0,L1=(int(x,16) for x in loads(raw["bridge_case.json"])["bridge"])
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts=dict(L=[phase["hx"](x) for x in (L0,L1)],
              t=[phase["hx"](x) for x in (t0,t1)])
    need(cuts==receipt["original_cuts"]==transfer["original_cuts"],"changed literal cuts")
    a,b=stock["ceil"](J*N,17*t1),J*N//(17*t0)
    need([phase["hx"](x) for x in (a,b)]==receipt["endpoints_x_sha"] and
         H*(221*b)**2<K and a>0,"wrong physical coefficient interval")
    p,q,r=17**3,19**4,3**1577
    modulo=p*q*r
    base3=ks*pow(221,-1,r)%r
    signs=(base3,-base3)

    # Primary coordinate derivation, using the quartered polynomial factors.
    at17,at19=direct_rooms(H,K,ks,T,V)
    fast=[]
    for x,y,z in product(sorted(at17),at19,signs):
        m=stock["crt"](stock["crt"](x,p,y,q),p*q,z,r)
        first=m+modulo*stock["ceil"](a-m,modulo)
        n=max(0,(b-first)//modulo+1)
        fast.append((m,first,n,at17[x]))
    count=sum(n for _,_,n,_ in fast)
    need(len({m for m,_,_,_ in fast})==256 and
         count==12987==transfer["tail"]["complementary_capacity_only"],
         "wrong predeclared complementary coverage")

    # Independent reference via signed V and T root lifts, the old
    # square h=2449 representative, three-axis CRT and downward clipping.
    h=transfer["isolated_adverse"][1]["h"]
    need(h==2449 and h%17==1 and h%19,"wrong square control representative")
    rooms_ref=[]
    weights=[modulo//s*pow(modulo//s,-1,s) for s in (p,q,r)]
    reference19=stock["quadratic_x"](
        [19*x for x in stock["signed_roots"]((V//19)**2,19,3)],
        T*T,H,221,19,4)
    for v in range(5,13):
        d17,d19=stock["signature"](h,v,V,alpha)
        need(d19==0,"tail has an unexpected 19 digit")
        offset=divide(d17,17**2)
        ref17=stock["quadratic_x"](
            stock["signed_roots"]((V//17)**2+offset,17,3),
            (T//17)**2+offset,H,13,17,3)
        for x,y,z in product(ref17,reference19,signs):
            m=sum(u*w for u,w in zip((x,y,z),weights,strict=True))%modulo
            last=b-(b-m)%modulo
            n=max(0,(last-a)//modulo+1)
            rooms_ref.append((m,last,n,divide(d17,17**4)))
    primary=sorted((first+i*modulo,unit) for _,first,n,unit in fast for i in range(n))
    reference=sorted((last-i*modulo,unit)
                     for _,last,n,unit in rooms_ref for i in range(n))
    exact_coverage(primary,reference)
    need(len({x for x,_ in primary})==count,"duplicate original coefficient")
    terms=[x for x,_ in primary]

    # Agreement on exact numerical products by different address and
    # multiplication orders. Every root-stock divisor divides the gcd.
    start=perf_counter()
    P=scalar_product(terms,C)
    t_scalar=perf_counter()-start
    start=perf_counter()
    lane_terms=[[last-j*modulo for j in range(n)]
                for _,last,n,_ in rooms_ref]
    Q=scalar_product((prod(xs)%C for xs in lane_terms),C)
    t_lane=perf_counter()-start
    D=gcd(C,P)
    need(P==Q and D==gcd(C,Q) and 1<D<a,"gcd cannot exclude the entire stock")
    certificate=dict(stock_gcd_hex=f"{D:x}",stock_gcd_bits=D.bit_length(),
                     min_x_bits=min(terms).bit_length(),certified_x_floor_h=phase["hx"](a),
                     product_hex_sha256=phase["hx"](P),retiling_equal=True)
    hashes={u:sha256() for u in sorted(set(at17.values()))}
    bucket_counts=dict.fromkeys(hashes,0)
    whole=sha256()
    for x,u in primary:
        token=f"{x:x}|{u}\n".encode()
        hashes[u].update(token)
        bucket_counts[u]+=1
        whole.update(token)

    # The actual previous open projection witness, preserving its
    # original stock failure and not treating its residues as squares.
    d17,_=stock["signature"](h,5,V,alpha)
    u=divide(d17,17**4)
    adverse=min(x for x,unit in primary if unit==u)
    rem=N%(17*adverse)
    prev=transfer["isolated_adverse"][1]
    need(phase["hx"](adverse)==prev["x_h"] and rem and
         phase["hx"](rem)==prev["N_mod_e_h"],"wrong pin for the adversarial address")
    tn,e=J*N,17*adverse
    dn=H*e*e
    Tn,Vn=tn-13*dn,tn+13*dn
    Dn=e*e
    need(t0*e<=tn<=t1*e and 0<Tn<Vn and
         L1*L1*Dn<=beta*Dn-Tn*Tn<=L0*L0*Dn and Vn*Vn-Tn*Tn==52*S*Dn,
         "old adverse lost real directed cuts")

    # Omission is a coverage failure even if its product still excludes
    # every term that was retained on the incomplete list.
    try:
        exact_coverage(primary,reference[1:])
    except ValueError:
        pass
    else:
        raise ValueError("missing true address accepted")
    first_omitted=terms[0]
    omission_product=chunk_product(terms[1:],C)
    need(1<=gcd(C,omission_product)<a,"wrong omission gcd scope")

    # Insert one genuine out-of-branch integer divisor as a positive
    # checksum on the stock gate. Here both original plus coordinates
    # exist and the two complementary radicands are checked separately.
    tag,ns,ds=outside["PLUS_EXCHANGES"][0]
    e=int(ns,16)*divide(ks,int(ds,16))
    k=divide(N,e)
    xp=divide(e,17)
    dp,tp=H*e,J*k
    Tp,Vp=tp-13*dp,tp+13*dp
    delta=Tp*Tp-T*T
    R=beta-Tp*Tp
    r2=[isqrt(s)**2==s for s in (R,R+alpha)]
    need(e*k==N and dp*tp==S and a<=xp<=b and t0<=tp<=t1
         and 0<Tp<Vp and L1*L1<=R<=L0*L0 and Vp*Vp-V*V==delta
         and phase["valuation"](tp,3)==19486 and phase["valuation"](delta,17)==3
         and r2==[False,False] and xp not in terms,"wrong positive original quotient control")
    augmented=gcd(C,P*xp%C)
    need(augmented%xp==0 and augmented>=a,"stock positive was missed")

    return dict(anchors=tags,original_cuts=cuts,family=dict(tau=19486,v17=4,
                 v19_min=5,v3_min=7825,h_unit_square_at17=True),
                endpoints_x_sha=receipt["endpoints_x_sha"],address_count=count,
                address_digest=whole.hexdigest(),lane_count=len(fast),
                delta17_owner_rows=[[u,bucket_counts[u],hashes[u].hexdigest()] for u in hashes],
                batch=certificate,stock_divisors=0,
                adverse=dict(x_h=phase["hx"](adverse),remainder_h=phase["hx"](rem),
                             original_real_height=True,literal_quotient=False),
                omitted=dict(address_count=count-1,x_h=phase["hx"](first_omitted),
                             retained_gcd_h=phase["hx"](gcd(C,omission_product)),
                             accepted_as_complete=False),
                stock_positive_control=dict(tag=tag,x_h=phase["hx"](xp),
                    k_equals_N_over_e=True,original_height=True,
                    v17_delta=3,v19_delta=phase["valuation"](delta,19),
                    complementary_square_tests=r2,augmented_gcd_bits=augmented.bit_length())),(t_scalar,t_lane)

if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    for k in ("inputs","phase","stock","stock_receipt","transfer_receipt","outside17"):
        cli.add_argument(k,type=Path)
    cli.add_argument("--timing",action="store_true")
    v=cli.parse_args()
    mods={}
    for k,d in (("phase",PHASE_SHA),("stock",STOCK_SHA),("outside17",OUTSIDE_SHA)):
        f=getattr(v,k)
        pin(f,d)
        mods[k]=run_path(str(f))
    phase=mods["phase"]
    raw={k:pin(v.inputs/k,phase["PINS"][k]) for k in ("axes.json","bridge_case.json")}
    stock=loads(pin(v.stock_receipt,STOCK_RECEIPT_SHA))
    transfer=loads(pin(v.transfer_receipt,TRANSFER_SHA))
    result,timing=run(raw,phase,mods["stock"],stock,transfer,mods["outside17"])
    print(dumps(result,sort_keys=True,separators=(",",":")))
    if v.timing:
        from sys import stderr
        print(f"scalar_product_seconds={timing[0]:.4f} lane_product_seconds={timing[1]:.4f}",
              file=stderr)
