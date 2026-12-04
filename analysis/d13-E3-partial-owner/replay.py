#!/usr/bin/env python3
"""Replay the E3 mixed-owner gate on both D13 energy branches."""

from ast import literal_eval
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

HERE = Path(__file__).resolve().parent
PINS = loads((HERE / "sources.json").read_bytes())
PRIMES = (97,577,769)
BLOCK = prod(PRIMES)
J = 3**22609
G3 = 3*J
B = 3**92378
A, S = (B-G3)//2, (B+G3)//2
A0 = A//G3

# role, actual label, stock indices for common K, exact minus-owner move
CONTROLS = (
    ("excluded_F","F",(0,4,9,10,14,16,20,21,31,32),(2977,5453)),
    ("excluded_G","G",(1,5,13,14,15,16,18,20,31,32),(3194,779)),
    ("local_F","F",(2,3,4,8,11,13,15,16,17,21,24,26,28,29,30,33),(2977,5453)),
    ("local_G","G",(0,2,3,5,9,11,13,14,15,16,17,18,24,25,28,29,30,33),(3194,779)),
)


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def pin(role, file):
    data=Path(file).read_bytes()
    check(sha256(data).hexdigest()==PINS["inputs"][role]["sha256"],role+" changed")
    return data


def hx(n):
    return sha256(format(n,"x").encode("ascii")).hexdigest()


def exact(n,d):
    q,r=divmod(n,d)
    check(r==0,"inexact division")
    return q


def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))


def square_roots(p):
    roots=[[] for _ in range(p)]
    for k in range(p):
        roots[k*k%p].append(k)
    return roots


def table(U,p):
    roots=square_roots(p)
    U_p,A_p=U%p,A%p
    energy_a={(169*a*a+(A_p*pow(a,-1,p))**2)%p for a in range(1,p)}
    common={}
    for signal in range(1,p):
        c=(26*U_p-signal*signal)%p
        lower,upper=(c-26*A_p)%p,(c+26*A_p)%p
        good=bool(roots[lower] and roots[upper])
        check(good==(c in energy_a),"mod-p energy and two roots disagree")
        if good:
            check(lower!=0 and upper!=0,"unexpected singular allowed signal")
            common[signal]=(lower,upper)
    both={x for x in common if 13*x%p in common}
    return roots,common,both


def signal_from_owner(K,N,F,G,p):
    """Return the actual unit plus coordinate before swapping the two axes."""
    if K%p==0:
        lane=exact(K,p)%p
        check(lane!=0,"not a single E3 prime allocation")
        raw=(G3*F*exact(N,p)*pow(lane,-1,p))%p
        return True,lane,raw
    return False,K%p,G*K%p


def read_row(U,K,N,F,G,p,slot,roots):
    in_K,lane,raw=signal_from_owner(K,N,F,G,p)
    # The F active coordinate is d when p|K and t when p does not
    # divide K. The G reflection puts the coefficient 13 on the other.
    F_signal=raw*(13 if in_K else 1)%p
    G_signal=raw*(1 if in_K else 13)%p
    x=F_signal if slot=="F" else G_signal
    L2,M2=(26*(U-A)-x*x)%p,(26*(U+A)-x*x)%p
    den=6 if slot=="F" else 78
    allowed=sorted({
        (M+L if slot=="F" else M-L)*pow(den,-1,p)%p
        for L in roots[L2] for M in roots[M2]
    })
    check(len(allowed) in (0,4),"unexpected beta address multiplicity")
    labels={}
    for key,v in (("F",F_signal),("G",G_signal)):
        labels[key]=all(roots[(26*(U+s*A)-v*v)%p] for s in (-1,1))
    return {
        "p":p,"K_owns_p":in_K,"K_unit_lane":lane,"F_signal":F_signal,"G_signal":G_signal,
        "both_energy_branches":labels,
        "signed_square_residues":[L2,M2],"allowed_beta":allowed,
    }


def hensel_square(n,root,p):
    return (root+p*(exact(n-root*root,p)*pow(2*root,-1,p)%p))%(p*p)


