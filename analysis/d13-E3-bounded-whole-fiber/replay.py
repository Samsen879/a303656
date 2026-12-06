#!/usr/bin/env python3
"""Certify the physical fiber and exact character image of fourteen minus owners."""

from ast import literal_eval
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from sys import argv

HERE=Path(__file__).resolve().parent
PINS=loads((HERE/"sources.json").read_bytes())
PRIMES=(97,577,769)
E3=prod(PRIMES)
J=3**22609
G3=3*J
B=3**92378
A,S=(B-G3)//2,(B+G3)//2
A0=A//G3

POOL=(36,54,72,108,513,612,1836,2584,4104,8721,11628,23256,34884,69768)
INITIAL=(36,54,72,513,4104,34884,69768)
FORCED=(54,513,4104,69768)
SMALL=((36,72),(108,))
LARGE=((34884,),(11628,23256),(1836,2584,8721,11628))
SEEDS=(
    ("F",(2,3,4,8,11,13,15,16,17,21,24,26,28,29,30,33),668356,1199641),
    ("G",(0,2,3,5,9,11,13,14,15,16,17,18,24,25,28,29,30,33),8411170,1998097),
)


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


def phi(a):
    need(69768%a==0,"owner index")
    out=a
    for p in (2,3,17,19):
        if a%p==0:
            out=out//p*(p-1)
    return out


