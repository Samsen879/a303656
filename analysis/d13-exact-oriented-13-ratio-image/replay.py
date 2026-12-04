#!/usr/bin/env python3
"""Exact oriented 13-adic ratio image and literal stock controls."""
from ast import literal_eval
from hashlib import sha256
from json import loads
from math import gcd,prod
from pathlib import Path
from runpy import run_path
from sys import argv

RETURN_SHA="4b3acc3df5702d054a1e74ed876e5998cc13d4030ff9a921dfa79e76e9f03381"
P=13
R01=(5,44,96,135,148,161)
R02=(18,31,57,83,109,122)


def need(ok,label):
    if not ok:
        raise ValueError(label)


def exact(x,d):
    q,r=divmod(x,d)
    need(r==0,"inexact stock or normalized coefficient")
    return q


def hensel(x,f,df,r):
    """Unique lift of a supplied simple root to 13^r."""
    need(r>=1 and f(x)%P==0 and df(x)%P!=0,"simple root")
    m=P
    for _ in range(1,r):
        digit=exact(f(x),m)
        x+=m*(-digit*pow(df(x),-1,P)%P)
        m*=P
    need(f(x)%m==0,"exact lifted root")
    return x


def directed_trace(b,U,A,S,k):
    """Given b at depth k, produce the unique directed t at the same depth."""
    need(b%P!=0 and A%P==0 and S%P!=0,"correct oriented valuation")
    m=P**k
    a=A*pow(b,-1,m)%m
    K=(26*U-b*b-169*a*a)%m
    C=13*S%m

    def root(offset,phase):
        return hensel(phase%P,lambda x:x*x-K-offset,lambda x:2*x,k)

    plus=root(2*C,5*b)
    minus=root(-2*C,-5*b)
    t=(plus-minus)*pow(2,-1,m)%m
    d=S*pow(t,-1,m)%m
    x=(plus+minus)*pow(2,-1,m)%m
    need(x==13*d%m and (t-5*b)%P==0 and (a*b-A)%m==0 and (d*t-S)%m==0
         and (b*b+t*t+169*(a*a+d*d)-26*U)%m==0,"literal directed trace reconstruction")
    return (a,b%m,d,t)


def ratio_roots(rho,U,A,S,k):
    """All unit b addresses at depth k from a ratio at depth k+1."""
    need(k>=1 and rho%P==5 and U%P!=0,"unit-U oriented ratio")
    m=P**k
    lam=exact(1+rho*rho,P)%m
    shift=P*(A*A+S*S*pow(rho,-2,m))%m
    if lam%P==0:
        return ()
    z0=2*U*pow(lam,-1,P)%P
    signs=[b for b in range(1,P) if b*b%P==z0]
    if not signs:
        return ()
    z=hensel(z0,lambda y:lam*y*y-2*U*y+shift,lambda y:2*lam*y-2*U,k)
    answers=tuple(sorted(hensel(b,lambda x:x*x-z,lambda x:2*x,k) for b in signs))
    need(len(answers)==2,"two exact square-root signs")
    return answers


def readback(rho,b,A,S,k):
    """Raw coordinates at depth k, including literal Gaussian quotients there."""
    # Division by 26 consumes the 13-adic digit, so start with k+1 digits.
    m=P**(k+1)
    a=A*pow(b,-1,m)%m
    t=rho*b%m
    d=S*pow(t,-1,m)%m
    L=b-13*a
    T=t-13*d
    small=P**k
    x=exact(3*L+2*T,P)*pow(2,-1,small)%small
    y=exact(3*T-2*L,P)*pow(2,-1,small)%small
    return a,b%m,d,t,x,y


def exhaustive_low_digit(U,A,S):
    # Direct trace at depth 2. One b digit is enough on each oriented ratio.
    result=[]
    m=P**2
    for j in range(P):
        rho=5+P*j
        hits=[]
        for b in range(1,P):
            a=A*pow(b,-1,m)%m
            t=rho*b%m
            d=S*pow(t,-1,m)%m
            if (169*(a*a+d*d)+b*b+t*t-26*U)%m==0:
                hits.append(b)
        need(tuple(hits)==ratio_roots(rho,U,A,S,1),"exact first ratio digit comparison")
        if hits:
            result.append(rho)
    return tuple(result)


