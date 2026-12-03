#!/usr/bin/env python3
"""Exact ternary character of cross-factor transfers on native D13."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

PHASE_SHA="302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
RECT_SHA="4dd990e6080b5956c81cb20e32674cbcef5341ca29629ad862d578aa1c539488"
TV=(101,131,139,9187)
W={"E2":244843,"E4":10477}
GAIN=32724


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def module(path, expected):
    need(sha256(path.read_bytes()).hexdigest()==expected,"wrong predecessor SHA")
    return run_path(str(path))


def exact_owner(owners, role, p, others, a, b):
    n=owners[role]
    need(all(p%q for q in range(2,isqrt(p)+1)) and n%p==0 and n%(p*p)!=0,
         "wrong simple owner prime")
    need(all(owners[r]%p!=0 for r in others) and (2*a*b*(a+b))%p!=0,
         "wrong owner separation or good reduction")


def main(raw,phase,rect):
    old=rect["main"](raw,phase)
    axes=phase["loads"](raw["axes.json"])
    bridge=phase["loads"](raw["bridge_case.json"])
    exact=phase["exact"]
    hx=phase["hx"]
    valuation=phase["valuation"]
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    F,G=phase["cyclo"](15504),exact(phase["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    H0,J0=3**3124*G,3**19486*F
    K=13*3**16362*F
    U,L,M,T,V,d,t,_,_=phase["anchor"](axes[0],A,S,B,g)
    a,alpha,b2=52*S,52*A,26*(U-B)
    b4=b2+alpha
    a0=exact(alpha,g)
    ks,es=exact(t,H0),exact(d,J0)
    qs=exact(M+L,g)
    need(es*ks==N and ks==exact(N,es) and a0%3 and qs%3==2,
         "wrong actual anchor conditions")
    L0,L1=[int(x,16) for x in bridge["bridge"]]
    t0=phase["bound_t"](b2-L0*L0,S)[1]
    t1=phase["bound_t"](b2-L1*L1,S)[0]
    need(0<T<V and L<L0<=L1<0 and t<t0<=t1 and
         valuation(K,3)==16362 and valuation(g,3)==22610,
         "wrong original orientation or high-slot depth")
    qmax=max(hi for _,hi in phase["signed_q_intervals"](alpha,g,L0,L1))
    need(g*qmax<exact(a0,qs),"minus high signs not fixed by physical cuts")
    mod=3**GAIN

    part=17*3**3124
    owners=dict(T=exact(T,116*part),V=exact(V,38*part),E2=exact(-L,2),E4=exact(M,34))
    tv_stock=owners["T"]*owners["V"]
    need(gcd(owners["T"],owners["V"])==1 and gcd(owners["E2"],owners["E4"])==1
         and gcd(tv_stock,2*G*K*N*g*a0*L*M)==1
         and all(gcd(owners[name],2*G*K*N*T*V*g*a0)==1 for name in W),
         "wrong owner gcd or primitive-slot units")
    for name,b in (("E2",b2),("E4",b4)):
        other="E4" if name=="E2" else "E2"
        for p in TV:
            role="T" if p!=9187 else "V"
            exact_owner(owners,role,p,tuple(k for k in owners if k!=role),a,b)
        exact_owner(owners,name,W[name],("T","V",other),a,b)
        need(isqrt(owners[name])>max(TV+(W[name],)),
             "not forced retained in large-prime scope")
    fixed={name:dict(atoms=list(TV+(p,)),product=prod(TV+(p,)),
                        parity=prod(TV+(p,))%3)
           for name,p in W.items()}
    fixed["common_point"]=dict(atoms=list(TV+tuple(W.values())),
                               product=prod(TV+tuple(W.values())),
                               parity=prod(TV+tuple(W.values()))%3)
    need(all(row["parity"]==1 for row in fixed.values()),"fixed owner parity changed")

    q=2851*exact(qs,2053)
    qr=rect["rectangle"](q,qs,a0)
    u,v,C,D=qr
    qlow,qhigh=rect["slots"](*qr,g,1,1)
    minus0=abs(prod(qhigh))
    # Build the actual directed minus axis from its exact source stocks.
    aa,bb=exact(exact(a0,q),26),exact(g*q,2)
    Lq,Mq=bb-13*aa,bb+13*aa
    Dminus=L*L-Lq*Lq
    need(qhigh[0]*qhigh[1]<0 and minus0==D*D-(g*C)**2 and
         minus0%mod==D*D%mod and D%3!=0 and
         aa*bb==A and L0<=Lq<=L1<0<Mq and M*M-Mq*Mq==Dminus and
         -prod(qlow+qhigh)==4*Dminus and valuation(Dminus,3)==1,
         "wrong native minus rectangle")

    pos=[]
    for row in old["exact_phase_controls"]:
        branch=row["branch"]
        scale=1 if branch=="F" else 13
        aa,bb=row["reduced_stock_parts"]
        w=aa*exact(ks,bb)
        wbar=exact(N,w)
        e,k=(wbar,w) if branch=="F" else (w,wbar)
        tt,dd=(H0*k,J0*e) if branch=="F" else (J0*k,H0*e)
        zr=rect["rectangle"](w,ks,N)
        low,high=rect["slots"](*zr,G,K,scale)
        factor=scale*G*zr[2]
        sign=1 if branch=="F" else -1
        plus0=abs(prod(high))
        T1,V1=tt-13*dd,tt+13*dd
        Delta=T1*T1-T*T
        need(0<T1<V1 and t0<=tt<=t1 and dd*tt==S and e*k==N and k==exact(N,e)
             and L1*L1<=b2-T1*T1<=L0*L0 and V1*V1-V*V==Delta
             and scale**2*Delta==3**6248*prod(low+high) and valuation(Delta,3)==6249,
             "wrong physical plus control")
        need(high[1]>0 and sign*high[0]>0 and plus0%mod==sign*factor**2%mod,
             "wrong exact ternary high product")
        quotient=plus0*pow(minus0,-1,mod)%mod
        need(quotient==sign*(factor*pow(D,-1,mod))**2%mod and quotient%3==sign%3
             and Delta!=Dminus,
             "wrong signed ratio or composition guard")
        pos.append(dict(branch=branch,tau=row["tau"],positive_signed_cuts=True,
                        k_equals_N_over_e=True,plus_high_signs=[sign,1],
                        high_quotient_mod3=quotient%3,high_quotient_h=hx(quotient),
                        raw_signed_high_quotient_mod3=prod(high)*pow(prod(qhigh),-1,3)%3,
                        exact_Delta_equal=False,delta_v3=[6249,1]))
    return dict(anchors=old["anchors"],original_cuts=old["original_cuts"],
                phase_fibers=old["phase_fibers"],ternary_congruence_depth=GAIN,
                plus_sign_chart={"F":1,"G":-1},mandatory_owner_baselines=fixed,
                separate_controls=pos,minus_high_abs_is_square_at_3=True,
                prior_exact_stock_controls=old["prior_stock_controls"])


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("phase",type=Path)
    cli.add_argument("rectangle",type=Path)
    args=cli.parse_args()
    phase=module(args.phase,PHASE_SHA)
    rect=module(args.rectangle,RECT_SHA)
    raw={n:phase["pin"](args.inputs/n,digest) for n,digest in phase["PINS"].items()}
    print(dumps(main(raw,phase,rect),sort_keys=True,separators=(",",":")))
