#!/usr/bin/env python3
"""Literal inverse quotient owners, cyclotomic obstruction and count bound."""

from ast import literal_eval
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
PINS = loads((HERE / "sources.json").read_bytes())
J = 3**22609
G3 = 3*J
B = 3**92378
A, S = (B-G3)//2, (B+G3)//2
A0 = A//G3


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def pin(role, file):
    data = Path(file).read_bytes()
    check(sha256(data).hexdigest() == PINS["inputs"][role]["sha256"], role+" changed")
    return data


def hx(n):
    return sha256(format(n,"x").encode("ascii")).hexdigest()


def exact(n,d):
    q,r = divmod(n,d)
    check(r==0,"inexact division")
    return q


def ceil(n,d):
    return -((-n)//d)


class Domain(NamedTuple):
    U: int
    F: int
    G: int
    N: int
    L0: int
    L1: int
    t0: int
    t1: int

    def kbox(self,slot):
        if slot == "F":
            return ceil(self.t0,self.G),self.t1//self.G
        check(slot=="G","wrong slot")
        return ceil(S,self.G*self.t1),S//(self.G*self.t0)


def phase_square(C,alpha,slot):
    """Unique residue for the physical k squared given an actual minus owner."""
    beta=exact(A0,alpha)
    modulus=J*J
    check(slot in ("F","G"),"wrong slot")
    energy=26*C.U if slot=="F" else 26*C.U*pow(169,-1,modulus)
    return ((energy-9*beta*beta)*pow(C.G*C.G,-1,modulus))%modulus


def complement_from_minus(C,alpha,slot):
    """Return the uniquely possible k, or None, without factoring N."""
    rho=phase_square(C,alpha,slot)
    k=isqrt(rho)
    lo,hi=C.kbox(slot)
    check(0<lo<=hi<J,"physical complement cap")
    if k*k!=rho or not lo<=k<=hi or C.N%k or (slot=="F" and k%96!=1):
        return None
    return k


def quotient_axes(C,r,slot):
    check(r>0 and A0*C.N%r==0 and gcd(A0,C.N)==1,"wrong quotient dividend")
    alpha,owner=gcd(A0,r),gcd(C.N,r)
    beta,common=exact(A0,alpha),exact(C.N,owner)
    if slot=="F":
        return J*alpha,3*beta,G3*C.F*owner,C.G*common,owner,common
    check(slot=="G","wrong slot")
    return 3*beta,J*alpha,C.G*common,G3*C.F*owner,common,owner


def lift_quotient(C,r,slot):
    """The positive dividend r=q/(2F), with the full literal ordinary tests."""
    a,b,d,t,e,k=quotient_axes(C,r,slot)
    common=k if slot=="F" else e
    check(complement_from_minus(C,gcd(A0,r),slot)==common,"exact phase owner rejection")
    check(a*b==A and d*t==S and e*k==C.N,"literal quotient stocks")
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    check(C.L0<=L<=C.L1 and C.t0<=t<=C.t1 and T>0 and V>T,
          "original signed height")
    check(L*L+T*T==26*(C.U-B) and M*M-L*L==52*A and V*V-T*T==52*S,
          "original signed squares")
    return a,b,d,t,e,k,exact(3*L+2*T,26),exact(3*T-2*L,26)


def order_blocks(C,cyclo):
    check(cyclo(16)==2*17*193 and pow(3,8,17)==16 and pow(3,16,17)==1
          and all(193%p for p in range(2,isqrt(193)+1)),
          "dyadic order or exceptional stock")
    blocks={}
    for d in range(2,8722):
        if 8721%d or d==969:
            continue
        if d==8721:
            blocks[d]=5302369
            check(cyclo(16*d)==C.G*blocks[d],"cofactor of G")
        else:
            blocks[d]=cyclo(16*d)
    blocks[17]=exact(blocks[17],17)
    values=list(blocks.values())
    check(C.N==17**2*193*prod(values) and all(x%2==1 for x in values)
          and all(gcd(x,y)==1 for i,x in enumerate(values) for y in values[:i])
          and all(gcd(x,17*193)==1 for x in values),"exact disjoint owner blocks")
    return blocks


def ordered_count(blocks,max_bits):
    # Evaluate an upper-bound subset polynomial at the exact number 9/10.
    budget=max_bits-1
    top=(10**8+9**4*10**4+9**8)*(10**7+9**7)*10**budget
    bottom=10**15*9**budget
    ledger=[]
    for d,E in blocks.items():
        weight=(16*d+1).bit_length()-1
        capacity=(E.bit_length()-1)//weight
        top*=(10**weight+9**weight)**capacity
        bottom*=10**(weight*capacity)
        ledger.append({"d":d,"bits":E.bit_length(),"weight":weight,"capacity":capacity})
    bound=top//bottom
    check(bound>0,"empty divisor count bound")
    return {"count_upper_bits":bound.bit_length(),"count_sha256":hx(bound),
            "physical_k_weight_budget":budget,"blocks":ledger}


def replay(axes,bridge,phase_path,upstream,stock):
    phase=run_path(str(phase_path))
    cyc=phase["cyclo"]
    U,L,M,T,V,d,t,a,b=phase["anchor"](axes[0],A,S,B,G3)
    check(hx(U)==upstream["U_h"] and U%2**32==1694572635,"full fixed receiver")
    F,G=cyc(15504),exact(cyc(139536),5302369)
    N=exact(S,G3*F*G)
    L0,L1=(int(x,16) for x in bridge["bridge"])
    low_circle=26*(U-B)
    t0=phase["bound_t"](low_circle-L0*L0,S)[1]
    t1=phase["bound_t"](low_circle-L1*L1,S)[0]
    C=Domain(U,F,G,N,L0,L1,t0,t1)
    cuts={"L":list(map(hx,(L0,L1))),"t":list(map(hx,(t0,t1)))}
    check(cuts==upstream["original_cuts"] and A0+1==F*G*N and gcd(A0,N)==1
          and t0*t0>S,"original endpoints and coprime owners")
    boxes=[C.kbox(slot) for slot in ("F","G")]
    check(all(0<lo<=hi<J for lo,hi in boxes) and boxes[1][1]<boxes[0][0],
          "physical k cap or overlap")

    k27={}
    for slot,c in (("F",1),("G",169)):
        k27[slot]=[x for x in range(27) if x%3 and (c*(9+G*G*x*x)-26*U)%27==0]
    check(k27=={"F":[11,16],"G":[5,22]},"exact necessary k addresses")
    blocks=order_blocks(C,cyc)
    shallow={d:E%9 for d,E in blocks.items() if d%9!=0}
    check(shallow=={3:1,17:8,19:1,51:1,57:1,323:1},"actual shallow owner residues")
    residues={17**i*193**b193*8**c17%9
              for i in range(3) for b193 in range(2) for c17 in range(2)}
    no193={17**i*8**c17%9 for i in range(3) for c17 in range(2)}
    check(residues=={1,4,5,8} and residues.isdisjoint(x%9 for x in k27["F"])
          and no193=={1,8} and no193.isdisjoint(x%9 for x in k27["G"]),
          "whole shallow-owner exclusion")

    # Native #3548 plus control, combined with a literal original minus allocation.
    indices=(31,32,15,17,18,20,21)
    k=prod(stock[i] for i in indices)
    check(hx(k)=="e96f4f785dd0cade549021e1e6b284bc454ef3029029da489e1df4e26e4e969a",
          "original public plus control")
    e=exact(N,k)
    alpha=exact(exact(b,G3),5453)*2977
    check(a%2977==0 and A0%alpha==0,"actual moved minus factors")
    beta=exact(A0,alpha)
    a1,b1,d1,t1c=J*alpha,3*beta,G3*F*e,G*k
    L1c,M1c,T1c,V1c=b1-13*a1,b1+13*a1,t1c-13*d1,t1c+13*d1
    E1=169*(a1*a1+d1*d1)+b1*b1+t1c*t1c
    r=e*alpha
    check(a1*b1==A and d1*t1c==S and e*k==N and gcd(A0,r)==alpha and gcd(N,r)==e
          and M1c*M1c-L1c*L1c==52*A and V1c*V1c-T1c*T1c==52*S
          and L0<=L1c<=L1 and t0<=t1c<=t1 and T1c>0 and k%96==1
          and (3*L1c+2*T1c)%26==0 and (3*T1c-2*L1c)%26==0,
          "true native projected owner pair")
    check(quotient_axes(C,r,"F")== (a1,b1,d1,t1c,e,k)
          and quotient_axes(C,r,"G")== (b1,a1,t1c,d1,k,e) and d1<t0,
          "same quotient gives the true reflected stock below the G endpoint")
    drift=E1-26*U
    check(k%243==151 and beta*beta%27==4
          and exact(26*U-(G*k)**2,9)%27==13 and phase["valuation"](drift,3)==4,
          "first failing ternary digit")
    check(complement_from_minus(C,alpha,"F")!=k,"wrong exact recovered k")
    try:
        lift_quotient(C,r,"F")
    except ValueError as exc:
        check(str(exc)=="exact phase owner rejection","unexpected early control failure")
    else:
        raise ValueError("control became a frozen witness")
    return {
        "source_head":PINS["published_upstream_head"],"U_sha256":hx(U),"original_cuts":cuts,
        "k_required_mod27":k27,"F_under_k_mod96_eq_1":[16],
        "N_bits":N.bit_length(),"k_boxes":[list(map(hx,w)) for w in boxes],
        "k_box_high_bits":[w[1].bit_length() for w in boxes],
        "one_witness_per_k_combined":True,"shallow_owner_mod9":shallow,
        "residues_in_restricted_chart_mod9":sorted(residues),
        "residues_without_193_mod9":sorted(no193),
        "count":ordered_count(blocks,max(w[1].bit_length() for w in boxes)),
        "paired_native_control":{"r_sha256":hx(r),"stock_indices":indices,
            "geometric_cuts_and_gaussian_inverse":True,"literal_ek_N":True,
            "k_mod243":k%243,"beta2_mod27":beta*beta%27,"required_beta2_mod27":13,
            "energy_difference_v3":4,"recovered_receiver_mod64":exact(E1,26)%64},
    }


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt")
    pin("phase",argv[3])
    stock=[int(x,16)**e for x,e in literal_eval(pin("stock",argv[5]).decode("ascii"))]
    result=replay(loads(pin("axes",argv[1])),loads(pin("bridge",argv[2])),
                  argv[3],loads(pin("upstream_receipt",argv[4])),stock)
    print(dumps(result,sort_keys=True,separators=(",",":")))
