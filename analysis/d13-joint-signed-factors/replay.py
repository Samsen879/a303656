#!/usr/bin/env python3
"""Native D13 joint signed-factor loads and a bounded CRT exclusion."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

UPSTREAM_SHA = "302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
ATOMS = (101,131,139,9187)


def need(ok, message):
    if not ok:
        raise ValueError(message)


def crt(a,n,b,p):
    return a+n*((b-a)*pow(n,-1,p)%p),n*p


def z_forms(z,ks,G,J):
    return z-ks,z+ks,G*z*ks-J,G*z*ks+J


def q_forms(q,qs,g,a0):
    return q-qs,q+qs,g*q*qs-a0,g*q*qs+a0


def slots(forms, prime, power):
    return [j for j,v in enumerate(forms) if v%prime**power==0]


def signed_lanes(up, box, scale, ks, N):
    lane=up["exact_lane"]
    digest=up["hx"]
    width=box[1]-box[0]
    R=prod(ATOMS)
    s=up["least_ternary_width"](width//R)
    t=3**s
    need(R*(t//3)<=width<R*t,"exact interval-width control")
    # Each CRT sign is independent and counted exactly once.
    lanes=[(0,1,())]
    for p in ATOMS+(t,):
        nxt=[]
        for a,n,signs in lanes:
            for sig in (-1,1):
                b,m=crt(a,n,sig*ks,p)
                nxt.append((b,m,signs+(sig,)))
        lanes=nxt
    mod=R*t
    need(len(lanes)==32 and len({v for v,_,_ in lanes})==32,"overlapping lanes")
    inv=pow(scale,-1,mod)
    rows=[]
    for a,m,signs in lanes:
        n,c=lane(box,a*inv%mod,m)
        need(c in (0,1) and m==mod,"unexpected number of representatives")
        if c:
            need(all((scale*n-sig*ks)%p==0 for sig,p in zip(signs,ATOMS+(t,),strict=True)),
                 "wrong signed lane")
            rows.append(dict(signs=signs,address_h=digest(n),remainder_h=digest(N%n),
                             divides_N=N%n==0))
    old=sum(lane(box,sig*ks*pow(scale,-1,t)%t,t)[1] for sig in (-1,1))
    return dict(s=s,delta_from=6248+s,joint_candidates=len(rows),ternary_only=old,
                all_fail_stock=not any(row["divides_N"] for row in rows),rows=rows)


def placement_controls(up,F_box,q_box,ks,qs,G,J,g,a0,N,owners):
    lane=up["exact_lane"]

    def place(box, a, exponent, b, power):
        v,m=crt(a,3**exponent,b,power)
        result,count=lane(box,v,m)
        need(count>0,"control outside genuine coefficient box")
        return result

    rows=[]
    for role,p,eta in owners:
        if role in ("W2","W4"):
            q=place(q_box,qs,6249,-qs,p)
            z=place(F_box,ks,1,ks,p*p)
            bad_z=place(F_box,ks,1,ks+p,p*p)
            vq=q_forms(q,qs,g,a0)
            vz=z_forms(z,ks,G,J)
            bad=z_forms(bad_z,ks,G,J)
            expected_q=[1,3 if eta==1 else 2]
            need(slots(vq,p,1)==expected_q and slots(vz,p,1)==[0] and
                 slots(vz,p,2)==[0] and slots(bad,p,1)==[0] and
                 slots(bad,p,2)==[],"failed W reciprocal placement")
            mutated="z"
        else:
            z=place(F_box,ks,1,-ks,p)
            q=place(q_box,qs,6249,qs,p*p)
            bad_q=place(q_box,qs,6249,qs+p,p*p)
            vz=z_forms(z,ks,G,J)
            vq=q_forms(q,qs,g,a0)
            bad=q_forms(bad_q,qs,g,a0)
            expected_z=[1,3 if eta==1 else 2]
            need(slots(vz,p,1)==expected_z and slots(vq,p,1)==[0] and
                 slots(vq,p,2)==[0] and slots(bad,p,1)==[0] and
                 slots(bad,p,2)==[],"failed TV reciprocal placement")
            mutated="q"
        need(N%z!=0 and a0%q!=0,"modular probe was mislabeled")
        rows.append(dict(role=role,p=p,z_slots=slots(vz,p,1),q_slots=slots(vq,p,1),
                         mutation=mutated,mutation_square_slots=slots(bad,p,2),
                         local_only=True))
    return rows


def main(raw,up):
    old=up["main"](raw)
    rows,bridge=up["loads"](raw["axes.json"]),up["loads"](raw["bridge_case.json"])
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    exact=up["exact"]
    cyclo=up["cyclo"]
    U,L,M,T,V,d,t,_,_=up["anchor"](rows[0],A,S,B,g)
    alpha,beta=52*A,26*(U-B)
    a0=exact(alpha,g)
    L0,L1=[int(x,16) for x in bridge["bridge"]]
    t0=up["bound_t"](beta-L0*L0,S)[1]
    t1=up["bound_t"](beta-L1*L1,S)[0]
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    H0,J0=3**3124*G,3**19486*F
    J=13*3**16362*F*N
    ks,es=exact(t,H0),exact(d,J0)
    qs=exact(M+L,g)
    need(es*ks==N and ks==exact(N,es) and H0*J0*N==S and
         exact(13*J0*N,3**3124)==J and qs%3==2 and a0%qs==0,
         "wrong original coefficient identities")
    need(t==3**3124*G*ks and T*ks==3**3124*(G*ks**2-J) and
         V*ks==3**3124*(G*ks**2+J) and
         g*qs**2-a0==2*qs*L and g*qs**2+a0==2*qs*M,
         "wrong original signed slot identities")
    F_box=(up["ceildiv"](t0,H0),t1//H0)
    G_box=(up["ceildiv"](J0*N,t1),J0*N//t0)
    F_z=F_box
    G_z=tuple(13*v for v in G_box)

    part=17*3**3124
    W2,Tg,W4,Vg=exact(-L,2),exact(T,116*part),exact(M,34),exact(V,38*part)
    need(gcd(Tg,Vg)==1,"wrong original TV gcd")
    # Each W stock is checked independently against the original TV factors.
    unit_checks=dict(
        tv_for_z=gcd(Tg*Vg,2*G*J*ks*N),
        tv_for_q=gcd(Tg*Vg,2*g*a0*qs*L*M),
        w2_for_z=gcd(W2,2*G*J*ks*N*T*V),
        w4_for_z=gcd(W4,2*G*J*ks*N*T*V),
        w2_for_q=gcd(W2,2*g*a0*qs),
        w4_for_q=gcd(W4,2*g*a0*qs))
    need(all(v==1 for v in unit_checks.values()),"unit assumptions lost")
    need(all(all(p%i for i in range(2,isqrt(p)+1)) for p in ATOMS+(244843,10477)),
         "wrong prescribed primes")
    need(all(Tg%p==0 and Tg%(p*p)!=0 for p in ATOMS[:3]) and
         Vg%9187==0 and Vg%(9187**2)!=0 and min(isqrt(W2),isqrt(W4))>9187 and
         W2%244843==W4%10477==0 and
         all((2*52*S*b*(52*S+b))%p for b in (beta,beta+alpha) for p in ATOMS),
         "wrong retained-prime ownership or reduction")
    joint={name:signed_lanes(up,box,scale,ks,N) for name,box,scale in
           (("F",F_box,1),("G",G_box,13))}
    need([(r["s"],r["joint_candidates"],r["ternary_only"],r["all_fail_stock"])
          for r in joint.values()]==[(1584,18,19530643165,True),
                                     (1581,11,13636168019,True)],
         "wrong native lane ledger")

    heights={}
    for name,box in (("F",F_z),("G",G_z)):
        # v3(z²-ks²)>=1 in the genuine three-loss scope.
        tv=max(abs(z*z-ks*ks) for z in box)//3
        four=[max(abs(v),abs(w)) for v,w in
              zip(z_forms(box[0],ks,G,J),z_forms(box[1],ks,G,J),strict=True)]
        wp=isqrt(max(four))
        need(wp.bit_length()<old["retained_W_height"][-1]["bits"],
             "no strict W prime-power gain")
        heights[name]=dict(tv_upper_bits=tv.bit_length(),tv_upper_h=up["hx"](tv),
                           w_prime_power_upper_bits=wp.bit_length(),
                           w_prime_power_upper_h=up["hx"](wp),
                           slot_bits=[u.bit_length() for u in four])
    q_box=up["signed_q_intervals"](alpha,g,L0,L1)[0]
    tests=placement_controls(up,F_box,q_box,ks,qs,G,J,g,a0,N,
                             (("W2",244843,1),("W4",10477,-1),
                              ("T",101,1),("V",9187,-1)))
    return dict(anchors=old["anchors"],original_cuts=old["original_cuts"],
                phase_fibers=old["phase_fibers"],locks=prod(ATOMS),unit_checks=unit_checks,
                exact_exclusions=joint,phase_heights=heights,slot_controls=tests,
                original_stock_controls=old["genuine_stock_controls"])


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("upstream",type=Path)
    args=cli.parse_args()
    need(sha256(args.upstream.read_bytes()).hexdigest()==UPSTREAM_SHA,"wrong phase interface")
    up=run_path(str(args.upstream))
    raw={n:up["pin"](args.inputs/n,h) for n,h in up["PINS"].items()}
    print(dumps(main(raw,up),sort_keys=True,separators=(",",":")))
