#!/usr/bin/env python3
"""Replay exact H91 scope, finite arithmetic and negative status controls."""

import argparse
import ast
from copy import deepcopy
from fractions import Fraction
from hashlib import sha1, sha256
import json
from math import gcd, isqrt, lcm
from pathlib import Path


def need(ok, why):
    if not ok:
        raise ValueError(why)


def check_scope(index):
    inherited = index["inherited"]
    integer = {r["pr"]:r for r in index["integer_results"]}
    need(inherited["pr"]==3343 and inherited["kind"]=="relative_function_field_exclusion"
         and index["original"]["kind"]=="frozen_integer_norm",
         "function-field and integer scopes were conflated")
    need(integer[3348]["kind"]=="infinite_original_progression_nonnorm",
         "wrong #3348 theorem scope")
    row = integer[3350]
    survivor = row["survivor"]
    need(survivor["kind"]=="signed_local_survival_only" and survivor["integer_norm_witness"] is False,
         "signed local survival does not certify an integer norm witness")
    coverage = row["coverage"]
    need(coverage["universe"]=="original_locked_clock_u" and coverage["conjecture_density_claim"] is False,
         "locked-clock coverage is not a conjecture density")
    first = Fraction(2*5399,2699*(5399+1))
    second = Fraction(2*10531,2633*(10531+1))
    overlap = first*second
    union = first+second-overlap
    den = int(coverage["denominator"])
    need(gcd(2699*5399,2633*10531)==1 and
         union==Fraction(151544875253,101041169099400)==Fraction(coverage["numerator"],den)
         and overlap==Fraction(coverage["overlap_numerator"],den)
         and 1-union==Fraction(coverage["complement_numerator"],den),
         "exact coverage numerator or denominator differs")
    no_mark = integer[3354]
    need(no_mark["kind"]=="positive_density_prime_class_no_mark" and
         no_mark["universe"]=="primes satisfying the stated Frobenius conditions",
         "no-mark prime scope changed")
    return integer


def negative_controls(index):
    for item,message in (
        ("witness","signed local survival does not certify an integer norm witness"),
        ("density","locked-clock coverage is not a conjecture density"),
    ):
        clone = deepcopy(index)
        row = next(r for r in clone["integer_results"] if r["pr"]==3350)
        if item=="witness":
            row["survivor"].update(kind="integer_norm_witness",integer_norm_witness=True)
        else:
            row["coverage"].update(universe="A303656 conjecture exceptions",conjecture_density_claim=True)
        try:
            check_scope(clone)
        except ValueError as error:
            need(str(error)==message,"mutation rejected for the wrong reason")
            print("Rejected scope mutation:",message)
        else:
            raise ValueError("accepted false scope claim")


def verify_pin(raw,pin):
    blob = f"blob {len(raw)}".encode()+bytes([0])+raw
    need(len(raw)==pin["bytes"] and sha256(raw).hexdigest()==pin["sha256"] and
         sha1(blob).hexdigest()==pin["git_blob"],f"wrong bytes for {pin['path']}")


def check_native_source(index,path):
    pin, = (p for p in index["source_ids"] if p["pr"]==3208)
    raw = path.read_bytes()
    verify_pin(raw,pin)
    literals = {}
    for node in ast.parse(raw).body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
            name = node.targets[0].id
            if name in ("E","S","GAMMA"):
                literals[name] = ast.literal_eval(node.value)
    orig = index["original"]
    need(literals==dict(E=int(orig["E"]),S=int(orig["S"]),GAMMA=tuple(orig["gamma"])),
         "frozen Pell literals differ")


def prime(n):
    return n>1 and all(n%k for k in range(2,isqrt(n)+1))


def valuation_residue(r,p):
    need(r!=0,"zero residue does not identify an exact finite depth")
    depth=0
    while r%p==0:
        depth += 1
        r //= p
    return depth


def pell_msb(n,m,gx,gz):
    # Double X,Z using X^2-250Z^2=1, then append the next exponent bit.
    x,z=1,0
    for bit in bin(n)[2:]:
        x,z=(2*x*x-1)%m,(2*x*z)%m
        if bit=="1":
            x,z=(gx*x+250*gz*z)%m,(gz*x+gx*z)%m
    return x,z