def shifted_prefix_control(b,U,A,S):
    inspected=[]
    for k in (1,2,3):
        depth=k+3
        mod=P**depth
        b1=b+P**k
        t0=directed_trace(b,U,A,S,depth)[3]
        t1=directed_trace(b1,U,A,S,depth)[3]
        rho0=t0*pow(b,-1,mod)%mod
        rho1=t1*pow(b1,-1,mod)%mod
        need((t1-t0)%P**k==0 and (t1-t0)%P**(k+1)!=0
             and (rho1-rho0)%P**(k+1)==0 and (rho1-rho0)%P**(k+2)!=0,
             "exact one-digit ratio ramification")
        inspected.append((k,k,k+1))
    return inspected


def witness(R,row,data,stock,F,G,N,remove,add,tag):
    U,L,M,T,V,d,t,a,b=data
    A,S,B,g,Umax=map(R.__getitem__,("A","S","B","G3","U_MAX"))
    m=22610
    c=3**row["ell"]*F
    h=3**(m-row["ell"])*G
    e,k=exact(d,c),exact(t,h)
    need(e*k==N and c*h*N==S,"literal original plus factorization")
    num=prod(stock[i] for i in add)
    den=prod(stock[i] for i in remove)
    need(gcd(num,den)==1 and e%den==0 and k%num==0,"actual reciprocal factor exchange")
    e1,k1=exact(e,den)*num,exact(k,num)*den
    d1,t1=c*e1,h*k1
    Tmax,ebox,tbox=R["signed_cuts"](L,c)
    T1,V1=t1-13*d1,t1+13*d1
    need(a*b==A and e1*k1==N and d1*t1==S and ebox[0]<=e1<=ebox[1]
         and tbox[0]<=t1<=tbox[1] and 1<=T1<=Tmax and L<0 and V1>T1
         and M*M-L*L==52*A and V1*V1-T1*T1==52*S,"both exact original directed endpoint windows")
    x,y=exact(3*L+2*T1,26),exact(3*T1-2*L,26)
    W=(x,y)
    Wa=(x+3*a,y-2*a)
    Wd=(x+2*d1,y+3*d1)
    Wad=(Wa[0]+2*d1,Wa[1]+3*d1)

    def signed(v,w):
        return 2*(v[0]*w[0]-v[1]*w[1]),2*(v[0]*w[1]+v[1]*w[0])

    own=exact(169*(a*a+d1*d1)+b*b+t1*t1,26)
    pm,pp=signed(W,Wad),signed(Wa,Wd)
    need(own%2**32==tag and (own%64,own%3)==(27,2) and B<own<=Umax
         and sum(z*z for z in pm)==own*own-B*B and sum(z*z for z in pp)==own*own-g*g
         and tuple(q-p for p,q in zip(pm,pp))==(24*a*d1,10*a*d1),"actual own heads and signed Gaussian norms")
    m13=P**4
    rho=t*pow(b,-1,m13)%m13
    rho1=t1*pow(b,-1,m13)%m13
    trace_error=26*(own-U)
    need((t1-t)%P**3==0 and (t1-t)%m13!=0 and trace_error%P**3==0 and trace_error%m13!=0
         and rho!=rho1 and rho%P**3==rho1%P**3,"same local ratio cylinder but different exact joint trace")
    own_roots=ratio_roots(rho1,U,A,S,3)
    same_sign=next(w for w in own_roots if w%P==b%P)
    need(len(own_roots)==2 and (same_sign-b)%P**2==0 and (same_sign-b)%P**3!=0,
         "ratio requires a different actual minus lift exactly one digit earlier")
    a2,b2,d2,t2,xx,yy=readback(rho1,same_sign,A,S,3)
    need((a2*b2-A)%m13==0 and (d2*t2-S)%m13==0 and (169*(a2*a2+d2*d2)+b2*b2+t2*t2-26*U)%m13==0
         and (3*(b2-13*a2)+2*(t2-13*d2)-26*xx)%m13==0
         and (3*(t2-13*d2)-2*(b2-13*a2)-26*yy)%m13==0,
         "allowed ratio reconstructs a different local pair and orientation")
    need(directed_trace(b,U,A,S,4)==(a%m13,b%m13,d%m13,t%m13),
         "original b pins the correct fourth digit")
    L0=b-13*a
    x0=exact(3*L0+2*T,26)
    y0=exact(3*T-2*L0,26)
    need(all(z%P**2==0 and z%P**3!=0 for z in (x-x0,y-y0,own-U)),
         "Gaussian division by 13 consumes exactly one digit")
    marked,inert=R["rows"](own)
    return {"own_U_tag":own%2**32,"own_heads":[27,2],"ordinary_height":True,
            "signed_norms":True,"literal_ek_N":True,"remove_plus_index":remove,"add_plus_index":add,
            "axis_sha256":list(map(R["hexhash"],(a,b,d1,t1))),"target_b_2197":b%P**3,
            "rho_28561_original_then_control":[rho,rho1],"first_failed_raw_trace_depth":4,
            "actual_other_local_b_mod2197":own_roots,"same_sign_required_b_mod2197":same_sign,
            "U_and_Gaussian_coordinate_difference_depth":2,"own_rows":marked,"own_all_42_inert":inert}


