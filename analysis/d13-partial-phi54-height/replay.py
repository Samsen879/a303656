#!/usr/bin/env python3
"""Bound one literal Phi54 split among actual whole odd owner transfers."""

from ast import literal_eval
from fractions import Fraction
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

HERE=Path(__file__).resolve().parent
PINS=loads((HERE/"sources.json").read_bytes())
J=3**22609
G3=3*J
B=3**92378
A,S=(B-G3)//2,(B+G3)//2
A0=A//G3
PRIMES=(19441,19927)
SEEDS=(
    ("F",(2,3,4,8,11,13,15,16,17,21,24,26,28,29,30,33),668356,1199641),
    ("G",(0,2,3,5,9,11,13,14,15,16,17,18,24,25,28,29,30,33),8411170,1998097),
)
COMPENSATION={
    19441:(9,24,36,72,136),
    19927:(9,12,136),
}


def need(cond,reason):
    if not cond:
        raise ValueError(reason)


def read(role,file):
    payload=Path(file).read_bytes()
    need(sha256(payload).hexdigest()==PINS["inputs"][role]["sha256"],role+" byte pin")
    return payload


def hx(n):
    return sha256(format(n,"x").encode("ascii")).hexdigest()


def exact(a,b):
    q,r=divmod(a,b)
    need(r==0,"nonintegral owner division")
    return q


def rational_digest(x):
    return [hx(x.numerator),hx(x.denominator)]


def phi(a):
    need(69768%a==0,"owner index")
    out=a
    for p in (2,3,17,19):
        if a%p==0:
            out=out//p*(p-1)
    return out


def pool(cyc,alpha,beta,partial):
    # Freeze every unowned or split block other than the designated Phi54.
    owned=[]
    for i in range(3,69769):
        if 69768%i or i==54:
            continue
        C=cyc(i)
        if gcd(C,26)!=1:
            continue
        direction=-1 if beta%C==0 else 1 if alpha%C==0 else 0
        if direction:
            need(phi(i)%2==0,"odd whole degree")
            need(gcd(C,partial)==1 and all(gcd(C,v[1])==1 for v in owned),
                 "overlapping portable owners")
            owned.append((i,C,phi(i),direction))
    exact(alpha,prod(C for i,C,w,sign in owned if sign==1))
    exact(beta,partial*prod(C for i,C,w,sign in owned if sign==-1))
    return owned


def envelopes(owned):
    unit=Fraction(1)
    cells={(0,1):(unit,unit)}
    for i,C,w,sign in owned:
        shift=sign*w
        residue=pow(C,sign,13)
        factor=Fraction(C,3**w)**sign
        updated=cells.copy()
        for (degree,ratio),(a,b) in cells.items():
            key=((degree+shift)%12,ratio*residue%13)
            lo,hi=a*factor,b*factor
            if key in updated:
                lo,hi=min(lo,updated[key][0]),max(hi,updated[key][1])
            updated[key]=(lo,hi)
        cells=updated
    return cells


def L_real(slot,beta):
    alpha=Fraction(A0,beta)
    return 3*beta-13*J*alpha if slot=="F" else J*alpha-39*beta


def status(x,L0,L1):
    return -1 if x<L0 else 1 if x>L1 else 0


def raw_pair(slot,alpha,beta,d,t,U):
    a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    need(a*b==A and d*t==S and 0<T<V and
         (3*L+2*T)%26==0 and (3*T-2*L)%26==0
         and M*M-L*L==52*A and V*V-T*T==52*S,
         "literal raw axes and Gaussian inverse")
    raw_U=exact(169*(a*a+d*d)+b*b+t*t,26)
    need(L*L+T*T==26*(raw_U-B),"native raw receiver identity")
    return L,raw_U


