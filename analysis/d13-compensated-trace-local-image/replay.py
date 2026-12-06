#!/usr/bin/env python3
"""Trace discriminants and native prime-power split obstructions."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from json import loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv

RETURN_SHA="4b3acc3df5702d054a1e74ed876e5998cc13d4030ff9a921dfa79e76e9f03381"
COMPACT_SHA="5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d"


def need(ok,label):
    if not ok:
        raise ValueError(label)


def pin(path,digest):
    data=Path(path).read_bytes()
    need(sha256(data).hexdigest()==digest,"source pin "+Path(path).name)
    return data


def exact(x,y):
    v,r=divmod(x,y)
    need(r==0,"nonintegral factor allocation")
    return v


def ceil(x,y):
    return -((-x)//y)


def val(n,p):
    need(n!=0,"finite valuation of nonzero integer")
    r=0
    while n%p==0:
        r+=1
        n//=p
    return r,n


def square_residue(z,p,r):
    """Exact square predicate at a prime power, including zero and 2."""
    z%=p**r
    if z==0:
        return True
    j,u=val(z,p)
    if j%2:
        return False
    k=r-j
    if p==2:
        return u%2**min(k,3)==1
    return pow(u,(p-1)//2,p)==1


def odd_trace(K,C,p,r):
    need(p%2==1,"odd prime trace test")
    return square_residue(K+2*C,p,r) and square_residue(K-2*C,p,r)


def binary_square_prefix(D,r,z,k):
    """Existence of D=x² modulo 2^r with prescribed x mod 2^k."""
    need(0<=k<=r,"valid binary prefix")
    z%=2**k
    D%=2**r
    if D==0:
        return z%2**min(k,(r+1)//2)==0
    j,u=val(D,2)
    if j%2:
        return False
    v=j//2
    n=r-j
    if k<=v:
        return z==0 and square_residue(u,2,n)
    if z%2**v:
        return False
    u0=z//2**v
    if u0%2==0:
        return False
    t=k-v
    if t<=1:
        return square_residue(u,2,n)
    return (u-u0*u0)%2**min(n,t+1)==0


def binary_trace(K,C,r):
    """Exact trace of odd x,y with xy=C modulo 2^r."""
    need(C%2==1 and r>=1,"odd product and positive precision")
    if K%2:
        return False
    k=K//2
    return binary_square_prefix(k*k-C*C,r,1-k,min(r,3))


def implementation_controls():
    count=0
    for p,r in ((3,2),(5,2),(7,2),(19,2),(2,3),(2,5),(2,7),(2,8)):
        m=p**r
        for C in (1,3,5,9,13,117):
            if C%p==0:
                continue
            found={(x*x+C*C*pow(x,-2,m))%m for x in range(1,m) if x%p}
            test=binary_trace if p==2 else lambda K,C,r:odd_trace(K,C,p,r)
            actual={K for K in range(m) if test(K,C,r)}
            need(found==actual,"exact finite trace implementation")
            count+=m
    return count


def endpoint_at_fixed_plus(A,B,Vmax,T):
    W=isqrt(26*(Vmax-B)-T*T)
    need(W>=1 and T>0,"source positive plus cut")

    def cutoff(L,up):
        z=L*L+52*A
        t=isqrt(z)
        return ceil(t+int(t*t!=z)-L,26) if up else (t-L)//26

    lo,hi=cutoff(-1,True),cutoff(-W,False)
    def sign(x,L):
        return A-13*x*x-L*x
    need(sign(lo-1,-1)>0>=sign(lo,-1) and sign(hi,-W)>=0>sign(hi+1,-W),
         "exact signed minus seams at fixed plus")
    return W,lo,hi


def changed_minus(R,atoms,ax,remove,add,n2,d2,expected,r_first):
    U,L,M,T,V,d,t,a,b=ax
    A,S,B,g,Vmax=map(R.__getitem__,("A","S","B","G3","U_MAX"))
    remove_vals=[atoms[i][0] for i in remove]
    add_vals=[atoms[i][0] for i in add]
    den=d2*prod(remove_vals)
    num=n2*prod(add_vals)
    need(A==a*b and S==d*t and a%den==0 and b%num==0 and gcd(den,num)==1,
         "actual literal reciprocal stock exchange")
    aa,bb=exact(a,den)*num,exact(b,num)*den
    W,lo,hi=endpoint_at_fixed_plus(A,B,Vmax,T)
    L0,M0=bb-13*aa,bb+13*aa
    need(aa*bb==A and lo<=aa<=hi and -W<=L0<0<T<V and M0*M0-L0*L0==52*A
         and V*V-T*T==52*S and (3*L0+2*T)%26==0 and (3*T-2*L0)%26==0,
         "same original plus, exact endpoints and Gaussian orientation")
    x,y=(3*L0+2*T)//26,(3*T-2*L0)//26
    w0=(x,y)
    w1=(x+3*aa,y-2*aa)
    w2=(x+2*d,y+3*d)
    w3=(w1[0]+2*d,w1[1]+3*d)

    def pair(v,w):
        x,y=v
        z,t=w
        return 2*(x*z-y*t),2*(x*t+y*z)

    real=exact(169*(aa*aa+d*d)+bb*bb+t*t,26)
    Pm,Pp=pair(w0,w3),pair(w1,w2)
    need(B<real<=Vmax and sum(q*q for q in Pm)==real*real-B*B
         and sum(q*q for q in Pp)==real*real-g*g
         and (Pp[0]-Pm[0],Pp[1]-Pm[1])==(24*aa*d,10*aa*d),
         "actual own energy and both signed Gaussian norms")
    K=26*U-169*aa*aa-bb*bb
    C=13*S
    outcomes=[binary_trace(K,C,r) for r in range(1,9)]
    need(outcomes==[r<r_first for r in range(1,9)] and real!=U
         and (real%2**32,real%64,K%128)==expected,"native first failed trace depth")
    if r_first==7:
        need((K-2*C)%64==16 and exact(K-2*C,16)%8==5,
             "failed odd-square lift of normalized binary discriminant")
    return {"remove":remove_vals,"add":add_vals,"extra_num_den":[n2,d2],
            "actual_owner_2":[val(aa,2)[0],val(bb,2)[0]],
            "own_U_tag":real%2**32,"own_heads":[real%64,real%3],
            "literal_fixed_plus":True,"ordinary_height":True,"signed_norms":True,
            "axes_sha256":list(map(R["hexhash"],(aa,bb,d,t))),
            "minus_axis_cut_sha256":list(map(R["hexhash"],(lo,hi))),
            "target_K_mod128":K%128,"first_failed_binary_depth":r_first,
            "normalized_K_minus_2C_mod8":None if r_first!=7 else exact(K-2*C,16)%8}


def special_classes(R,U):
    A,S,B,Vmax=map(R.__getitem__,("A","S","B","U_MAX"))
    C=13*S
    p=19
    period=192*prod(q*q for q in R["MARKERS"])*prod(q for q in R["INERT"] if q!=p)
    adjust=(3-U)*pow(period,-1,p)%p
    candidate=U+adjust*period
    marks,inert=R["rows"](candidate)
    need(B<candidate<=Vmax and (candidate%64,candidate%3)==(27,2)
         and marks==list(R["MARKERS"]) and inert and candidate%19==3 and val(A,19)[0]==2,
         "native permitted energy congruence class without asserting axes")
    K=26*candidate
    plus,minus=(K+2*C)%p,(K-2*C)%p
    delta=plus*minus%p
    need((plus,minus,delta)==(8,15,6) and square_residue(delta,p,1) and not odd_trace(K,C,p,1),
         "native energy class false discriminant-only acceptance")
    bad=26*(-S+19)
    good=26*(-S+19**2)
    need(odd_trace(bad,C,p,1) and not odd_trace(bad,C,p,2)
         and val(bad+2*C,p)[0]==1,"odd ramified normalized lift failure")
    need(all(odd_trace(good,C,p,r) for r in range(1,6))
         and val(good+2*C,p)[0]==2,"same first residue with ramified lifting allowed")
    E2=R["EXPONENTS"][1]
    need(E2==45220 and pow(3,E2,p)==S*S%p,"ramified classes intrinsically fail actual inert 19")
    return {"inert_compatible_energy_class":{"U_mod19":3,"heads_and_rows_inert":
              {"heads":[27,2],"49_and_42":True},"U_sha256":R["hexhash"](candidate),
               "trace_factors":[plus,minus],"discriminant":delta,"discriminant_only_false":True},
            "ramified_odd_trace_control":{"U_mod19":(-S)%19,"first_failed_depth":2,
                "bad_normalized_valuation":1,"lifting_control_valuation":2,
                "excluded_by_existing_inert_19":True}}


def main(paths):
    ax,phase,ret,compact=paths
    pin(ret,RETURN_SHA)
    pin(compact,COMPACT_SHA)
    R=run_path(ret)
    A,S,B,g,Vmax=map(R.__getitem__,("A","S","B","G3","U_MAX"))
    source=loads(R["bytes_pin"](ax,R["AXES_SHA"],R["AXES_BLOB"]))
    R["bytes_pin"](phase,R["PHASE_SHA"],R["PHASE_BLOB"])
    P=run_path(phase)
    with redirect_stdout(StringIO()):
        C=run_path(compact)
    need(C["A"]==A and C["S"]==S and S%64==25 and 13*S%64==5
         and val(A,2)[0]==4 and exact(A,16)%16==5,"literal plus constant and minus capacity")
    axes=[P["anchor"](row,A,S,B,g) for row in source]
    F=P["cyclo"](15504)
    G=exact(P["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    expected=[(1694572635,14),(337744603,5)]
    anchor_info=[]
    for ax,(tag,k19),row in zip(axes,expected,source,strict=True):
        U,L,M,T,V,d,t,a,b=ax
        e=exact(d,3**row["ell"]*F)
        k=exact(t,3**(22610-row["ell"])*G)
        need(e*k==N,"original literal ek=N at unchanged plus")
        need(U%2**32==tag and (26*U)%19==k19 and (13*S)%19==3
             and (169*d*d+t*t)%128==26 and T%8==4 and a*b==A and d*t==S,
             "authenticated axes and native plus trace image")
        need(((26*U)**2-4*(13*S)**2)%19==8 and not odd_trace(26*U,13*S,19,1),
             "native split obstruction for owner valuation (1,1)")
        anchor_info.append({"tag":tag,"26U_mod19":k19,"discriminant_mod19":8,
                           "binary_plus_image_mod128":26})
    # The complete binary image is one class at all higher depths.
    for r in range(1,10):
        m=2**r
        Cmod=13*S%m
        observed={(x*x+Cmod*Cmod*pow(x,-2,m))%m for x in range(1,m,2)}
        described={x for x in range(m) if (x-26)%2**min(r,7)==0}
        need(observed==described,"exact projected all-depth image theorem control")
    dyadic_owners={}
    for s in (1,2,3):
        dyadic_owners[str(s)]=[u for u in range(1,16,2)
                              if (26*27-169*(2**s*u)**2
                                  -(2**(4-s)*(A//16%128)*pow(u,-1,128))**2)%128==26]
    need(dyadic_owners=={"1":[7,9],"2":[],"3":[1,15]},"complete original binary owner residue classes")
    witnesses=[
        changed_minus(R,C["atoms"],axes[0],(3,15),(4,14),1,1,(1425230971,59,90),7),
        changed_minus(R,C["atoms"],axes[1],(3,12),(6,7),1,1,(4143647355,59,90),7),
        changed_minus(R,C["atoms"],axes[0],(38,),(44,),1,2,(2701435537,17,30),3),
    ]
    print(R["canon"]({"pinned_receivers":anchor_info,"exact_dyadic_owner_classes_mod16":dyadic_owners,"own_U_controls":witnesses,
           "special_classes":special_classes(R,axes[0][0]),
           "exhaustive_small_trace_checks":implementation_controls(),
           "plus_constant_sha256":R["hexhash"](13*S),"unchanged_N_sha256":R["hexhash"](N)}).decode("ascii"))


if __name__=="__main__":
    if len(argv)!=5:
        raise SystemExit("usage: replay.py AXES PHASE RETURN_REPLAY MINUS_STOCK")
    main(argv[1:])
