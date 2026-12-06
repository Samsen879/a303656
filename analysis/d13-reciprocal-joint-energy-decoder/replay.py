#!/usr/bin/env python3
"""Reciprocal primitive-norm screens at the literal #2217 G receiver."""
from contextlib import redirect_stdout
from functools import cache
from fractions import Fraction
from hashlib import sha1,sha256
from io import StringIO
from json import dumps
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv

SHA="9ca6882ef2f0a26968cdafa3f2e82ce6c9ab8adb34bdb776f650663aaefd1fec"
BLOB="552f1acd7ded16f4ea4428984f46504a4116f424"
M=22610
B,g=3**92378,3**M
A,S=(B-g)//2,(B+g)//2
VMAX=isqrt(2*B*B+25)
ROWS=(73,1181,29,5501,53,956353,5301533)
EXP=(20748,45220,13260,184756,15708,20020,12540)
INERT=(7,11,19,23,31,101399)


def need(ok,label):
    if not ok:
        raise ValueError(label)


def exact(x,d):
    y,r=divmod(x,d)
    need(r==0,"literal division")
    return y


def hexhash(x):
    return sha256(format(x,"x").encode()).hexdigest()


@cache
def cyclo(n):
    divisors={d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)}
    return exact(3**n-1,prod(cyclo(d) for d in divisors if d<n))


def val(n,p):
    need(n>0,"positive valuation input")
    lo,hi=0,1
    while n%p**hi==0:
        lo,hi=hi,2*hi
    while hi-lo>1:
        k=(hi+lo)//2
        if n%p**k==0:
            lo=k
        else:
            hi=k
    return lo


def windows(U):
    W=isqrt(26*(U-B)-1)

    def exact_window(product,lo,hi):
        def at(s,up):
            q=s*s+52*product
            x=isqrt(q)
            return (s+x+int(x*x!=q)+1)//2 if up else (s+x)//2
        a,b=at(lo,True),at(hi,False)

        def read(x,T):
            return x*x-13*product-T*x

        need(read(a-1,lo)<0<=read(a,lo) and read(b,hi)<=0<read(b+1,hi),
             "four original signed endpoint seams")
        return a,b

    return W,exact_window(A,1,W),exact_window(S,-W,-1)


def native(a,b,d,t,W,bbox,tbox):
    need(a*b==A and d*t==S and bbox[0]<=b<=bbox[1] and tbox[0]<=t<=tbox[1],
         "literal original global products and both endpoint windows")
    L,M0,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    need(1<=L<=W and -W<=T<=-1 and M0*M0-L*L==52*A and V*V-T*T==52*S,
         "original two signed square differences")
    x,y=exact(3*L+2*T,26),exact(3*T-2*L,26)
    p=(x,y)
    q=(x+3*a,y-2*a)
    r=(x+2*d,y+3*d)
    s=(q[0]+2*d,q[1]+3*d)

    def gaussian(u,v):
        return 2*(u[0]*v[0]-u[1]*v[1]),2*(u[0]*v[1]+u[1]*v[0])

    E=169*(a*a+d*d)+b*b+t*t
    U=exact(E,26)
    P,Q=gaussian(p,s),gaussian(q,r)
    need(B<U<=VMAX and (U%64,U%3)==(27,2)
         and sum(x*x for x in P)==U*U-B*B and sum(x*x for x in Q)==U*U-g*g
         and tuple(y-x for x,y in zip(P,Q))==(24*a*d,10*a*d),
         "own ordinary height, two heads and signed Gaussian norms")
    marks=[]
    for j,p in enumerate(ROWS,1):
        v=[(pow(U,2,p*p)-pow(3,i,p*p))%(p*p) for i in EXP]
        if all((x%p==0)==bool((i&j).bit_count()%2) and x!=0 for i,x in enumerate(v,1)):
            marks.append(p)
    inert=all((pow(U,2,p)-pow(3,i,p))%p for p in INERT for i in EXP)
    return U,marks,inert


