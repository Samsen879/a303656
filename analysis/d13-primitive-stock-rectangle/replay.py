#!/usr/bin/env python3
"""D13 primitive stock rectangles and exact owner-content readback."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

UP_SHA="302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def exact(x,y):
    q,r=divmod(x,y)
    need(r==0,"inexact stock quotient")
    return q


def rectangle(candidate,anchor,total):
    c=gcd(candidate,anchor)
    u,v=exact(candidate,c),exact(anchor,c)
    d=exact(total,c*u*v)
    need(gcd(u,v)==1 and u*c==candidate and v*c==anchor,
         "nonprimitive stock rectangle")
    need(u*d==exact(total,anchor) and v*d==exact(total,candidate),
         "wrong opposite stock content")
    return u,v,c,d


def slots(u,v,c,d,P,K,scale):
    return ((scale*u-v,scale*u+v),(scale*P*c-K*d,scale*P*c+K*d))


def cross_content(rect,P,K,scale,anchor_differences):
    u,v,c,d=rect
    low,high=slots(u,v,c,d,P,K,scale)
    matrix=[]
    for eps,A in zip((-1,1),low,strict=True):
        need(gcd(A,u)==1,"lost primitive ratio")
        row=[]
        for eta,B in zip((-1,1),high,strict=True):
            owner=anchor_differences[int(eps!=eta)]
            need(P*c*A-u*B==eps*owner and gcd(A,B)==gcd(A,owner),
                 "invalid exact signed cross gcd")
            row.append(gcd(A,B))
        matrix.append(row)
    return low,high,matrix


def strip(n,primes):
    need(n>0,"zero has no finite content")
    for p in primes:
        while n%p==0:
            n//=p
    return n


def pairwise(nums):
    return all(gcd(a,b)==1 for i,a in enumerate(nums) for b in nums[i+1:])


def transferred(stock,flats,Delta):
    # For a true opposite-coordinate root each of these valuations is even.
    loads=[gcd(stock*stock,n) for n in flats]
    need(pairwise(loads) and prod(loads)==gcd(stock*stock,Delta),
         "square content was not in unique opposite slots")
    if any(isqrt(n)**2!=n for n in loads):
        return dict(loads=loads,parity_pass=False)
    kept=isqrt(prod(loads))
    need(stock%kept==0,"bad recovered retention")
    return dict(loads=loads,parity_pass=True,kept=kept,omitted=exact(stock,kept))


def main(raw,up):
    old=up["main"](raw)
    axes,bridge=up["loads"](raw["axes.json"]),up["loads"](raw["bridge_case.json"])
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    F,G=up["cyclo"](15504),exact(up["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    need(gcd(F,G)==gcd(F*G,N)==gcd(39,N)==1 and N%2==1,"wrong stock units")
    U,L,M,T,V,d,t,_,_=up["anchor"](axes[0],A,S,B,g)
    alpha,beta=52*A,26*(U-B)
    a0=exact(alpha,g)
    L0,L1=[int(x,16) for x in bridge["bridge"]]
    t0,t1=up["bound_t"](beta-L0*L0,S)[1],up["bound_t"](beta-L1*L1,S)[0]
    H0,J0=3**3124*G,3**19486*F
    K=13*3**16362*F
    ks,es=exact(t,H0),exact(d,J0)
    qs=exact(M+L,g)
    need(ks*es==N and gcd(ks,es)==17 and gcd(qs,exact(a0,qs))==4 and a0%3,
         "changed anchor stocks")
    claimed_diffs=(exact(T,3**3124),exact(V,3**3124))
    need(claimed_diffs==(G*ks-K*es,G*ks+K*es),"wrong TV signs")
    need((g*qs-exact(a0,qs),g*qs+exact(a0,qs))==(2*L,2*M),
         "wrong normalized minus signs")
    common=17*3**3124
    Tg,Vg=exact(T,116*common),exact(V,38*common)
    W2,W4=exact(-L,2),exact(M,34)
    need(gcd(Tg,Vg)==gcd(Tg*Vg,2*G*K*N)==1 and
         all(gcd(W,2*G*K*N*T*V)==1 for W in (W2,W4)) and
         all(gcd(W,2*g*a0)==1 for W in (W2,W4)) and
         gcd(Tg*Vg,2*g*a0*L*M)==1,"owner units not applicable")
    need(Tg%101==Tg%131==Tg%139==Vg%9187==0,"mandatory retained atoms")
    need(all(all(p%q for q in range(2,isqrt(p)+1))
             and all((2*52*S*b*(52*S+b))%p for b in (beta,beta+alpha))
             for p in (101,131,139,9187)) and min(isqrt(W2),isqrt(W4))>9187,
         "invalid mandatory small-prime argument")

    positive_controls=[]
    # Fixed true physical exchanges, not a search for a larger denominator band.
    for branch,scale,up_part,down_part in (
        ("F",1,56227703611393,36075741132577),("G",13,149873,3767233)
    ):
        w=up_part*exact(ks,down_part)
        rect=rectangle(w,ks,N)
        a,b,c,d0=rect
        need((a,b)==(up_part,down_part) and gcd(c,d0)==17,"wrong fixed native exchange")
        E=exact(N,w)
        k,e=(w,E) if branch=="F" else (E,w)
        tt,dd=(H0*k,J0*e) if branch=="F" else (J0*k,H0*e)
        Tau=up["valuation"](tt,3)
        need(e*k==N and k==exact(N,e) and dd*tt==S and
             Tau==old["phase_fibers"][branch][0] and t0<=tt<=t1,
             "wrong true stock or t endpoint")
        T1,V1=tt-13*dd,tt+13*dd
        L2,M2=beta-T1*T1,beta+alpha-T1*T1
        Delta=T1*T1-T*T
        need(0<T1<V1 and L1*L1<=L2<=L0*L0 and M2>L2>0 and
             V1*V1-V*V==Delta and up["valuation"](Delta,3)==6249,
             "wrong positive signed control")
        low,high,mat=cross_content(rect,G,K,scale,claimed_diffs)
        X,Y=prod(low),prod(high)
        need(3**6248*X*Y==Delta*scale*scale,
             "wrong primitive exact Delta")
        need(gcd(*low)==2 and gcd(*high)==2*scale*gcd(c,d0) and
             pairwise([strip(v,(2,17)) for r in mat for v in r]),
             "unchecked residual rectangle content")
        kept=[gcd(Tg,X),gcd(Vg,X)]
        need(kept==[gcd(Tg,T1),gcd(Vg,V1)]==[1,1],"wrong exact TV readback")
        w2=transferred(W2,low+high,Delta)
        w4=transferred(W4,low+high,Delta)
        need(w2["loads"]==w4["loads"]==[1]*4 and
             isqrt(L2)**2!=L2 and isqrt(M2)**2!=M2,
             "the original square adverse disappeared")
        positive_controls.append(dict(branch=branch,tau=Tau,reduced_stock_parts=[a,b],
                   original_L_t_cuts=True,positive_T_V=True,k_over_N_e=True,
                   physical_coordinates_h=[up["hx"](dd),up["hx"](tt)],
                   exact_TV_kept=kept,omitted_W_h=[up["hx"](w2["omitted"]),
                                                  up["hx"](w4["omitted"])],
                   W2_square_loads=w2["loads"],W4_square_loads=w4["loads"],
                   literal_L_M_squares=[False,False],cross_gcd=mat,
                   low_pair_gcd=gcd(*low),high_pair_gcd=gcd(*high),delta_v3=6249))

    # An independent native integer minus axis inside the L cut.
    q=2851*exact(qs,2053)
    qr=rectangle(q,qs,a0)
    a,b,c,d0=qr
    need((a,b)==(2851,2053),"wrong minus exchange")
    A1,B1=exact(exact(a0,q),26),exact(g*q,2)
    Lq,Mq=B1-13*A1,B1+13*A1
    D=L*L-Lq*Lq
    need(A1*B1==A and L0<=Lq<=L1<0<Mq and Mq*Mq-Lq*Lq==alpha and
         M*M-Mq*Mq==D and q%3==2,"wrong directed minus axis")
    low,high,mat=cross_content(qr,g,1,1,(2*L,2*M))
    X,Y=prod(low),prod(high)
    need(-X*Y==4*D and pairwise([strip(v,(2,)) for r in mat for v in r]),
         "wrong primitive minus delta or odd split")
    need([gcd(W2,X),gcd(W4,X)]==[gcd(W2,Lq),gcd(W4,Mq)]==[1,1] and
         transferred(Tg,low+high,D)["loads"]==[1]*4 and
         transferred(Vg,low+high,D)["loads"]==[1]*4,
         "wrong independent W/T/V content")
    need(T*T+D!=isqrt(T*T+D)**2 and V*V+D!=isqrt(V*V+D)**2 and
         up["valuation"](D,3)==1 and up["bound_t"](T*T+D,S)[0]>=t0 and
         up["bound_t"](T*T+D,S)[1]<=t1,
         "wrong opposite-square genuine control")
    minus=dict(minus_exchange=[a,b],signed_integer_L_M=True,original_L_real_t_cuts=True,
               original_integer_minus_quotient=True,cross_gcd=mat,
               original_plus_squares=[False,False],delta_v3=1)
    return dict(anchors=old["anchors"],original_cuts=old["original_cuts"],
                phase_fibers=old["phase_fibers"],anchor_content=dict(plus=17,minus=4),
                exact_phase_controls=positive_controls,
                independent_minus_axis=minus,
                prior_stock_controls=old["genuine_stock_controls"])


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("phase",type=Path)
    args=cli.parse_args()
    need(sha256(args.phase.read_bytes()).hexdigest()==UP_SHA,"wrong phase interface")
    up=run_path(str(args.phase))
    raw={n:up["pin"](args.inputs/n,h) for n,h in up["PINS"].items()}
    print(dumps(main(raw,up),sort_keys=True,separators=(",",":")))
