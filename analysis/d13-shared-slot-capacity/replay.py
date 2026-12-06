#!/usr/bin/env python3
"""Two-line D13 slot capacities and short reduced stock-ratio exclusion."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

UP_SHA = "302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
CROSS_SHA = "1f3ab84011dc8fdc3b91cad1888eb7f27a3e0bb8be02ec6c56e0346f82e88367"


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def module(path,pin):
    need(sha256(path.read_bytes()).hexdigest()==pin,"wrong source SHA")
    return run_path(str(path))


def floor_sum(n,m,a,b):
    """sum floor((a*i+b)/m), 0<=i<n, with exact signed coefficients."""
    result=0
    while True:
        x,a=divmod(a,m)
        y,b=divmod(b,m)
        result+=x*n*(n-1)//2+y*n
        top=a*n+b
        if top<m:
            return result
        n,b=divmod(top,m)
        m,a=a,m


def ratio_lanes(up,cross,box,scale,ks,N):
    """Exact reduced rational candidates within the determinant cutoff."""
    L,H=box
    width=H-L
    marks=cross["ATOMS"]+(3,)
    modulus=prod(marks)
    bound=isqrt((modulus*ks-1)//width)
    need(width*bound*bound<modulus*ks<=width*(bound+1)**2,
         "determinant cutoff not maximal")
    residues=[(0,1,())]
    for p in marks:
        next_res=[]
        for a,n,s in residues:
            for eps in (-1,1):
                q,d=cross["crt"](a,n,eps,p)
                next_res.append((q,d,s+(eps,)))
        residues=next_res
    need(len({a for a,_,_ in residues})==32,"duplicate sign lane")
    digest=up["hx"]
    rows=[]
    ray_stock=[]
    for c,m,signs in residues:
        need(m==modulus,"bad CRT denominator")
        d=ks*m
        upper=H-ks*c
        lower=L-ks*c

        def count(b):
            return floor_sum(b,d,upper,upper)+floor_sum(b,d,-lower,-lower)+b

        total=count(bound)
        need(total>=0,"negative lattice count")
        if not total:
            continue
        lo,hi=0,bound
        while hi-lo>1:
            mid=(lo+hi)//2
            if count(mid):
                hi=mid
            else:
                lo=mid
        v0=hi
        k=(upper*v0)//d
        u0=c*v0+m*k
        need(count(v0-1)==0 and count(v0)==1 and L*v0<=ks*u0<=H*v0 and
             u0%modulus==c*v0%modulus,"bad first lattice representative")
        b=gcd(u0,v0)
        u,v=u0//b,v0//b
        # Determinant uniqueness makes all lane points multiples of (u,v).
        phase_step=modulus//gcd(modulus,u-c*v)
        need(v0==v*phase_step and total==bound//v0,
             "wrong exact ray multiplicity")
        anchor_remainder=ks%v
        passes_anchor=(anchor_remainder==0)
        passes=False
        item=dict(signs=signs,count=total,least_pair=[u0,v0],reduced_pair=[u,v],
                  phase_step=phase_step,anchor_remainder=anchor_remainder)
        if passes_anchor:
            z=u*(ks//v)
            need(L<=z<=H and gcd(v,modulus)==1 and phase_step==1,
                 "not a native signed ray")
            passes=(z%scale==0 and N%(z//scale)==0)
            item.update(physical_z_h=digest(z),stock_divides=passes)
            if passes:
                ray_stock.append(digest(z))
        rows.append(item)
    return dict(bound=bound,modulus=modulus,nonempty=len(rows),rows=rows,
                surviving=ray_stock)


def project_original(L,M,T,V,a,b2,b4):
    need(L<0<M and 0<T<V and V*V-T*T==a and T*T+L*L==b2
         and T*T+M*M==b4,"projections do not share the original signed point")
    return (-T*T,L*T*V),(-T*T,M*T*V)


def q_capacity(up,boxes,zbox,ks,qs,G,J1):
    signed=boxes+tuple((-hi,-lo) for lo,hi in boxes)
    ends=[q for box in signed for q in box]
    low=max(abs(q-qs) for q in ends)//3**6249
    high=max(abs(q+qs) for q in ends)
    need((low+1)**2>high,"two powers could fit the plus slot")
    lo,hi=zbox
    zlow=max(abs(lo-ks),abs(hi-ks),abs(lo+ks),abs(hi+ks))
    zhigh=max(abs(G*lo-J1),abs(G*hi-J1),abs(G*lo+J1),abs(G*hi+J1))
    zgate=max(isqrt(zlow),isqrt(isqrt(zhigh)))
    digest=up["hx"]
    return dict(q_minus_gate_bits=low.bit_length(),q_minus_gate_h=digest(low),
                q_plus_capacity_bits=high.bit_length(),q_plus_capacity_h=digest(high),
                at_most_one_over_q_minus=True,
                z_high_capacity_bits=zhigh.bit_length(),z_high_capacity_h=digest(zhigh),
                z_two_slot_gate_bits=zgate.bit_length(),z_two_slot_gate_h=digest(zgate),
                at_most_two_over_z_gate=True,
                q_minus_gate_smaller_than_individual_bound=low<isqrt(zhigh))


def local_counter(up,cross,zbox,qbox,ks,qs,G,J,g,a0,dlo,dhi,N):
    marks=cross["ATOMS"]+(244843,10477)
    z,n=(ks+3)%9,9
    c=(ks*pow(qs,-1,3))%3
    q,m=(qs+c*3**6249)%3**6250,3**6250
    for p in marks:
        z,n=cross["crt"](z,n,ks,p*p)
        sign=-1 if p in (244843,10477) else 1
        q,m=cross["crt"](q,m,sign*qs,p*p)
    z,n_z=up["exact_lane"](zbox,z,n)
    q,n_q=up["exact_lane"](qbox,q,m)
    need(n_z>0 and n_q>0,"countercontrol misses the original real boxes")
    zs=cross["z_forms"](z,ks,G,J)
    ws=cross["q_forms"](q,qs,g,a0)
    pset=[]
    for p,expected in ((244843,[1,3]),(10477,[1,2])):
        need(cross["slots"](zs,p,2)==[0] and cross["slots"](ws,p,1)==expected,
             "false shared-slot control")
        pset.append(dict(prime=p,z_square_slots=[0],q_low_and_high=expected))
    z_num=3**6248*prod(zs)
    z_den=z*z*ks*ks
    q_num=-prod(ws)
    q_den=4*q*q*qs*qs
    modulus=3**6250*prod(p*p for p in marks)
    numer=z_num*q_den-q_num*z_den
    need(gcd(z_den*q_den,modulus)==1 and numer%modulus==0 and numer!=0 and
         up["valuation"](z_num,3)==up["valuation"](q_num,3)==6249,
         "cross congruence or exact mismatch failed")
    need(dlo*z_den<=z_num<=dhi*z_den and dlo*q_den<=q_num<=dhi*q_den and
         N%z!=0 and a0%q!=0,"a control failed original real scope or passed stock")
    return dict(slots=pset,common_modulus_bits=modulus.bit_length(),
                same_Delta_residue=True,exact_Delta_equal=False,
                both_real_Delta_in_cut=True,actual_stock_and_minus_divisor=False,
                both_delta_valuations_3=6249,
                z_h=up["hx"](z),q_h=up["hx"](q),difference_numerator_h=up["hx"](numer))


def main(raw,up,cross):
    old=cross["main"](raw,up)
    rows,bridge=up["loads"](raw["axes.json"]),up["loads"](raw["bridge_case.json"])
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    exact=up["exact"]
    cyclo=up["cyclo"]
    U,L,M,T,V,d,t,_,_=up["anchor"](rows[0],A,S,B,g)
    a,alpha,b2=52*S,52*A,26*(U-B)
    b4=b2+alpha
    a0=exact(alpha,g)
    P2,P4=project_original(L,M,T,V,a,b2,b4)
    need(P2[0]==P4[0] and P2[1]<0<P4[1],"wrong signed projection")
    L0,L1=[int(x,16) for x in bridge["bridge"]]
    t0=up["bound_t"](b2-L0*L0,S)[1]
    t1=up["bound_t"](b2-L1*L1,S)[0]
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    H0,J0=3**3124*G,3**19486*F
    ks,es=exact(t,H0),exact(d,J0)
    J1=13*3**16362*F*es
    J=13*3**16362*F*N
    qs=exact(M+L,g)
    W2,W4=exact(-L,2),exact(M,34)
    need(gcd(W2,W4)==gcd(W2*W4,ks*es*qs)==1 and
         es*ks==N and ks==exact(N,es) and ks*J1==J,"wrong common stock premises")
    F_box=(up["ceildiv"](t0,H0),t1//H0)
    G_box=(up["ceildiv"](J0*N,t1),J0*N//t0)
    G_z=tuple(13*x for x in G_box)
    ranks={branch:ratio_lanes(up,cross,box,sc,ks,N)
           for branch,box,sc in (("F",F_box,1),("G",G_z,13))}
    need([(r["bound"],r["nonempty"],len(r["surviving"])) for r in ranks.values()]
         ==[(1241222,4,0),(2140780,4,0)] and
         all(row["anchor_remainder"]!=0 for r in ranks.values() for row in r["rows"]),
         "wrong native reduced-ratio result")
    # A signed toy control covers the Euclidean update when a or b is negative.
    need(all(floor_sum(n,m,a,b)==sum((a*i+b)//m for i in range(n))
             for n,m,a,b in ((0,7,-5,-6),(13,11,-18,-26),(21,7,18,-52))),
         "wrong signed floor-sum mutator")
    boxes=up["signed_q_intervals"](alpha,g,L0,L1)
    capacity={branch:q_capacity(up,boxes,zbox,ks,qs,G,J1)
              for branch,zbox in (("F",F_box),("G",G_z))}
    case=local_counter(up,cross,F_box,boxes[0],ks,qs,G,J,g,a0,
                       L*L-L0*L0,L*L-L1*L1,N)
    return dict(anchors=old["anchors"],original_cuts=old["original_cuts"],
                phase_fibers=old["phase_fibers"],stock_controls=old["original_stock_controls"],
                separate_unit_checks=old["unit_checks"],cross_W_gcd=1,
                anchor_shared_signed_projection=True,
                capacity=capacity,reduced_ratio=ranks,local_countercontrol=case)


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("phase",type=Path)
    cli.add_argument("cross",type=Path)
    args=cli.parse_args()
    up=module(args.phase,UP_SHA)
    cross=module(args.cross,CROSS_SHA)
    raw={n:up["pin"](args.inputs/n,h) for n,h in up["PINS"].items()}
    print(dumps(main(raw,up,cross),sort_keys=True,separators=(",",":")))