def audit(index):
    integer = check_scope(index)
    source = index["original"]
    E,S,Q = (int(source[k]) for k in ("E","S","Q"))
    t0,T0 = (int(source[k]) for k in ("t0","T0"))
    X0,Z0 = source["gamma"]
    A,B = E+S*t0,S*T0
    need(Q==1621*(10079*1439*90227)**2 and X0**2-250*Z0**2==1,"wrong cofactor or Pell seed")

    def pell(n,m):
        return pell_msb(n,m,X0,Z0)

    def W_at(n,m):
        _,z = pell(n,m)
        return (100*z**4+36*z*z+5)%m

    def W(u,m):
        return W_at(A+B*u,m)

    print(f"Exact H91 cofactor denominator Q = {Q}.")
    first = integer[3348]["progression"]
    u,stride = int(first["class"]),int(first["stride"])
    for p,k in first["prime_valuations"]:
        need(gcd(Q,p)==1 and pow(11,(p-1)//2,p)==p-1 and
             valuation_residue(W(u,p**(k+1)),p)==k and pell(B*stride,p**(k+1))==(1,0),
             "original odd progression failed")
    print("#3348: both exact odd valuations persist on the original progression.")

    row = integer[3354]
    p,l = row["prime"],row["lower_prime"]
    f = row["native_period_factors"][1]
    d = l*f
    need(all(map(prime,(p,l,f))) and p==6*d+1 and p%12==7 and p%(l*l)==45609762
         and gcd(p,110*Q*B)==1 and A%3==B%3==0 and B%l==9036,
         "prime or exact locked-clock congruence differs")
    need(pow(11,(p-1)//2,p)==p-1 and pow(10,(p-1)//2,p)==1,
         "wrong inert integer prime or split Pell coordinate")
    # Solve the reciprocal quartic through s=Y+1/Y, then Y^2-sY+1=0.
    def sqrt_mod(a):
        y = pow(a%p,(p+1)//4,p)
        need(y*y%p==a%p,"missing square root")
        return y

    discr = sqrt_mod(356**2-4*49284)
    s_values = [(-356+j*discr)*pow(2,-1,p)%p for j in (1,-1)]
    roots = set()
    for s in s_values:
        r = sqrt_mod(s*s-4)
        roots.update((s+j*r)*pow(2,-1,p)%p for j in (1,-1))
    need(len(roots)==4 and 0 not in roots and
         all((y**4+356*y**3+49286*y*y+356*y+1)%p==0 for y in roots) and
         all(pow(y,(p-1)//3,p)!=1 for y in roots) and
         sum(pow(y,(p-1)//2,p)==1 for y in roots)==2,
         "raw roots do not certify cubic no-mark")
    r = sqrt_mod(250)
    gamma = (X0+r*Z0)%p
    step = pow(gamma,B,p)
    need(pow(gamma,(p-1)//l,p)!=1 and pow(step,d,p)==1
         and pow(step,l,p)!=1 and pow(step,f,p)!=1,"wrong independent tame order")
    controls = row["controls"]
    u0,u1 = map(int,controls["u"])
    need(u0%f==u1%f==1191 and u0%l!=u1%l, "lower-digit control shares the wrong coordinate")
    high = [W(u,p) for u in (u0,u1)]
    low = [valuation_residue(W(u,l**3),l) for u in (u0,u1)]
    stride = int(controls["persistence_stride"])
    need(high==controls["W_mod_p"] and all(x!=0 for x in high) and low==controls["lower_valuations"]==[1,2]
         and stride==lcm(d,2633*l*l) and pell(B*stride,p)==pell(B*stride,l**3)==(1,0),
         "actual lower read or shared stride failed")
    raw = A+B//81*controls["unlocked_multiplier"]
    need(B%81==0 and raw%3==1 and valuation_residue(W_at(raw,p*p),p)==1,
         "raw odd root did not leave the native cube lock")
    print(f"#3354: p={p} has four noncube roots; native tame period {d} reads {l}.")
    print(f"Native lower depths {low} with higher residues {high}; raw odd root is off-clock.")

    cover = integer[3350]
    c = cover["coverage"]
    proof = cover["survivor"]
    u,stride,m,content = (int(proof[k]) for k in ("progression_class","stride","modulus","normalizing_content"))
    x,y = map(int,proof["coordinates"])
    scale = Q*content*content
    residue = W(u,scale*m)
    need(content==5399*10531 and residue%scale==0 and residue//scale==(x*x-11*y*y)%m and
         [content*x%88,content*y%88]==proof["restored_orientation_mod88"] and
         pell(B*stride,scale*m)==(1,0) and
         all(valuation_residue(W(u,q**3),q)==2 for q in (5399,10531)),
         "signed local survival congruence failed")
    print(f"#3350: coverage {c['numerator']}/{c['denominator']} of locked-clock indices.")
    print("Signed local survivor: congruence and orientation verified on the stated stride.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native-source",type=Path,help="also check the exact #3208 Pell literals")
    parser.add_argument("--source-root",type=Path,help="also check downloaded bytes in ROOT/<commit>/<path>")
    arg = parser.parse_args()
    idx = json.loads(Path(__file__).with_name("A303656_Wave475_status.json").read_text())
    if arg.native_source is not None:
        check_native_source(idx,arg.native_source)
    if arg.source_root is not None:
        for pin in idx["source_ids"]:
            verify_pin((arg.source_root/pin["commit"]/pin["path"]).read_bytes(),pin)
    audit(idx)
    negative_controls(idx)


if __name__=="__main__":
    main()
