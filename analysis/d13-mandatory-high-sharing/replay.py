#!/usr/bin/env python3
"""Forced sharing in the high plus factors of a common signed D13 point."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps
from math import isqrt, prod
from pathlib import Path
from runpy import run_path

PHASE_SHA="302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
RECT_SHA="4dd990e6080b5956c81cb20e32674cbcef5341ca29629ad862d578aa1c539488"


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def module(path, expected):
    need(sha256(path.read_bytes()).hexdigest()==expected,"wrong predecessor SHA")
    return run_path(str(path))


def main(raw,phase,rect):
    old=rect["main"](raw,phase)
    axes=phase["loads"](raw["axes.json"])
    bridge=phase["loads"](raw["bridge_case.json"])
    exact=phase["exact"]
    ceildiv=phase["ceildiv"]
    hx=phase["hx"]

    def label(n):
        return dict(bits=abs(n).bit_length(),h=hx(n))

    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    F,G=phase["cyclo"](15504),exact(phase["cyclo"](139536),5302369)
    H0,J0=3**3124*G,3**19486*F
    K=13*3**16362*F
    N=exact(S,g*F*G)
    U,L,M,T,V,d,t,_,_=phase["anchor"](axes[0],A,S,B,g)
    ks,es=exact(t,H0),exact(d,J0)
    need(N==ks*es and ks==exact(N,es),"original anchor quotient")
    alpha,beta=52*A,26*(U-B)
    a0=exact(alpha,g)
    qs=exact(M+L,g)
    qstar_high=exact(a0,qs)
    need(qs%3==2 and (qstar_high,g*qs)==(M-L,M+L) and a0%3==1,
         "original signed normalization")
    L0,L1=[int(x,16) for x in bridge["bridge"]]
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    need(old["original_cuts"]==dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)]),
         "original endpoints changed")
    Q=phase["signed_q_intervals"](alpha,g,L0,L1)
    qmin=min(lo for lo,_ in Q)
    qmax=max(hi for _,hi in Q)
    need(4*qs<3*qmin and g*qmax<qstar_high and qmin<=qmax,
         "failed physical absolute q comparison")

    # All four signed q boxes are covered by the extremal magnitudes.
    # At a common point C*(u-v)=q-qs has depth at least 6249,
    # while C is a 3-unit and u+v is prime to 3.
    minus_sum_min=ceildiv(3**6249*(qmin-qs),qmin+qs)
    minus_high_min=ceildiv(qstar_high-g*qmax,qmax)
    F_z=(ceildiv(t0,H0),t1//H0)
    G_z=(13*ceildiv(J0*N,t1),13*(J0*N//t0))
    need(0<G_z[0]<=G_z[1]<ks<F_z[0]<=F_z[1],"stock coefficient orientation changed")
    data={}
    for name,box in (("F",F_z),("G",G_z)):
        Z=max(abs(z*z-ks*ks) for z in box)
        # Use s>=1 and c>=1, and grant the entire factor 4 to low factors.
        low=4*(Z//3)
        need(0<low<minus_sum_min and low<minus_high_min,
             "three forced sources did not exceed the low capacity")
        sum_to_high=ceildiv(minus_sum_min,low)
        each_minus_high=ceildiv(minus_high_min,low)
        data[name]=dict(
            low=label(low),minus_sum=label(minus_sum_min),each_minus_high=label(minus_high_min),
            sum_to_high=label(sum_to_high),each_minus_high_to_plus_high=label(each_minus_high),
            combined_high_from_three_sources=label(ceildiv(minus_sum_min*minus_high_min**2,low)),
            shared_high_piece_floor=label(1+isqrt(sum_to_high-1)),
            shared_high_piece_from_minus_high_floor=label(1+isqrt(each_minus_high-1)),
            mandatory_high_source_count=3,available_high_slots=2)

    # Real stock and the independent real minus axis are exact predecessor
    # controls. Their full products can be tested without identifying them.
    control=old["independent_minus_axis"]
    u,v=control["minus_exchange"]
    q=u*exact(qs,v)
    A1,B1=exact(exact(a0,q),26),exact(g*q,2)
    Lt,Mt=B1-13*A1,B1+13*A1
    Dm=L*L-Lt*Lt
    qrect=rect["rectangle"](q,qs,a0)
    qlow,qhigh=rect["slots"](*qrect,g,1,1)
    need(A1*B1==A and L0<=Lt<=L1<0<Mt and Dm==M*M-Mt*Mt
         and -prod(qlow+qhigh)==4*Dm and qlow[1]==4904,
         "wrong original minus-axis control")
    valuation=phase["valuation"]
    pairs=[]
    for row in old["exact_phase_controls"]:
        branch=row["branch"]
        scale=1 if branch=="F" else 13
        a,b=row["reduced_stock_parts"]
        w=a*exact(ks,b)
        w_bar=exact(N,w)
        e,k=(w_bar,w) if branch=="F" else (w,w_bar)
        tt,dd=(H0*k,J0*e) if branch=="F" else (J0*k,H0*e)
        T1,V1=tt-13*dd,tt+13*dd
        Dp=T1*T1-T*T
        zrect=rect["rectangle"](w,ks,N)
        zlow,zhigh=rect["slots"](*zrect,G,K,scale)
        need(t0<=tt<=t1 and dd*tt==S and k==exact(N,e) and 0<T1<V1
             and L1*L1<=beta-T1*T1<=L0*L0 and V1*V1-V*V==Dp
             and scale*scale*Dp==3**6248*prod(zlow+zhigh),
             "wrong original plus-axis control")
        need(valuation(Dp,3)==6249 and valuation(Dm,3)==1 and Dp!=Dm,
             "independent physical axes were mistaken for a common point")
        pairs.append(dict(stock=branch,plus_delta_h=hx(Dp),minus_delta_h=hx(Dm),
                          plus_delta_v3=6249,minus_delta_v3=1,
                          original_cuts_and_owner_forms=True,exact_Delta_equal=False))
    return dict(anchors=old["anchors"],phase_fibers=old["phase_fibers"],
                original_cuts=old["original_cuts"],mandatory_matching=data,
                absolute_q_endpoints=[label(qmin),label(qmax)],
                independent_composition_guards=pairs)


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("phase",type=Path)
    cli.add_argument("rectangle",type=Path)
    args=cli.parse_args()
    phase=module(args.phase,PHASE_SHA)
    rect=module(args.rectangle,RECT_SHA)
    raw={name:phase["pin"](args.inputs/name,digest) for name,digest in phase["PINS"].items()}
    print(dumps(main(raw,phase,rect),sort_keys=True,separators=(",",":")))
