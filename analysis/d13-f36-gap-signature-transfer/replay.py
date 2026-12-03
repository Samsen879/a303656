#!/usr/bin/env python3
"""Exact 19-digit transfer and tail square cosets for native f36."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import product
from json import dumps, loads
from pathlib import Path
from runpy import run_path

PHASE_SHA="302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
STOCK_SHA="3b3ee0a04e20c9890d499e1ea87b76f930cf784cc143816d17ee926e61c16207"
RECEIPT_SHA="db2b749a3217bd87096fa1446b261bbf7fc9f3f50c9ac55ac0dce3eff647e448"

def need(ok,why):
    if not ok:
        raise ValueError(why)

def pin(path,digest):
    data=path.read_bytes()
    need(sha256(data).hexdigest()==digest,"wrong source SHA: "+path.name)
    return data

def main(raw,phase,old,receipt):
    ceil,crt=old["ceil"],old["crt"]
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    anchors=[phase["anchor"](r,A,S,B,g) for r in loads(raw["axes.json"])]
    tags=[p[0]%2**32 for p in anchors]
    need(tags==receipt["anchors"]==[1694572635,337744603],"changed receiver")
    U,L,M,T,V,d,t,_,_=anchors[0]
    alpha,beta=52*A,26*(U-B)
    L0,L1=(int(a,16) for a in loads(raw["bridge_case.json"])["bridge"])
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts=dict(L=[phase["hx"](n) for n in (L0,L1)],
              t=[phase["hx"](n) for n in (t0,t1)])
    need(cuts==receipt["original_cuts"],"changed directed endpoints")
    F=phase["cyclo"](15504)
    G=phase["exact"](phase["cyclo"](139536),5302369)
    H,J=3**3124*G,3**19486*F
    K0=13*J*phase["exact"](S,H*J)
    N=phase["exact"](K0,13*J)
    ks=phase["exact"](t,H)
    a,b=ceil(J*N,17*t1),J*N//(17*t0)
    need([phase["hx"](x) for x in (a,b)]==receipt["endpoints_x_sha"],"changed x cuts")
    need(receipt["scalar_exact_hits"]==[] and receipt["cap_before_stock"]==16231
         and receipt["family"]["delta_v3_at_least"]==7825,"changed inherited stock theorem")
    base=receipt["family"]["gap_h_mod6137"]
    need(base==1366 and T%19 and V%19==0 and V%361 and alpha%361==0
         and (alpha//361)%19 and H%19,"wrong unit assumptions")

    p,q,r=17**3,19**4,3**1577
    pq=p*q
    modulus=pq*r
    three=ks*pow(221,-1,r)%r
    oldlanes=old["get_lanes"](base,H,K0,T,V,alpha)
    oldsets={v:{x for x,row in oldlanes.items() if row[0]==v} for v in range(3,13)}

    def addresses(lanes):
        output=[]
        for lane,z in product(lanes,(three,-three)):
            x=crt(lane,pq,z,r)
            first=x+modulus*ceil(a-x,modulus)
            output.append((x,first,max(0,(b-first)//modulus+1)))
        return sorted(output)

    # Reidentify the exact certified projected addresses, with no stock scan.
    known=sha256()
    previous=[]
    for v in range(3,13):
        lane=addresses(oldsets[v])
        xs=sorted(first+j*modulus for x,first,n in lane for j in range(n))
        sha=sha256()
        for x in xs:
            word=f"{x:x}|{v}\n".encode()
            sha.update(word)
            previous.append((x,v))
        need([v,len(xs),sha.hexdigest()]==receipt["owner_rows"][v-3],
             "old owner projection differs")
    for x,v in sorted(previous):
        known.update(f"{x:x}|{v}\n".encode())
    need(known.hexdigest()==receipt["projection_sha256"],"wrong old union projection")
    lo_count=(b-a+1)//modulus
    need(lo_count==50,"wrong universal physical width floor")
    need(289*b*b<N and H*(221*b)**2<K0,
         "stock complement or reciprocal trace enters the original box")

    def signature(h,v):
        # Formula independent of the baseline code's signature implementation.
        C=212*(alpha//361)
        a17=70*pow(19,v+2,17)*h*pow(10,-1,17)%17
        A19=70*17*h*pow(C,-1,361)%361
        if v>=5:
            return a17,0
        c=pow(19,v-2,361)*pow(2*(V//19)**2,-1,361)%361
        return a17,19**v*((A19+c*A19*A19)%361)%19**5

    def projection(a17,delta19):
        d17=17**4*a17
        u2=(V//17)**2+d17//17**2
        t2=(T//17)**2+d17//17**2
        roots17=old["quadratic_x"](old["signed_roots"](u2,17,3),t2,H,13,17,3)
        u2=(V//19)**2+delta19//19**2
        v19=[19*x for x in old["signed_roots"](u2,19,3)]
        roots19=old["quadratic_x"](v19,T*T+delta19,H,221,19,4)
        result={crt(x,p,y,q) for x,y in product(roots17,roots19)}
        need(len(result)==16,"wrong exact root chart cardinality")
        return result,roots19

    residue_lifts=[(base+323*j)%6137 for j in range(19)]
    four=[signature(h,4) for h in residue_lifts]
    need(len(set(four))==1 and projection(*four[0])[0]==oldsets[4]
         and len(set(residue_lifts))==19,"mod19^2 to mod19 transfer failed")

    excluded_v4_projection=projection(*signature(base+17,4))[0]
    need(not (excluded_v4_projection&set(oldlanes)),
         "an unlicensed low digit at depth four entered the old stock proof")

    # At v=3 the high gap digit is an affine translation on each signed
    # coefficient root, with a slope fixed by V'/19 and V'(x)' mod19.
    three_sigs=[signature(h,3) for h in residue_lifts]
    digit_slope=70*17*17*pow(212*(alpha//361),-1,19)%19
    baseline,children=projection(*three_sigs[0])
    need(baseline==oldsets[3] and digit_slope,"wrong affine baseline")
    slopes=[]
    for y in children:
        z=221*y
        vy=(H*z+K0*pow(z,-1,q))%q
        dy=221*H-K0*pow(221*y*y,-1,19)
        need(vy%19==0 and (vy//19)%19 and dy%19==2*221*H%19,
             "signed derivative did not reduce")
        slopes.append(digit_slope*pow(2*(vy//19)*dy,-1,19)%19)
    affine_sets=[]
    for j,(a17,delta19) in enumerate(three_sigs):
        lanes,roots19=projection(a17,delta19)
        need((delta19-three_sigs[0][1]-19**4*digit_slope*j)%19**5==0 and
             roots19==sorted((y+19**3*s*j)%q for y,s in zip(children,slopes,strict=True)),
             "affine high-digit transport failed")
        affine_sets.append(lanes)
    full_three=set.union(*affine_sets)
    need(len(full_three)==16*19 and
         len({y%19**3 for y in children})==4,"v=3 affine sets collide")

    # At depth >=5 only the class of h modulo the subgroup generated by 19
    # survives. Compute those two exact projected sets without walking h.
    squares={i*i%17 for i in range(1,17)}
    cyclic={pow(19,v,17) for v in range(8)}
    need(squares==cyclic and base%17 not in squares,"wrong tail character")
    def tail(h):
        return set.union(*(projection(*signature(h,v))[0] for v in range(5,13)))
    old_tail=set.union(*(oldsets[v] for v in range(5,13)))
    same=tail(crt(3,17,1,361))
    other=tail(crt(1,17,base%361,361))
    need(len(old_tail)==len(other)==128 and same==old_tail
         and not (set(oldlanes)&other) and not (affine_sets[1]&set(oldlanes)),
         "wrong tail transfer/disjointness")

    def capacity(lanes):
        return sum(n for _,_,n in addresses(lanes))
    def adverse(lanes,h,v):
        x=min(first for _,first,n in addresses(lanes) if n)
        d17,d19=signature(h,v)
        z=221*x
        local17=(13*H*x+(K0//17**2)*pow(13*x,-1,p))%p
        local19=(H*z+K0*pow(z,-1,q))%q
        need(a<=x<=b and x%pq not in oldlanes and
             (local17*local17-(V//17)**2-17**2*d17)%p==0
             and (local19*local19-V*V-d19)%19**5==0,
             "adverse does not hit its own projected physical class")
        # Keep the literal quotient and test the real directed cuts first.
        e=17*x
        tn=J*N
        den=e
        dn=H*e*den
        Tn=tn-13*dn
        Vn=tn+13*dn
        D=den*den
        need(t0*den<=tn<=t1*den and 0<Tn<Vn and
             L1*L1*D<=beta*D-Tn*Tn<=L0*L0*D and Vn*Vn-Tn*Tn==52*S*D,
             "adverse lost real directed height")
        rem=N%e
        need(rem!=0,"adverse unexpectedly reconstructs literal integer quotient")
        return dict(h=h,v=v,x_h=phase["hx"](x),N_mod_e_h=phase["hx"](rem),
                    original_height=True,literal_divisor=False)

    v3adverse=adverse(affine_sets[1],residue_lifts[1],3)
    hp=crt(1,17,base%361,361)
    tailadverse=adverse(projection(*signature(hp,5))[0],hp,5)
    return dict(anchors=tags,original_cuts=cuts,old_addresses=16231,
                old_projection_sha256=known.hexdigest(),
                minimum_addresses_per_class=lo_count,
                physical_symmetry=dict(stock_complement_outside=True,
                    reciprocal_trace_outside=True,
                    comparison_bit_lengths=[(289*b*b).bit_length(),N.bit_length(),
                        (H*(221*b)**2).bit_length(),K0.bit_length()]),
                base_h=base,v4=dict(covered=19,new=18,
                    h_mod17=base%17,h_mod19=base%19,
                    residues_mod6137=sorted(residue_lifts),addresses=capacity(oldsets[4])),
                tail=dict(covered_per_depth=8*342,new_per_depth=8*342-1,
                    h_mod17_allowed=sorted(base*z%17 for z in squares),
                    inherited_addresses=capacity(old_tail),
                    complementary_capacity_only=capacity(other)),
                v3=dict(affine_digit_numerator=digit_slope,
                    signed_lift_slopes=slopes,
                    total_19_high_digit_capacity_only=capacity(full_three),
                    additional_capacity_only=capacity(full_three-oldsets[3])),
                isolated_adverse=[v3adverse,tailadverse])

if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    for key in ("inputs","phase","stock","receipt"):
        cli.add_argument(key,type=Path)
    args=cli.parse_args()
    pin(args.phase,PHASE_SHA)
    pin(args.stock,STOCK_SHA)
    phase=run_path(str(args.phase))
    stock=run_path(str(args.stock))
    receipt=loads(pin(args.receipt,RECEIPT_SHA))
    raw={n:pin(args.inputs/n,phase["PINS"][n]) for n in ("axes.json","bridge_case.json")}
    print(dumps(main(raw,phase,stock,receipt),sort_keys=True,separators=(",",":")))