def primitive_pair(a,b,d,t):
    plus,minus=gcd(b,t),gcd(a,d)
    P=(b//plus)**2+(t//plus)**2
    Q=(a//minus)**2+(d//minus)**2
    need(g%(plus*minus)==0 and P%3 and Q%3 and P*Q*(plus*minus)**2>=B*B,
         "actual primitive norms and source product bound")
    return P,Q


def clip_energy(U,box_b,box_t):
    """Exact clipped plus-energy range for the native L>0>T sheet."""
    K=26*U

    def trace(x,product):
        return Fraction(x*x,1)+Fraction(169*product*product,x*x)

    blo,bhi=box_b
    tlo,thi=box_t
    # Plus trace decreases on T<0. Minus trace increases on L>0.
    lo=max(26*S+1,ceil_fraction(trace(thi,S)),ceil_fraction(K-trace(bhi,A)))
    hi=min(K-26*A-1,floor_fraction(trace(tlo,S)),floor_fraction(K-trace(blo,A)))
    need(lo<=hi,"nonempty directed clipped energy interval")
    return lo,hi


def ceil_fraction(x):
    return -((-x.numerator)//x.denominator)


def floor_fraction(x):
    return x.numerator//x.denominator


@cache
def common_energy(U,Q):
    K,D=26*U,B*g
    inverse=pow(K*D,-1,Q)
    # 169D/K and D/K are needed as unit addresses on the two sides.
    return (K*K*S*S+169*D*D)*inverse%Q,D*D*inverse%Q


def simultaneous_residue(U,mplus,mminus):
    K,D=26*U,B*g
    need(U%13!=0,"unit receiver at native 13")
    if mplus<13 or mminus<1 or mplus%13 or mplus%169==0 or mminus%13==0:
        return None
    nplus=exact(mplus,13)
    nminus=mminus
    if gcd(nplus,nminus)!=1:
        return None
    Q=nplus*nminus
    if Q<=26*VMAX or gcd(Q,D*K)!=1:
        return None
    # Same rational amount in each component. The residue is independent of their order.
    value,unit_square=common_energy(U,Q)
    # Check each projection using its unit half, without a second large inverse.
    alpha=169*unit_square%nplus
    beta=unit_square%nminus
    need((K*alpha-169*D)%nplus==0 and (K*beta-D)%nminus==0
         and ((value-alpha)*alpha-169*S*S)%nplus==0
         and ((value-169*beta)*beta-S*S)%nminus==0,
         "the two reciprocal unit projections give one energy residue")
    return value,Q


def reconstruct(U,E,phase,F,G,N,bbox,tbox):
    """Recover literal ordered axes only if every signed square and stock condition passes."""
    K=26*U
    roots=(K-E-26*A,K-E+26*A,E-26*S,E+26*S)
    if min(roots)<=0:
        return None
    ell,M0,tt,V=map(isqrt,roots)
    if (ell*ell,M0*M0,tt*tt,V*V)!=roots:
        return None
    # Fixed literal #2217 regular sheet: L>0>T.
    L,T=ell,-tt
    a,ar=divmod(M0-L,26)
    b,br=divmod(M0+L,2)
    d,dr=divmod(V-T,26)
    t,tr=divmod(V+T,2)
    if ar or br or dr or tr or min(a,b,d,t)<=0:
        return None
    if (a*b,d*t)!=(A,S) or not bbox[0]<=b<=bbox[1] or not tbox[0]<=t<=tbox[1]:
        return None
    if (3*L+2*T)%26 or (3*T-2*L)%26 or val(a,3)!=M:
        return None
    e,er=divmod(d,3**(M-phase)*G)
    k,kr=divmod(t,3**phase*F)
    if er or kr or e*k!=N:
        return None
    return a,b,d,t


def screen(U,pair,F,G,N,phase,bbox,tbox):
    mplus,mminus=pair
    cr=simultaneous_residue(U,mplus,mminus)
    if cr is None:
        return {"status":"modulus_or_unit_failure"},None
    E,Q=cr
    lo,hi=clip_energy(U,bbox,tbox)
    row={"energy_residue_sha256":hexhash(E),"product_modulus_bits":Q.bit_length(),
         "energy_residue_bits":E.bit_length(),"clipped_interval_hash":[hexhash(lo),hexhash(hi)]}
    if not lo<=E<=hi:
        return dict(row,status="outside_directed_energy_interval"),None
    axes=reconstruct(U,E,phase,F,G,N,bbox,tbox)
    if axes is None:
        return dict(row,status="no_literal_signed_integer_axes"),None
    a,b,d,t=axes
    # These are the original two congruences, including the untouched factor 13.
    left=(26*U*b*b+169*B*g)%mplus
    right=(26*U*a*a+B*g)%mminus
    row["original_reciprocal_pass"]=[left==0,right==0]
    row["typed_norms_match"]=primitive_pair(*axes)==pair
    if left or right or not row["typed_norms_match"]:
        return dict(row,status="typed_reciprocal_confirmation_failed"),axes
    need(169*d*d+t*t==E and 169*(a*a+d*d)+b*b+t*t==26*U,"exact reconstructed coupled energy")
    return dict(row,status="accepted_literal_fixed_receiver"),axes


def exchange(a,b,remove,add):
    den,num=prod(remove),prod(add)
    need(gcd(den,num)==1 and (num-den)%169==0,"literal exchange keeps old signed ratio")
    return exact(a,den)*num,exact(b,num)*den


def nonunit_control(a,b,d,t,own,minus):
    """At a real source modulus, a t²-only projection allows a false d² address."""
    p=97
    need(minus%p==0 and t%p==0 and gcd(d,minus)==1 and gcd(26*own,minus)==1,
         "native nonunit lift of the projected equation")
    step=exact(minus,p)
    choices=[d+j*step for j in (1,2,3)]
    d0=next(v for v in choices if gcd(v,minus)==1 and (v*v-d*d)%minus)
    need((d0*d0*t*t-S*S)%minus==0 and (26*own*d0*d0-B*g)%minus!=0,
         "projected product passes but typed d-square equation fails")
    return {"actual_nonunit_prime":p,"false_d_square_address_sha256":hexhash(d0*d0%minus),
            "matched_projected_product":True,"original_minus_gate":False,"literal_candidate_uses_unaltered_d":True}


def main(path):
    raw=Path(path).read_bytes()
    need(sha256(raw).hexdigest()==SHA and sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==BLOB,
         "pinned immutable #2217 source")
    with redirect_stdout(StringIO()):
        S0=run_path(path)
    a,b,d,t,U=map(S0.__getitem__,("a","b","d","e","U"))
    need(U%2**32==3605247835 and U%13==3 and gcd(A,S)==g
         and (B//g)**2>13*26*VMAX,"fixed target and enormous joint modulus bound")
    F=cyclo(15504)
    G=exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    phase=M-13
    e,k=exact(d,3**13*G),exact(t,3**phase*F)
    need(e*k==N and N%3!=0,"actual G phase and original quotient")
    W,bbox,tbox=windows(U)
    own,rows,inert=native(a,b,d,t,W,bbox,tbox)
    need(own==U and rows==[73,29,5501,53,956353] and inert,"true fixed receiver and existing gates")
    P,Q=primitive_pair(a,b,d,t)
    dividend=(26*U*t*t-169*B*g)*(26*U*d*d-B*g)
    need(dividend%(exact(P,13)*Q)==0,"fixed-plus shared dividend")
    result,axes=screen(U,(P,Q),F,G,N,phase,bbox,tbox)
    need(result["status"]=="accepted_literal_fixed_receiver" and axes==(a,b,d,t),
         "single residue recovers all four original axes")
    swapped,recovered=screen(U,(13*Q,exact(P,13)),F,G,N,phase,bbox,tbox)
    need(swapped["status"]=="typed_reciprocal_confirmation_failed" and recovered==axes
         and swapped["energy_residue_sha256"]==result["energy_residue_sha256"]
         and swapped["original_reciprocal_pass"]==[False,False] and not swapped["typed_norms_match"],
         "native product-address collision requires both typed gates")
    controls=[]
    for remove,add,tag in (
        ((19,103,3079),(647,12853),2459397019),
        ((409,61561,49637281),(10512289,129349873),2408154075),
    ):
        aa,bb=exchange(a,b,remove,add)
        other,marks,inert=native(aa,bb,d,t,W,bbox,tbox)
        need(other%2**32==tag and other!=U and inert and e*k==N,"actual control at its own receiver")
        pair=primitive_pair(aa,bb,d,t)
        need(dividend%(exact(pair[0],13)*pair[1])!=0,"fixed-plus dividend rejects entire norm pair")
        against_target,_=screen(U,pair,F,G,N,phase,bbox,tbox)
        need(against_target["status"]=="outside_directed_energy_interval","new uniform energy residue exclusion")
        evidence={"own_tag":tag,"own_rows":marks,"own_all_42_inert":inert,
                  "remove":remove,"add":add,"fixed_U_screen":against_target,
                  "fixed_plus_dividend_pass":False}
        if tag==2408154075:
            Wo,bbo,ttb=windows(other)
            native(aa,bb,d,t,Wo,bbo,ttb)
            read,aa_axes=screen(other,pair,F,G,N,phase,bbo,ttb)
            need(read["status"]=="accepted_literal_fixed_receiver" and aa_axes==(aa,bb,d,t),
                 "nonunit actual positive reconstruction at its distinct own receiver")
            evidence["own_U_screen"]=read
            evidence["nonunit_projection_control"]=nonunit_control(aa,bb,d,t,other,pair[1])
        controls.append(evidence)
    print(dumps({"fixed_U_tag":3605247835,"G_tau":phase,"literal_N_sha256":hexhash(N),
                 "positive":result,"fixed_plus_dividend_sha256":hexhash(dividend),"fixed_rows":rows,"source_signed_axes_sha256":list(map(hexhash,axes)),
                 "swapped_order_control":swapped,"native_controls":controls},
                separators=(",",":"),sort_keys=True))


if __name__=="__main__":
    if len(argv)!=2:
        raise SystemExit("usage: replay.py LITERAL_2217.py")
    main(argv[1])
