#!/usr/bin/env python3
"""The actual 17-adic outside contribution on the native D13 G branch."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

PHASE_SHA="302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
RECT_SHA="4dd990e6080b5956c81cb20e32674cbcef5341ca29629ad862d578aa1c539488"
P=17
WORD=39304
PLUS_EXCHANGES=(
    ("low","3323884ce001","504a880880541"),
    ("high","3dc5e8adfae84abf8129df0a813e60a75cf2e6216e998fde1898b8d7704a98cc32d321",
            "60348947396f6970f173516bdc8ed4cdb42a801e5fbeb85d19480e67f3e5477cfcf02f1"),
)
MINUS_EXCHANGES=(("low",92959957,67319299),("high",360779795,262499429))


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def module(path, expected):
    need(sha256(path.read_bytes()).hexdigest()==expected,"wrong predecessor SHA")
    return run_path(str(path))


def add(Q,R,a,b,mod):
    if Q is None:
        return R
    if R is None:
        return Q
    x,y=Q
    u,v=R
    if x==u and (y+v)%mod==0:
        return None
    if Q==R:
        slope=(3*x*x+2*(b-a)*x-a*b)*pow(2*y,-1,mod)%mod
    else:
        slope=(v-y)*pow(u-x,-1,mod)%mod
    t=(slope*slope-(b-a)-x-u)%mod
    return (t,(slope*(x-t)-y)%mod)


def scaled_anchor(exact,val,a,b,M,T,V):
    a,b=exact(a,P*P),exact(b,P*P)
    p0=(-exact(T,P)**2,exact(M,P)*exact(T,P)*exact(V,P))
    need(p0[1]**2==p0[0]*(p0[0]-a)*(p0[0]+b),"wrong original scaled point")
    need(a*b*(a+b)%P!=0,"not good at 17")
    count=1+sum((y*y-x*(x-a)*(x+b))%P==0 for x in range(P) for y in range(P))
    p=tuple(x%P for x in p0)
    Q=None
    orbit=[]
    for _ in range(6):
        Q=add(Q,p,a,b,P)
        orbit.append(Q)
    need(count==24 and orbit[-1] is None and all(Q is not None for Q in orbit[:-1]),
         "wrong scaled reduction order")
    mod=P*P
    lift=tuple(x%mod for x in p0)
    p2=add(lift,lift,a,b,mod)
    p3=add(p2,lift,a,b,mod)
    x3,y3=p3
    need(x3%P==0 and val(y3,P)==1 and (3*x3*x3+2*(b-a)*x3-a*b)%P!=0,
         "wrong formal depth of [6]P")
    return (a,b,p0),dict(curve_mod17=[a%P,b%P],point_mod17=list(p),
                          group_order=count,anchor_order=6,triple_mod289=list(p3),
                          formal_depth_at_6=1)


def main(raw,phase,rect):
    old=rect["main"](raw,phase)
    axes=phase["loads"](raw["axes.json"])
    bridge=phase["loads"](raw["bridge_case.json"])
    exact=phase["exact"]
    hx=phase["hx"]
    val=phase["valuation"]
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
    need(es*ks==N and qs%3==2 and gcd(K*G*a0*qs,17)==1 and
         [val(x,P) for x in (S,ks,es,T,V,L,M)]==[2,1,1,1,1,0,1],
         "original 17 split or unit premises")
    L0,L1=[int(x,16) for x in bridge["bridge"]]
    t0=phase["bound_t"](b2-L0*L0,S)[1]
    t1=phase["bound_t"](b2-L1*L1,S)[0]
    curve,arc=scaled_anchor(exact,val,a,b4,M,T,V)

    # The four local classes of normalized z/ks split into two pairs.
    ks17=exact(ks,P)
    J17=exact(K*N,P*P)
    eta=J17*pow(G*ks17*ks17,-1,P)%P
    need(len({1,P-1,eta,-eta%P})==4,"17-plus slot classes coalesced")
    plus,minus=[],[]
    for location,sa,sb in PLUS_EXCHANGES:
        aa,bb=int(sa,16),int(sb,16)
        w=aa*exact(ks,bb)
        e,k=w,exact(N,w)
        tt,dd=J0*k,H0*e
        T1,V1=tt-13*dd,tt+13*dd
        delta=T1*T1-T*T
        need(k==exact(N,e) and dd*tt==S and t0<=tt<=t1 and
             val(tt,3)==19486 and 0<T1<V1 and L1*L1<=b2-T1*T1<=L0*L0 and
             V1*V1-V*V==delta and val(e,P)==val(k,P)==1,
             "wrong genuine phase-19486 plus stock")
        zr=rect["rectangle"](w,ks,N)
        low,high=rect["slots"](*zr,G,K,13)
        slots=[val(x,P) for x in low+high]
        need(13**2*delta==3**6248*low[0]*low[1]*high[0]*high[1] and
             delta%P**4==WORD and val(delta,P)==3 and
             (sum(slots[:2]),sum(slots[2:]))==((1,2) if location=="low" else (0,3)),
             "wrong native plus surplus")
        zratio=13*aa*pow(bb,-1,P)%P
        need(zratio in ((1,P-1) if location=="low" else (eta,-eta%P)),
             "wrong normalized plus residue")
        sign_TV=exact(T1,P)*exact(V1,P)*pow(exact(T,P)*exact(V,P),-1,P)%P
        need(sign_TV==(P-1 if location=="low" else 1),"wrong G sign of TV")
        row=dict(surplus=location,ratio_parts_hex=[sa,sb],slots=slots,delta_h=hx(delta),
                 z_over_ks_mod17=zratio, TV_sign_mod17=sign_TV,
                 delta_v3=val(delta,3),delta_v17=3,delta_mod_17_4=WORD,
                 literal_quotient=True,positive_T_V_and_cuts=True)
        plus.append((row,delta,exact(T1,P),exact(V1,P)))
    for location,aa,bb in MINUS_EXCHANGES:
        q=aa*exact(qs,bb)
        Msub,Lsub=exact(a0,q),g*q
        aa1,bb1=exact(Msub,26),exact(Lsub,2)
        lq,mq=bb1-13*aa1,bb1+13*aa1
        delta=L*L-lq*lq
        need(aa1*bb1==A and L0<=lq<=L1<0<mq and q%3==2 and
             val(mq,P)==1 and val(lq,P)==0 and M*M-mq*mq==delta
             and phase["bound_t"](T*T+delta,S)[0]>=t0
             and phase["bound_t"](T*T+delta,S)[1]<=t1,
             "wrong genuine directed minus axis")
        qr=rect["rectangle"](q,qs,a0)
        low,high=rect["slots"](*qr,g,1,1)
        slots=[val(x,P) for x in low+high]
        need(4*delta==-low[0]*low[1]*high[0]*high[1] and
             delta%P**4==WORD and val(delta,P)==3 and
             (sum(slots[:2]),sum(slots[2:]))==((2,1) if location=="low" else (1,2)),
             "wrong native minus surplus")
        qr17=q*pow(qs,-1,P)%P
        need(qr17 in (1,P-1),"wrong projected q sign")
        kappa=1 if qr17==1 else -1
        sign_q=1 if q>0 else -1
        sign_M=exact(mq,P)*pow(exact(M,P),-1,P)%P
        need(sign_M==sign_q*kappa*(1 if location=="low" else -1)%P,
             "wrong signed minus orientation")
        row=dict(surplus=location,ratio_parts=[aa,bb],slots=slots,delta_h=hx(delta),
                 q_sign=sign_q, kappa=kappa, M_sign_mod17=sign_M,
                 delta_v3=val(delta,3),delta_v17=3,delta_mod_17_4=WORD,
                 integer_L_M_and_cuts=True)
        minus.append((row,delta,exact(mq,P)))
    a17,b17,p0=curve
    joined=[]
    for z,Dp,T1,V1 in plus:
        for q,Dq,M1 in minus:
            x,y=-T1*T1,M1*T1*V1
            mod=P*P
            eps=next(e for e in (1,-1) if x%P==p0[0]%P and y%P==(e*p0[1])%P)
            # Square identities from the two axes really coincide at this precision.
            need((y*y-x*(x-a17)*(x+b17))%mod==0 and Dp%P**4==Dq%P**4
                 and Dp!=Dq and z["delta_v3"]!=q["delta_v3"],"false local pairing")
            parity=(sum(z["slots"][2:])+sum(q["slots"][2:]))%2
            need(parity==int(z["surplus"]==q["surplus"]) and 
                 (1 if parity==0 else -1)==eps*q["q_sign"]*q["kappa"],
                 "wrong crossing parity or signed reduction")
            joined.append(dict(plus_surplus=z["surplus"],minus_surplus=q["surplus"],
                               crossing_exponent_parity=parity,scaled_mod289=True,
                               common_Delta_mod_17_4=True,exact_Delta_equal=False,
                               epsilon_mod6=eps,sigma_mod17_required_at_depth3=-eps))

    return dict(anchors=old["anchors"],original_cuts=old["original_cuts"],
                phase=19486,scaled_E4=arc,original_17_split=[1,1],z_ratio_classes=[1,P-1,eta,-eta%P],
                plus=[row for row,*_ in plus],minus=[row for row,*_ in minus],
                local_pairs=joined,prior_exact_controls=old["prior_stock_controls"])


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
