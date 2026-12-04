#!/usr/bin/env python3
"""Unfrozen middle phase from a ternary direction family."""
from ast import literal_eval
from fractions import Fraction
from hashlib import sha256
from json import loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv

RETURN_SHA="4b3acc3df5702d054a1e74ed876e5998cc13d4030ff9a921dfa79e76e9f03381"
CLIP_SHA="03b763e8e4ab397d7cb34627a0151e9bc682622a5687631bd8b2331fa8931517"
M=22610


def need(ok,label):
    if not ok:
        raise ValueError(label)


def pin(file,digest):
    raw=Path(file).read_bytes()
    need(sha256(raw).hexdigest()==digest,"source pin "+Path(file).name)
    return raw


def exact(x,d):
    y,r=divmod(x,d)
    need(r==0,"nonliteral stock division")
    return y


def reduce_pair(a,b):
    need(a>0 and b>0,"positive ratio")
    q=gcd(a,b)
    return exact(a,q),exact(b,q)


def split3(n):
    need(n>0,"positive valuation input")
    lo,hi=0,1
    while n%3**hi==0:
        lo,hi=hi,2*hi
    while hi-lo>1:
        mid=(lo+hi)//2
        if n%3**mid==0:
            lo=mid
        else:
            hi=mid
    return lo,exact(n,3**lo)


def ternary_core(u,v):
    u,v=reduce_pair(u,v)
    i,a=split3(u)
    j,b=split3(v)
    return (a,b),i-j


def floor_log3(n):
    need(n>=1,"log of positive integer")
    lo,hi=0,n.bit_length()
    while hi-lo>1:
        j=(lo+hi)//2
        if 3**j<=n:
            lo=j
        else:
            hi=j
    return lo