def paired_control(U,F,G,N,anc_a,anc_b,cuts,rows,spec):
    name,slot,idx,(num,den)=spec
    L0,L1,t0,t1=cuts
    K=prod(rows["stock"][i] for i in idx)
    z=exact(N,K)
    mask=gcd(K,BLOCK)
    check(1<mask<BLOCK and K%27 in ([16] if slot=="F" else [5,22])
          and (slot=="G" or K%96==1),"literal partial owner or low phase")
    exact(anc_a,num)
    alpha=exact(exact(anc_b,G3),den)*num
    beta=exact(A0,alpha)
    r=alpha*z
    check(gcd(A0,r)==alpha and gcd(N,r)==z and (A0*N)%r==0
          and slot in ("F","G"),"inverse quotient owner")
    if slot=="F":
        a,b,d,t,e,k=J*alpha,3*beta,G3*F*z,G*K,z,K
    else:
        a,b,d,t,e,k=3*beta,J*alpha,G*K,G3*F*z,K,z
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    check(a*b==A and d*t==S and e*k==N and
          L0<=L<=L1 and t0<=t<=t1 and 0<T<V
          and (3*L+2*T)%26==0 and (3*T-2*L)%26==0
          and M*M-L*L==52*A and V*V-T*T==52*S,"native paired stocks and both physical cuts")
    actual_U=exact(169*(a*a+d*d)+b*b+t*t,26)
    check(actual_U!=U and L*L+T*T==26*(actual_U-B),"control receiver distinction")
    check(a%(3*J)!=0 and b%3==0 and b%9!=0 if slot=="F" else
          b%(3*J)!=0 and a%3==0 and a%9!=0,"literal minus phase")
    R=exact(b*b+t*t-169*(a*a+d*d),26)
    plus,minus=a*t+b*d,a*t-b*d
    check(0<minus<plus and R*R+plus*plus==actual_U*actual_U-G3*G3
          and R*R+minus*minus==actual_U*actual_U-B*B,"signed simultaneous control norms")
    sigma=1 if slot=="F" else -1
    data=[]
    sq_L=26*(U-A)-169*d*d-t*t
    sq_M=26*(U+A)-169*d*d-t*t
    for p in PRIMES:
        roots=rows[p]
        row=read_row(U,K,N,F,G,p,slot,roots)
        sign=(-sigma if row["K_owns_p"] else sigma)
        check((minus-sign*plus)%p==0 and (minus-sign*plus)%(p*p)!=0
              and (minus+sign*plus)%p!=0,"second norm sign and first exact depth")
        check([sq_L%p,sq_M%p]==row["signed_square_residues"],"literal branch signal")
        row["second_norm_sign_at_p"]=sign
        row["beta_residue_of_ordinary_control"]=beta%p
        if row["allowed_beta"]:
            Lp=hensel_square(sq_L,roots[sq_L%p][0],p)
            Mp=hensel_square(sq_M,roots[sq_M%p][0],p)
            am=(Mp-Lp)*pow(26,-1,p*p)%(p*p)
            bm=(Mp+Lp)*pow(2,-1,p*p)%(p*p)
            check((am*bm-A)%(p*p)==0 and (Lp*Lp+T*T-26*(U-B))%(p*p)==0
                  and (Mp*Mp-Lp*Lp-52*A)%(p*p)==0,"literal stock local lift at p squared")
            row["local_lift_mod_p2"]=[am,bm]
        data.append(row)
    fail=[row["p"] for row in data if not row["allowed_beta"]]
    check(bool(fail)==name.startswith("excluded"),"wrong adverse or local control")
    return {
        "name":name,"slot":slot,"indices":list(idx),"K_sha256":hx(K),"E3_part":mask,
        "r_sha256":hx(r),"K_mod27":K%27,"K_mod96":K%96,"lit_ek_N":True,
        "native_both_cuts_and_gaussian":True,"other_receiver_heads":[actual_U%64,actual_U%3],
        "fixed_receiver_local_failures":fail,"local_rows":data,
    }


def replay(axes,bridge,phase_path,upstream,stock):
    phase=run_path(str(phase_path))
    U,L,M,T,V,d,t,a,b=phase["anchor"](axes[0],A,S,B,G3)
    check(hx(U)==upstream["U_h"] and U%2**32==1694572635,"fixed receiver")
    F,G=phase["cyclo"](15504),exact(phase["cyclo"](139536),5302369)
    N=exact(S,G3*F*G)
    check(gcd(A0,N)==1 and prod(stock)*G3==S and stock[34]==F and stock[36]==G,
          "literal published stock")
    check(phase["cyclo"](48)==BLOCK and all(prime(p) and N%p==0
          and N%(p*p)!=0 and gcd(p,26*A*G3*F*G)==1 for p in PRIMES),
          "single genuine shallow owner")
    L0,L1=(int(x,16) for x in bridge["bridge"])
    beta=26*(U-B)
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts={"L":list(map(hx,(L0,L1))),"t":list(map(hx,(t0,t1)))}
    check(cuts==upstream["original_cuts"],"published original cuts")
    tabs={p:table(U,p) for p in PRIMES}
    local_table=[
        {"p":p,"U":U%p,"A":A%p,"allowed_unit_signals":len(tabs[p][1]),
         "both_coefficients":len(tabs[p][2]),"singular_allowed":0,
         "table_sha256":sha256(dumps(tabs[p][1],sort_keys=True,separators=(",",":")).encode()).hexdigest()}
        for p in PRIMES
    ]
    total=prod(p-1 for p in PRIMES)
    one=prod(len(tabs[p][1]) for p in PRIMES)
    both=prod(len(tabs[p][2]) for p in PRIMES)
    control_rows={"stock":stock,**{p:tabs[p][0] for p in PRIMES}}
    controls=[paired_control(U,F,G,N,a,b,(L0,L1,t0,t1),control_rows,spec) for spec in CONTROLS]
    for control,p,lane in zip(controls[:2],(769,97),(322,56)):
        row=next(row for row in control["local_rows"] if row["p"]==p)
        check(control["E3_part"]==p and row["K_owns_p"] and row["K_unit_lane"]==lane
              and not any(row["both_energy_branches"].values()),"two-label owner exclusion")
    for control in controls[2:]:
        check(all(row["beta_residue_of_ordinary_control"] not in row["allowed_beta"]
                  for row in control["local_rows"]), "fixed beta address adverse")
    return {
        "head":PINS["published_upstream_head"],"receiver_sha256":hx(U),"original_cuts":cuts,
        "shallow_E3":BLOCK,"table":local_table,"controls":controls,
        "per_proper_owner_residues":{
            "total":total,"one_label":one,"both_labels":both,"either_label":2*one-both,
            "neither_label":total-(2*one-both),"fixed_K_beta_classes_at_most":64,
        },
    }


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt")
    pin("phase",argv[3])
    stock=[int(x,16)**e for x,e in literal_eval(pin("stock",argv[5]).decode("ascii"))]
    out=replay(loads(pin("axes",argv[1])),loads(pin("bridge",argv[2])),
               argv[3],loads(pin("upstream_receipt",argv[4])),stock)
    print(dumps(out,sort_keys=True,separators=(",",":")))