def seed_audit(seed,a,b,U,F,G,N,cuts,cyc,stock,partial):
    slot,idx,num,den=seed
    L0,L1,t0,t1=cuts
    K=prod(stock[i] for i in idx)
    z=exact(N,K)
    d,t,e,k=(G3*F*z,G*K,z,K) if slot=="F" else (G*K,G3*F*z,K,z)
    need(e*k==N and t0<=t<=t1 and (slot=="G" or K%96==1),"literal plus stock and t cut")
    exact(a,num)
    alpha=exact(exact(b,G3),den)*num
    beta=exact(A0,alpha)
    L,other=raw_pair(slot,alpha,beta,d,t,U)
    need(gcd(N,alpha*z)==z and gcd(A0,alpha*z)==alpha and
          L0<=L<=L1 and gcd(A0,3)==1 and t%13!=0 and other!=U,"native seed owners")
    brackets=[status(L_real(slot,beta*q),L0,L1) for q in (Fraction(9,10),Fraction(11,10))]
    need(brackets==([-1,1] if slot=="F" else [1,-1]),"original directed beta bracket")

    owned=pool(cyc,alpha,beta,partial)
    cells=envelopes(owned)
    lower=min(lo for lo,hi in cells.values())
    upper=max(hi for lo,hi in cells.values())
    need(len(owned)==(28 if slot=="F" else 29) and len(cells)==(48 if slot=="F" else 72),
         "specified native chart")
    reports=[]
    for removed in PRIMES:
        theta=Fraction(3**9,removed)
        need(Fraction(49,50)<theta<Fraction(51,50)
             and Fraction(1,4)<theta*lower and theta*upper<4,"normalized split envelope")
        # Even degree is necessary. The broad exact envelope leaves only 8 and 10.
        checks=[]
        for delta in (8,10):
            bounds=cells.get((delta%12,removed%13))
            if bounds is None:
                checks.append({"delta":delta,"cell_empty":True})
                continue
            scale=Fraction(3**delta,removed)
            a1,b1=(scale*q for q in bounds)
            need(b1<Fraction(9,10) or a1>Fraction(11,10),"unexcluded partial degree")
            checks.append({
                "delta":delta,"cell_empty":False,"bounds_sha256":[rational_digest(a1),rational_digest(b1)],
                "floor_ratio_ppm":[(q*10**6).__floor__() for q in (a1,b1)],
            })

        move=COMPENSATION[removed]
        by_index={i:(C,w,sgn) for i,C,w,sgn in owned}
        newb=exact(beta,removed)
        newa=alpha*removed
        dg=0
        for i in move:
            C,w,sgn=by_index[i]
            if sgn==1:
                newb*=C
                newa=exact(newa,C)
            else:
                newb=exact(newb,C)
                newa*=C
            dg+=sgn*w
        L_bad,_=raw_pair(slot,newa,newb,d,t,U)
        need(newa*newb==A0 and gcd(newb,partial)==partial//removed
             and status(L_bad,L0,L1)==(1 if slot=="F" else -1),"actual Gaussian-compensated split")
        reports.append({
            "removed_prime":removed,"remaining_in_beta":partial//removed,"conditional_bands":checks,
            "raw_compensation":{"whole_indices":move,"degree":dg,"beta_sha256":hx(newb),
                                "L_side":status(L_bad,L0,L1),"ordinary_ek_N_gaussian_t_cut":True},
        })
    virtual=exact(beta,PRIMES[0])*3**9
    need(A0%virtual!=0 and status(L_real(slot,virtual),L0,L1)==0,
         "relaxed odd correction must be physical but outside the stock")
    return {
        "slot":slot,"K_sha256":hx(K),"original_owner_indices":[[i,w,s] for i,C,w,s in owned],
        "reachable_state_count":len(cells),"physical_beta_ratio_bracket":brackets,
        "partial_rows":reports,"proper_splits_physically_possible":0,
        "odd_virtual_correction":{"beta_sha256":hx(virtual),"fits_L_cut":True,"divides_A0":False},
    }


def replay(axes,bridge,phase_path,upstream,stock):
    phase=run_path(str(phase_path))
    U,L,M,T,V,d,t,a,b=phase["anchor"](axes[0],A,S,B,G3)
    need(hx(U)==upstream["U_h"] and U%2**32==1694572635,"fixed complete receiver")
    cyc=phase["cyclo"]
    F,G=cyc(15504),exact(cyc(139536),5302369)
    N=exact(S,G3*F*G)
    need(prod(stock)*G3==S and stock[34]==F and stock[36]==G and gcd(A0,N)==1,
         "literal frozen stocks")
    L0,L1=(int(x,16) for x in bridge["bridge"])
    v=26*(U-B)
    t0=phase["bound_t"](v-L0*L0,S)[1]
    t1=phase["bound_t"](v-L1*L1,S)[0]
    cuts={"L":list(map(hx,(L0,L1))),"t":list(map(hx,(t0,t1)))}
    need(cuts==upstream["original_cuts"],"both original endpoint pairs")
    partial=cyc(54)
    need(partial==prod(PRIMES) and all(all(q%i for i in range(2,isqrt(q)+1))
         and pow(3,54,q)==1 and pow(3,27,q)!=1 and pow(3,18,q)!=1 for q in PRIMES),
         "complete genuine Phi54 factorization")
    out=[seed_audit(seed,a,b,U,F,G,N,(L0,L1,t0,t1),cyc,stock,partial) for seed in SEEDS]
    return {"head":PINS["published_upstream_head"],"U_sha256":hx(U),"original_cuts":cuts,
            "partial_block_index":54,"partial_block":partial,"prime_factors":PRIMES,"labels":out}


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt")
    read("phase",argv[3])
    stock=[int(x,16)**e for x,e in literal_eval(read("stock",argv[5]).decode("ascii"))]
    out=replay(loads(read("axes",argv[1])),loads(read("bridge",argv[2])),
               argv[3],loads(read("upstream_receipt",argv[4])),stock)
    print(dumps(out,sort_keys=True,separators=(",",":")))