def one_direction(core):
    """One exact member of 1<rho<3, or no member, without looping over shifts."""
    u,v=core
    need(u>0 and v>0 and gcd(u,v)==1 and u%3!=0 and v%3!=0,"unit normalized core")
    if u>=v:
        shift=-floor_log3(u//v)
        U,V=u,v*3**(-shift)
    else:
        need(v//u>=1,"positive inverse quotient")
        j=floor_log3(v//u)
        shift=j+int(u*3**j<v)
        U,V=u*3**shift,v
    need(V<=U<3*V and gcd(U,V)==1,"exact normalized powers interval")
    return None if U==V else (U,V,shift)


def middle_phase(z):
    """Recover tau and the common scale exponent in the original middle plus."""
    if not 0<abs(z)<M:
        return None
    return (M+z,M+z) if z<0 else (z,0)


def poly_coeff(u,v,A,S,U):
    """Cleared fixed-energy polynomial in w=h², before stock divisibility."""
    den=u*u*v*v
    return (den*(u*u+v*v),-26*U*den,169*((A*u)**2+(S*v)**2))


def poly_value(poly,x):
    a,b,c=poly
    return (a*x+b)*x+c


def sign(x):
    return (x>0)-(x<0)


def real_clip(u,v,A,S,U,bbox,tbox):
    """Exact real root count diagnostic inside both rounded directed endpoints."""
    lo=max(Fraction(bbox[0],v),Fraction(tbox[0],u))
    hi=min(Fraction(bbox[1],v),Fraction(tbox[1],u))
    if lo>hi:
        return {"real_feasible":False,"reason":"disjoint_endpoint_windows"}
    w0,w1=lo*lo,hi*hi
    poly=poly_coeff(u,v,A,S,U)
    q=Fraction(-poly[1],2*poly[0])
    mid=min(w1,max(w0,q))
    left,low,right=(sign(poly_value(poly,x)) for x in (w0,mid,w1))
    return {"real_feasible":low<=0<=max(left,right),
            "poly_sign_at_left_min_right":[left,low,right],
            "two_distinct_interior_real_scales":(left,low,right)==(1,-1,1)}


def bind_labels(d,t,N,F,G,tau):
    matches=[]
    for label,J,Jc in (("F",F,G),("G",G,F)):
        c=3**(M-tau)*J
        h=3**tau*Jc
        e,r=divmod(d,c)
        k,s=divmod(t,h)
        if r==s==0 and e>0 and k>0 and e*k==N:
            matches.append((label,e,k))
    need(len(matches)<=1,"nontrivial disjoint F/G ownership")
    return matches


def decode(core,A,S,U,N,F,G,bbox,tbox):
    direction=one_direction(core)
    if direction is None:
        return "outside_open_signed_interval",None
    u,v,z=direction
    phase=middle_phase(z)
    if phase is None:
        return "no_middle_phase",None
    tau,j=phase
    h=3**j
    b,t=v*h,u*h
    if A%b or S%t:
        return "not_literal_divisors",None
    a,d=exact(A,b),exact(S,t)
    if not (bbox[0]<=b<=bbox[1] and tbox[0]<=t<=tbox[1]):
        return "outside_fixed_signed_endpoints",None
    L,T=b-13*a,t-13*d
    if (3*L+2*T)%26 or (3*T-2*L)%26:
        return "original_direction",None
    labels=bind_labels(d,t,N,F,G,tau)
    if not labels:
        return "no_literal_phase_label",None
    checked_energy=poly_value(poly_coeff(u,v,A,S,U),h*h)
    need((checked_energy==0)==(169*(a*a+d*d)+b*b+t*t==26*U),"independent exact fixed-energy equality")
    if checked_energy:
        return "fixed_energy_at_literal_scale",None
    return "exact_fixed_U_axes",(a,b,d,t,tau,j,*labels[0])


def signed_windows(C,A,S,B,U):
    W=isqrt(26*(U-B)-1)
    return W,C["inverse_window"](A,-W,-1),C["inverse_window"](S,1,W)


def geometric_witness(R,A,S,a,b,d,t):
    """Literal signed norm checks even for a control outside ordinary height."""
    B,g,Vmax=map(R.__getitem__,("B","G3","U_MAX"))
    L,M0,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    need(a*b==A and d*t==S and L<0<T<V and M0*M0-L*L==52*A and V*V-T*T==52*S,
         "original signed products")
    x,y=exact(3*L+2*T,26),exact(3*T-2*L,26)
    w=(x,y)
    wa=(x+3*a,y-2*a)
    wd=(x+2*d,y+3*d)
    wad=(wa[0]+2*d,wa[1]+3*d)

    def signed(u,v):
        return 2*(u[0]*v[0]-u[1]*v[1]),2*(u[0]*v[1]+u[1]*v[0])

    U=exact(169*(a*a+d*d)+b*b+t*t,26)
    p,q=signed(w,wad),signed(wa,wd)
    need(sum(z*z for z in p)==U*U-B*B and sum(z*z for z in q)==U*U-g*g
         and tuple(y-x for x,y in zip(p,q))==(24*a*d,10*a*d) and (U%64,U%3)==(27,2),
         "literal own receiver Gaussian norms and both heads")
    return U,B<U<=Vmax


def endpoint_adverse(R,C,U,L,T,a,b,d,t,stock,N,F,G,row,bbox,tbox):
    """One actual 577-transfer stock ray with real fixed-U roots and no integral root."""
    A,S,B,g=map(R.__getitem__,("A","S","B","G3"))
    cd=3**row["ell"]*F
    ct=3**(M-row["ell"])*G
    e,k=exact(d,cd),exact(t,ct)
    chosen=(1,5,11,12,13,15,17,18,19,21,23,25,26)
    free=[j for j in range(1,27) if j!=3]
    old=[j for j in free if e%stock[j]==0]
    remove=[j for j in old if j not in chosen]
    add=[j for j in chosen if j not in old]
    minus=prod(stock[j] for j in remove)
    plus=577*prod(stock[j] for j in add)
    need(stock[3]==577 and gcd(minus,plus)==1 and e%minus==0 and k%plus==0,
         "literal named stock transfer")
    ee,kk=exact(e,minus)*plus,exact(k,plus)*minus
    dd,tt=cd*ee,ct*kk
    need(ee*kk==N and dd*tt==S,"literal quotient at endpoint countercontrol")
    own,height=geometric_witness(R,A,S,a,b,dd,tt)
    marked,inert=R["rows"](own)
    need(own%2**32==3392730843 and height and inert,"distinct actual in-height all-inert source control")
    u,v=reduce_pair(tt,b)
    exact_clip=real_clip(u,v,A,S,U,bbox,tbox)
    need(exact_clip["two_distinct_interior_real_scales"],"real signed fixed-energy intersection at the same rational direction")
    core,z=ternary_core(u,v)
    result,_=decode(core,A,S,U,N,F,G,bbox,tbox)
    need(result=="fixed_energy_at_literal_scale" and own!=U,"exact integer obstruction after both real roots pass")
    return {"own_U_tag":own%2**32,"own_all_42_inert":inert,"own_rows":marked,"literal_ek_N":True,
            "named_remove":remove,"named_add":[3,*add],"real_clip":exact_clip,
            "decode_fixed_U":result,"reduced_numerator_denominator_sha256":list(map(R["hexhash"],(u,v))),
            "both_signed_gaussian_products":True,"original_orientation":True}


def main(paths):
    ax,phase,stock,ret,clip=paths
    pin(ret,RETURN_SHA)
    pin(clip,CLIP_SHA)
    R=run_path(ret)
    C=run_path(clip)
    raw=loads(R["bytes_pin"](ax,R["AXES_SHA"],R["AXES_BLOB"]))
    R["bytes_pin"](phase,R["PHASE_SHA"],R["PHASE_BLOB"])
    Q=run_path(phase)
    stock=[int(v,16)**n for v,n in literal_eval(R["bytes_pin"](stock,R["STOCK_SHA"],R["STOCK_BLOB"]).decode("ascii"))]
    A,S,B,g,Vmax=map(R.__getitem__,("A","S","B","G3","U_MAX"))
    F=Q["cyclo"](15504)
    G=exact(Q["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    need(A<S and g==3**M and gcd(A,S)==g and 10*A*A>2*B*B+25
         and gcd(F,G)==gcd(F*G,N)==1 and min(F,G)>1 and N%3!=0
         and prod(stock)*g==S and stock[34:37:2]==[F,G],"authentic global ratio and phase premises")
    need(one_direction((1,1)) is None and pow(3,39,169)==1,"pure ternary ray and real-shift controls")
    receipts=[]
    for i,row in enumerate(raw):
        U,L,M0,T,V,d,t,a,b=Q["anchor"](row,A,S,B,g)
        W,bbox,tbox=signed_windows(C,A,S,B,U)
        core,z=ternary_core(t,b)
        result,axes=decode(core,A,S,U,N,F,G,bbox,tbox)
        need(result=="exact_fixed_U_axes" and axes[:4]==(a,b,d,t),"recover actual phase and exact axes without a phase search")
        _,_,_,_,tau,j,label,e,k=axes
        need(tau==M-row["ell"] and label=="F" and e*k==N,"authentic unfrozen phase recovery")
        u,v=reduce_pair(t,b)
        need(real_clip(u,v,A,S,U,bbox,tbox)["real_feasible"],"actual ratio in exact signed real clip")
        coef=k*exact(a,13)
        c_core,_=ternary_core(coef,1)
        rho_from_core,_=ternary_core(c_core[0]*G,exact(A,13))
        need(rho_from_core==core,"same coefficient core has deterministic ratio and phase")
        # A literal unit-stock control that changes only the ternary phase.
        shift=39
        new_tau=tau+shift
        d1,t1=exact(d,3**shift),t*3**shift
        own,hgt=geometric_witness(R,A,S,a,b,d1,t1)
        zcore,z1=ternary_core(t1,b)
        need(new_tau<M and d1==3**(M-new_tau)*F*e and t1==3**new_tau*G*k
             and zcore==core and z1==z+shift and t1*pow(b,-1,169)%169==t*pow(b,-1,169)%169
             and gcd(b,t1)%169==gcd(b,t)%169
             and t1>3*b and t1>tbox[1] and not hgt
             and not real_clip(*reduce_pair(t1,b),A,S,U,bbox,tbox)["real_feasible"],
             "literal same-family shift keeps orientation/stock but loses real height")
        receipts.append({"target_tag":U%2**32,"phase_without_search":tau,"label":label,
                         "direction_3_valuation":z,"common_scale_exponent":j,
                         "core_sha256":list(map(R["hexhash"],core)),
                         "endpoint_box_sha256":[list(map(R["hexhash"],box)) for box in (bbox,tbox)],
                         "literal_fixed_U_products":True,
                         "same_local_ratio_39_shift":{"new_tau":new_tau,"own_U_tag":own%2**32,
                             "same_ratio_mod169":True,"same_common_scale_mod169":True,
                             "same_exact_coefficient":True,"literal_ek_N":True,"own_heads_and_norms":True,
                             "ordinary_height":False}})
        if i==1:
            control=endpoint_adverse(R,C,U,L,T,a,b,d,t,stock,N,F,G,row,bbox,tbox)
    need(receipts[0]["core_sha256"]!=receipts[1]["core_sha256"],"two genuine core families")
    print(R["canon"]({"receivers":receipts,"fixed_real_clip_countercontrol":control,
                     "N_sha256":R["hexhash"](N)}).decode("ascii"))


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES PHASE STOCK RETURN_REPLAY CLIPPED_REPLAY")
    main(argv[1:])
