#!/usr/bin/env python3
"""Replay the joint E3 selector for ordinary minus-owner transfers."""

from ast import literal_eval
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from sys import argv

HERE=Path(__file__).resolve().parent
PINS=loads((HERE/"sources.json").read_bytes())
PRIMES=(97,577,769)
E3=prod(PRIMES)
J=3**22609
G3=3*J
B=3**92378
A,S=(B-G3)//2,(B+G3)//2
A0=A//G3

F_STOCK=(2,3,4,8,11,13,15,16,17,21,24,26,28,29,30,33)
G_STOCK=(0,2,3,5,9,11,13,14,15,16,17,18,24,25,28,29,30,33)
MOVES=(
    ("F_base","F",668356,1199641),
    ("G_base","G",8411170,1998097),
    ("G_changed_residues","G",9511220,2283659),
    ("G_cube_limit","G",2943337,729799),
)


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def pin(role,file):
    data=Path(file).read_bytes()
    check(sha256(data).hexdigest()==PINS["inputs"][role]["sha256"],role+" changed")
    return data


def hx(n):
    return sha256(format(n,"x").encode("ascii")).hexdigest()


def exact(n,d):
    q,r=divmod(n,d)
    check(r==0,"inexact division")
    return q


def cube(n,p):
    return pow(n,(p-1)//3,p)


def inverse_owner(a,b,x,y):
    exact(a,x)
    alpha=exact(exact(b,G3),y)*x
    return exact(A0,alpha)


def active_signal(slot,K,N,F,G,p):
    owned=K%p==0
    weight=13 if owned==(slot=="F") else 1
    if owned:
        unit=exact(K,p)%p
        scale=weight*G3*F*exact(N,p)%p
        return scale*pow(unit,-1,p)%p,unit,scale
    unit=K%p
    scale=weight*G%p
    return scale*unit%p,unit,scale


def minus_energy(slot,beta,p):
    alpha=A0*pow(beta,-1,p)%p
    a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
    return (169*a*a+b*b)%p


def read_slot(U,F,G,N,K,slot):
    data=[]
    for p in PRIMES:
        signal,unit,scale=active_signal(slot,K,N,F,G,p)
        allow=[x for x in range(1,p) if (minus_energy(slot,x,p)+signal*signal-26*U)%p==0]
        check(len(allow)==4 and {(-x)%p for x in allow}==set(allow),"plus marginal gate")
        classes=sorted({cube(x,p) for x in allow})
        check(0<len(classes)<=2 and cube(-1,p)==1,"cube-class compression")
        data.append((p,signal,unit,scale,allow,classes))
    return data


def paired(name,slot,beta,K,F,G,N,U,cuts,tab,valuation):
    alpha=exact(A0,beta)
    z=exact(N,K)
    r=alpha*z
    L0,L1,t0,t1=cuts
    if slot=="F":
        a,b,d,t=J*alpha,3*beta,G3*F*z,G*K
        e,k=z,K
        check(K%96==1 and K%27==16 and (valuation(a,3),valuation(b,3))==(22609,1),
              "original F phase and head")
    else:
        check(slot=="G","invalid label")
        a,b,d,t=3*beta,J*alpha,G*K,G3*F*z
        e,k=K,z
        check(K%27 in (5,22) and (valuation(a,3),valuation(b,3))==(1,22609),
              "original G phase")
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    check(1<gcd(E3,K)<E3 and gcd(A0,r)==alpha and gcd(N,r)==z and (A0*N)%r==0,
          "literal mixed quotient owners")
    check(a*b==A and d*t==S and e*k==N and L0<=L<=L1 and t0<=t<=t1 and 0<T<V
          and (3*L+2*T)%26==0 and (3*T-2*L)%26==0,"both original cuts and Gaussian inverse")
    energy=169*(a*a+d*d)+b*b+t*t
    other=exact(energy,26)
    check(other!=U and L*L+T*T==26*(other-B) and M*M-L*L==52*A
          and V*V-T*T==52*S,"actual signed control with own receiver")
    R=exact(b*b+t*t-169*(a*a+d*d),26)
    Hplus,Hminus=a*t+b*d,a*t-b*d
    check(0<Hminus<Hplus and R*R+Hplus*Hplus==other*other-G3*G3
          and R*R+Hminus*Hminus==other*other-B*B,"both native norm identities")
    local=[]
    for p,x,current,scale,allowed,classes in tab:
        be=beta%p
        target=(26*U-minus_energy(slot,be,p))%p
        choices=[u for u in range(1,p) if u*u%p==target]
        check(len(choices)==2,"minus marginal gate")
        owners=sorted(scale*pow(u,-1,p)%p if K%p==0 else
                      u*pow(scale,-1,p)%p for u in choices)
        check((be in allowed)==(current in owners),"coupled field readback")
        # Validate nonempty independent cofactor addresses for this same E3 part.
        m=gcd(K,E3)
        scale_m=m//p if m%p==0 else m
        cofactor=sorted(x*pow(scale_m,-1,p)%p for x in owners)
        check(len(set(cofactor))==2 and min(cofactor)>0,"minus projection owner addresses")
        local.append({
            "p":p,"beta":be,"actual_lane":current,"minus_compatible_lanes":owners,
            "minus_compatible_cofactor":cofactor,
            "beta_cube":cube(be,p),"allowed_beta_cubes":classes,
            "joint_pass":be in allowed,
        })
    return {
        "name":name,"slot":slot,"r_sha256":hx(r),"beta_sha256":hx(beta),
        "K_sha256":hx(K),"E3_part":gcd(E3,K),"other_receiver_heads":[other%64,other%3],
        "difference_v3":valuation(energy-26*U,3),"ordinary_ek_N_both_cuts_gaussian":True,
        "marginal_pass_at_all_three":True,"local":local,
    }


def transfer(early,late,p):
    common=gcd(early,late)
    u,v=exact(late,common),exact(early,common)
    check(early!=late and early%v==0 and (A0//early)%u==0 and gcd(u,v)==1,
          "actual opposite owner transfer")
    ratio=u*pow(v,-1,p)%p
    check(cube(ratio,p)==1,"wrong transfer character")
    return {"up":str(u),"down":str(v),"p":p,"ratio_mod_p":ratio,"cube_character":1}


def replay(axes,bridge,phase_path,upstream,stock):
    phase=run_path(str(phase_path))
    valuation=phase["valuation"]
    U,_,_,_,_,_,_,a,b=phase["anchor"](axes[0],A,S,B,G3)
    check(hx(U)==upstream["U_h"] and U%2**32==1694572635,"complete fixed receiver")
    cyc=phase["cyclo"]
    F,G=cyc(15504),exact(cyc(139536),5302369)
    N=exact(S,G3*F*G)
    check(gcd(A0,N)==1 and prod(stock)*G3==S and stock[34]==F and stock[36]==G
          and cyc(48)==E3 and all(N%p==0 and N%(p*p)!=0 and gcd(p,26*A*G3*F*G)==1
                                 for p in PRIMES),"actual split stock")
    L0,L1=(int(s,16) for s in bridge["bridge"])
    n=26*(U-B)
    t0=phase["bound_t"](n-L0*L0,S)[1]
    t1=phase["bound_t"](n-L1*L1,S)[0]
    cuts=(L0,L1,t0,t1)
    cut_hashes={"L":list(map(hx,cuts[:2])),"t":list(map(hx,cuts[2:]))}
    check(cut_hashes==upstream["original_cuts"],"both original physical ends")

    Ks={"F":prod(stock[i] for i in F_STOCK),"G":prod(stock[i] for i in G_STOCK)}
    tabs={slot:read_slot(U,F,G,N,K,slot) for slot,K in Ks.items()}
    betas={name:inverse_owner(a,b,x,y) for name,slot,x,y in MOVES}
    reports=[paired(name,slot,betas[name],Ks[slot],F,G,N,U,cuts,tabs[slot],valuation)
             for name,slot,x,y in MOVES]

    # Full whole-block transfer, without making the two 10k-bit owners public data.
    down=cyc(34884)
    up=cyc(11628)*cyc(23256)
    start=betas["F_base"]
    check(start%down==0 and (A0//start)%up==0 and gcd(up,down)==1
          and up%E3==down%E3==1,"literal large whole-owner transfer")
    fnew=paired("F_whole_transfer","F",exact(start,down)*up,Ks["F"],F,G,N,U,cuts,tabs["F"],valuation)
    reports.append(fnew)

    # Actual changed E3 residues in the same rejected cube class at 577.
    tg=transfer(betas["G_base"],betas["G_changed_residues"],577)
    check(tg["ratio_mod_p"]==281,"genuine residue-changing transfer")
    for row in reports:
        at577=row["local"][1]
        check(not at577["joint_pass"],"unexpected joint compatibility")
        if row["name"]=="G_cube_limit":
            check(all(x["beta_cube"] in x["allowed_beta_cubes"] for x in row["local"]),
                  "wrong cube-only control")
        else:
            check(at577["beta_cube"] not in at577["allowed_beta_cubes"],"wrong invariant obstruction")
        if row["slot"]=="F":
            check(row["other_receiver_heads"]==[27,2] and row["difference_v3"]==4,
                  "heads and phase order of actual F control")
    return {
        "head":PINS["published_upstream_head"],"U_sha256":hx(U),"original_cuts":cut_hashes,
        "selected_mixed_K":[{"slot":slot,"indices":list(idx),"K_sha256":hx(Ks[slot]),
                             "plus_allowed_beta":[row[4] for row in tabs[slot]],
                             "plus_cube_classes":[row[5] for row in tabs[slot]]}
                            for slot,idx in (("F",F_STOCK),("G",G_STOCK))],
        "whole_transfer":{"removed_index":34884,"added_indices":[11628,23256],
                          "both_mod_E3":1,"up_sha256":hx(up),"down_sha256":hx(down)},
        "residue_changing_transfer":tg,"controls":reports,
    }


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt")
    pin("phase",argv[3])
    stock=[int(x,16)**e for x,e in literal_eval(pin("stock",argv[5]).decode("ascii"))]
    out=replay(loads(pin("axes",argv[1])),loads(pin("bridge",argv[2])),
               argv[3],loads(pin("upstream_receipt",argv[4])),stock)
    print(dumps(out,sort_keys=True,separators=(",",":")))