def main(paths):
    ax,phase,stock,ret=paths
    need(sha256(Path(ret).read_bytes()).hexdigest()==RETURN_SHA,"return verifier source pin")
    R=run_path(ret)
    rows=loads(R["bytes_pin"](ax,R["AXES_SHA"],R["AXES_BLOB"]))
    R["bytes_pin"](phase,R["PHASE_SHA"],R["PHASE_BLOB"])
    Q=run_path(phase)
    inventory=[int(x,16)**n for x,n in literal_eval(R["bytes_pin"](stock,R["STOCK_SHA"],R["STOCK_BLOB"]).decode("ascii"))]
    A,S,B,g=map(R.__getitem__,("A","S","B","G3"))
    A0=exact(A,P)
    F=Q["cyclo"](15504)
    G=exact(Q["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    need(A0%P==4 and S%P==9 and gcd(A0,N)==1 and prod(inventory)*g==S
         and inventory[34:37:2]==[F,G] and gcd(N,P)==1,"literal D13 phase-labelled factorization")
    summaries=[]
    for i,(row,allowed) in enumerate(zip(rows,(R01,R02),strict=True)):
        data=Q["anchor"](row,A,S,B,g)
        U,L,M,T,V,d,t,a,b=data
        tag=(1694572635,337744603)[i]
        need(U%2**32==tag and U%P==(9,7)[i] and exhaustive_low_digit(U,A,S)==allowed,
             "complete native ratio classification")
        m=P**7
        need(directed_trace(b,U,A,S,7)==(a%m,b%m,d%m,t%m),"actual oriented digit reconstruction")
        rho=t*pow(b,-1,m)%m
        need(b%P**6 in ratio_roots(rho,U,A,S,6),"actual deeper ratio root")
        c=3**row["ell"]*F
        h=3**(22610-row["ell"])*G
        e,k=exact(d,c),exact(t,h)
        v=exact(a,P)
        coefficient=k*v
        need(e*k==N and exact(A0,v)==b and (A0*N)%coefficient==0 and
             (gcd(coefficient,A0),gcd(coefficient,N))==(v,k) and h*coefficient*b==t*A0,
             "literal inverse divisor and coefficient formula")
        modulus=P**2
        scale=A0*pow(h,-1,modulus)%modulus
        forbidden=70*scale%modulus
        need(coefficient%modulus in {x*scale%modulus for x in allowed}
             and ratio_roots(70,U,A,S,1)==(),"actual phase coefficient address")
        snapshot=[]
        for r0 in allowed:
            # These representative lifts exercise the theorem, not a search for stock roots.
            rho0=r0+123*modulus
            bs=ratio_roots(rho0,U,A,S,3)
            need(len(bs)==2 and all(directed_trace(x,U,A,S,3)[3]==rho0*x%P**3 for x in bs),
                 "allowed ratio cylinder has oriented local lift")
            snapshot.append([r0,list(bs)])
        remove,add,own=((8,10,16,20),(1,13,14,21),3371035483) if i==0 else (
                               (8,9,14,21),(11,13,16,20),3331304411)
        summaries.append({"tag":tag,"tau":22610-row["ell"],"U_mod13":U%13,
                          "allowed_ratio_mod169":allowed,"forbidden_common_ratio_mod169":70,
                          "coeff_allowed_mod169":sorted(x*scale%modulus for x in allowed),
                          "coeff_common_forbidden_mod169":forbidden,"actual_coeff_mod169":coefficient%modulus,
                          "actual_ratio_mod169":rho%modulus,"local_lift_examples":snapshot,
                          "prefix_shift_controls":shifted_prefix_control(b,U,A,S),
                          "countercontrol":witness(R,row,data,inventory,F,G,N,remove,add,own)})
    need(set(R01).isdisjoint(R02) and set(R01+R02+(70,))=={5+P*j for j in range(P)},
         "two opposite square classes and one common forbidden cylinder")
    print(R["canon"]({"receivers":summaries,"literal_N_sha256":R["hexhash"](N)}).decode("ascii"))


if __name__=="__main__":
    if len(argv)!=5:
        raise SystemExit("usage: replay.py AXES PHASE STOCK RETURN_REPLAY")
    main(argv[1:])