def cube(n):
    return tuple(pow(n,(p-1)//3,p) for p in PRIMES)


def mult(a,b):
    return tuple(x*y%p for x,y,p in zip(a,b,PRIMES))


def group(gs):
    image={(1,1,1)}
    for g in gs:
        old=tuple(image)
        image.update(mult(h,g) for h in old)
        image.update(mult(mult(h,g),g) for h in old)
    return image


def balance_fiber(weights):
    def halves(block):
        out=[((),0)]
        for d in block:
            out += [(idx+(d,),w+weights[d]) for idx,w in out]
        return out
    k=len(POOL)//2
    right=defaultdict(list)
    for idx,w in halves(POOL[k:]):
        right[w].append(idx)
    target=sum(weights[d] for d in INITIAL)
    result={a+b for a,w in halves(POOL[:k]) for b in right[target-w]}
    expected={tuple(sorted(FORCED+s+l)) for s in SMALL for l in LARGE}
    need(target==32778 and result==expected and len(result)==6,"complete degree fiber")
    return sorted(result)


def position(slot,beta,cut):
    alpha=A0/beta
    L=3*beta-13*J*alpha if slot=="F" else J*alpha-39*beta
    return -1 if L<cut[0] else 1 if L>cut[1] else 0


def energy(K,F,G,N,slot):
    z=exact(N,K)
    return (G3*F*z,G*K,z,K) if slot=="F" else (G*K,G3*F*z,K,z)


def beta_gate(U,slot,d,t):
    result=[]
    for p in PRIMES:
        need(S%p==0 and S%(p*p)!=0 and gcd(p,26*A)==1,"true E3 prime")
        c=(26*U-169*d*d-t*t)%p
        allowed=[]
        for beta in range(1,p):
            alpha=(A0*pow(beta,-1,p))%p
            a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
            if (169*a*a+b*b)%p==c:
                allowed.append(beta)
        need(len(allowed)==4,"literal beta selector")
        result.append(allowed)
    return result


def audit_seed(U,F,G,N,a0,b0,cut,stock,blocks,weights,fiber,relaxed,seed):
    slot,idx,num,den=seed
    K=prod(stock[i] for i in idx)
    d,t,e,k=energy(K,F,G,N,slot)
    T,V=t-13*d,t+13*d
    need(d*t==S and e*k==N and 1<gcd(K,E3)<E3 and cut[2]<=t<=cut[3] and 0<T<V
         and (K%96==1 and K%27==16 if slot=="F" else K%27 in (5,22)),
         "true plus stock and physical cut")
    exact(a0,num)
    alpha_init=exact(exact(b0,G3),den)*num
    beta_init=exact(A0,alpha_init)
    chosen=prod(blocks[d] for d in INITIAL)
    other=prod(blocks[d] for d in POOL if d not in INITIAL)
    beta_fixed=exact(beta_init,chosen)
    alpha_fixed=exact(alpha_init,other)

    lower,upper=Fraction(1),Fraction(1)
    for i,C in blocks.items():
        q=Fraction(C,3**weights[i])
        if i in INITIAL:q=1/q
        lower*=min(1,q)
        upper*=max(1,q)
    lo,hi=Fraction(499,500),Fraction(127,125)
    need(lo<lower<=1<=upper<hi,"exact normalized ratio envelope")
    brackets=tuple(position(slot,beta_init*q,cut) for q in (hi/3,lo,hi,3*lo))
    need(brackets==((-1,0,0,1) if slot=="F" else (1,0,0,-1)),
         "complete physical degree separation")

    exact_gate=beta_gate(U,slot,d,t)
    cube_gate=[{pow(beta,(p-1)//3,p) for beta in lane} for p,lane in zip(PRIMES,exact_gate)]
    start=cube(beta_init)
    coset={mult(start,sig) for sig in relaxed}
    relaxed_hits=sorted(x for x in coset if all(a in b for a,b in zip(x,cube_gate)))
    ledger=[]
    for ids in fiber:
        beta=beta_fixed*prod(blocks[i] for i in ids)
        alpha=alpha_fixed*prod(blocks[i] for i in POOL if i not in ids)
        a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
        L,M=b-13*a,b+13*a
        r=alpha*exact(N,K)
        need(alpha*beta==A0 and a*b==A and gcd(A0,r)==alpha and gcd(N,r)==N//K
             and cut[0]<=L<=cut[1] and (3*L+2*T)%26==0 and (3*T-2*L)%26==0
             and M*M-L*L==52*A and V*V-T*T==52*S,"actual whole choice on literal axes")
        raw_U=exact(169*(a*a+d*d)+b*b+t*t,26)
        R=exact(b*b+t*t-169*(a*a+d*d),26)
        Hplus,Hminus=a*t+b*d,a*t-b*d
        need(L*L+T*T==26*(raw_U-B) and 0<Hminus<Hplus
             and R*R+Hplus*Hplus==raw_U*raw_U-G3*G3
             and R*R+Hminus*Hminus==raw_U*raw_U-B*B,"literal control norms")
        re=tuple(beta%p for p in PRIMES)
        sig=cube(beta)
        new=cube(exact(beta_init,prod(blocks[d] for d in INITIAL if d not in ids))
                 *prod(blocks[d] for d in ids if d not in INITIAL))
        need(new==sig,"literal whole-block transfer")
        ledger.append({
            "owner_indices":list(ids),"beta_sha256":hx(beta),"r_sha256":hx(r),
            "CRT":re,"cubes":sig,"other_receiver_heads":[raw_U%64,raw_U%3],
            "cube_pass":all(v in w for v,w in zip(sig,cube_gate)),
            "exact_pass":all(v in w for v,w in zip(re,exact_gate)),
            "ordinary_ek_N_both_cuts_gaussian":True,
        })
    histogram=Counter(s["cubes"] for s in ledger)
    count=sum(r["cube_pass"] for r in ledger)
    need(len(histogram)==4 and list(sorted(histogram.values()))==[1,1,2,2]
         and len({s["beta_sha256"] for s in ledger})==6
         and count==(0 if slot=="F" else 1) and not any(s["exact_pass"] for s in ledger),
         "native vs relaxed character and exact fibers")
    need(relaxed_hits==([(35,363,360)] if slot=="F" else [(61,213,360)]),
         "abstract character coset")
    if slot=="G":
        witness=next(s for s in ledger if s["cube_pass"])
        need(witness["CRT"]==(83,338,401) and exact_gate[1]==[31,63,514,546],
             "native cube-only adverse")
    return {
        "slot":slot,"K_sha256":hx(K),"E3_part":gcd(K,E3),
        "ratio_envelope_check":[lo.numerator,lo.denominator,hi.numerator,hi.denominator],
        "physical_brackets":brackets,"exact_gate":exact_gate,
        "relaxed_cube_hits":relaxed_hits,"cube_hits":count,"exact_hits":0,"rows":ledger,
    }


def replay(axes,bridge,phase_path,upstream,stock):
    ph=run_path(str(phase_path))
    U,_,_,_,_,_,_,a,b=ph["anchor"](axes[0],A,S,B,G3)
    need(hx(U)==upstream["U_h"] and U%2**32==1694572635,"fixed complete receiver")
    cyc=ph["cyclo"]
    F,G=cyc(15504),exact(cyc(139536),5302369)
    N=exact(S,G3*F*G)
    need(prod(stock)*G3==S and stock[34]==F and stock[36]==G
         and gcd(A0,N)==1 and cyc(48)==E3,"actual divisible stock")
    L0,L1=(int(s,16) for s in bridge["bridge"])
    beta=26*(U-B)
    t0=ph["bound_t"](beta-L0*L0,S)[1]
    t1=ph["bound_t"](beta-L1*L1,S)[0]
    cuts={"L":list(map(hx,(L0,L1))),"t":list(map(hx,(t0,t1)))}
    need(cuts==upstream["original_cuts"],"original endpoints")
    blocks={d:cyc(d) for d in POOL}
    for i,C in blocks.items():
        need(C>1 and C%26==1 and A0%C==0,"whole transferable owner")
        need(all(gcd(C,D)==1 for j,D in blocks.items() if j<i),"overlapping chosen owner atoms")
    weights={d:phi(d) for d in POOL}
    fiber=balance_fiber(weights)
    relaxed=group(cube(C) for C in blocks.values())
    s=(61,1,360)
    t=(1,363,408)
    need(len(relaxed)==9 and relaxed==group((s,t)),"relaxed cube group")
    baseline=prod(blocks[i] for i in INITIAL)
    actual=Counter(cube(prod(blocks[i] for i in ids)*pow(baseline,-1,E3)%E3)
                   for ids in fiber)
    need(actual=={(1,1,1):2,s:2,t:1,mult(s,t):1},"actual relative cube image")
    data=[audit_seed(U,F,G,N,a,b,(L0,L1,t0,t1),stock,blocks,weights,fiber,relaxed,seed)
          for seed in SEEDS]
    return {
        "head":PINS["published_upstream_head"],"U_sha256":hx(U),"original_cuts":cuts,
        "pool":[[d,weights[d],cube(blocks[d])] for d in POOL],
        "initial_beta_owners":INITIAL,"native_degree":sum(weights[d] for d in INITIAL),
        "relaxed_group":sorted(relaxed),"actual_relative_image":[[x,n] for x,n in sorted(actual.items())],
        "slots":data,
    }


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt")
    read("phase",argv[3])
    stock=[int(x,16)**e for x,e in literal_eval(read("stock",argv[5]).decode("ascii"))]
    out=replay(loads(read("axes",argv[1])),loads(read("bridge",argv[2])),
               argv[3],loads(read("upstream_receipt",argv[4])),stock)
    print(dumps(out,sort_keys=True,separators=(",",":")))
