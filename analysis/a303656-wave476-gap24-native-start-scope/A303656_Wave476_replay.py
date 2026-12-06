#!/usr/bin/env python3
"""Independent critical Gap-24 scope, power ledger and endpoint controls."""

import argparse
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha1, sha256
import json
from math import gcd
from pathlib import Path


def need(ok, why):
    if not ok:
        raise ValueError(why)


def validate_scope(index):
    rows = {r["pr"]:r for r in index["results"]}
    signed = {3335:"signed_fixed_character",3339:"signed_fixed_character_full_pivot",3346:"signed_dense_score_mask"}
    for pr,kind in signed.items():
        need(rows[pr]["kind"]==kind and
             rows[pr]["quantifier"]=="all_three_real_starts_on_pinned_signed_pool",
             f"#{pr} stays on the fixed signed pool")
    for pr,kind in ((3352,"native_boolean_good_starts"),(3355,"location_uniform_gap_of_good_starts")):
        need(rows[pr]["kind"]==kind and rows[pr]["quantifier"]=="positive_proportion_per_interval_per_phase",
             f"#{pr} does not assert a Boolean lower bound at every start")
    need(rows[3355]["start_range"]=="Delta >= X^(5/6+b) L^30 within the allowed start domain" and
         index["scope"]["window"]=="H=C X^(2/3), C>0 fixed, actual physical (Z,Z+H]" and
         index["scope"]["phase_mod216"]==[73,181] and
         index["scope"]["phase_quantifier"]=="separately, with no common favorable starts across phases asserted",
         "physical window or separate-phase scope changed")
    return rows


def mutations(index):
    for pr in (3352,3355):
        clone = deepcopy(index)
        next(r for r in clone["results"] if r["pr"]==pr)["quantifier"] = "every_start"
        try:
            validate_scope(clone)
        except ValueError as err:
            msg = f"#{pr} does not assert a Boolean lower bound at every start"
            need(str(err)==msg,"wrong mutation failure reason")
            print("Rejected scope mutation:",msg)
        else:
            raise ValueError("false every-start promotion was accepted")


def verify_pin(raw,p):
    header = f"blob {len(raw)}".encode()+bytes([0])
    need(len(raw)==p["bytes"] and sha256(raw).hexdigest()==p["sha256"] and
         sha1(header+raw).hexdigest()==p["git_blob"],f"wrong exact bytes: {p['path']}")


def powers(index):
    # An ordered pair is the constant and the coefficient of b in a power of X.
    affine, pieces = (F(3,4),F(1,2)), (F(1,12),F(-1,2))
    completion = tuple(a+b for a,b in zip(affine,pieces))
    strip = (1-2*pieces[0],-1-2*pieces[1])
    need(completion==strip==(F(5,6),0),"incorrect balanced power")
    # Fourier coefficient budget L^(8k); affine frequency sum L^2;
    # averaged divisor-square budget L^3. Both k=1,2 fit L^24.
    need([8*k+2+3 for k in (1,2)]==[13,21] and 21<=24,"incorrect log budget")
    anchor_sum, delta_power = (F(0),F(1)), (F(5,6),F(1))
    need(tuple(a+b-c for a,b,c in zip(completion,anchor_sum,delta_power))==(0,0)
         and 24-30==-6,"incorrect relative mean error")
    eventually = F(169,200)
    need(eventually-F(5,6)-F(1,87)==F(1,5800) and
         F(17,20)-eventually==F(1,200),"incorrect eventual common power")
    published = index["exponent_ledger"]
    need(published["per_anchor_error_exponent"]=="5/6" and published["per_anchor_log_power"]==24 and
         published["mean_error_at_gap"]=="H/L^6" and published["uniform_power_slack"]=="1/5800",
         "indexed budget differs")
    print("Per anchor: affine and strip powers both 5/6; k=1,2 affine logs 13,21 fit 24.")
    print("Summed mean error is H/L^6 at Delta=X^(5/6+b)L^30.")
    print("Eventual common exponent 169/200 has 1/5800 slack; critical window stays X^(2/3) up to C.")
    

def native(index):
    fixture = index["fixture"]
    v = fixture["V"]
    X,H,delta = v**600,v**400,v**507
    beta,b = F(fixture["beta"]),F(fixture["b"])
    need(beta==F(1,600) and 600*b==F(5,8) and beta/2<b<beta<F(1,87),"wrong fixture dyad")
    need(all(v**5<=q**8<2**8*v**5 for q in (41,53,73)),"actual dyad misses a native anchor")
    need(600*F(fixture["old_comment_b"])==F(125,256) and
         2**256*v**125<41**256,"stale comment accidentally passed")
    need(F(507)-(600*F(5,6)+600*b)==F(51,8)<7 and 600>v,
         "incorrect fixture size relation")
    # log v>1, so L>v and L^30>v^(51/8); the finite Delta is below the threshold.
    print("Finite fixture dyad uses beta=1/600, b=1/960; Delta=337^507 is below its own log-weighted bound.")

    q = 53
    period = 5*q
    first = 3+5*((-11*pow(216,-1,q)-3)*pow(5,-1,q)%q)

    def row(k,j):
        Q,u = 11+216*k,8+216*k
        return Q,u,2+j*Q,2+j*u

    def norm(k,j):
        Q,u,z,w = row(k,j)
        return (Q-w)**2+(u+z)**2

    for phase,j,r in ((73,46,0),(181,-332,1)):
        low,high = 0,v**300
        while high-low>1:
            mid=(low+high)//2
            if 2*norm(first+period*mid,j)<=X:
                low=mid
            else:
                high=mid
        k=first+period*low
        Q,u,z,w=row(k,j)
        A,m=Q**2+u**2,norm(k,j)
        a0=A+F(36,A)-12
        need(gcd(Q,u)==1 and Q*w-u*z==6 and (Q%1080,u%1080)==(659,656)
             and X//10**6<A<X//1000 and (m%216,m%5)==(phase,r)
             and (Q+w)**2+(u-z)**2==m+24 and m*(m+24)%q==0,"wrong native weighted-pool address")
        need(Q%q==0 and u%q!=0 and (z+Q)%q==z%q and (w+u)%q!=w%q,
             "the shared companion digit must remain live")
        P=q*Q
        z0,w0=z%1080,w%q
        rhs=pow(1080,-1,P)*((Q*w0-6)*pow(u,-1,P)-z0)%P
        need((z-z0)//1080%P==rhs,"wrong primitive shared-pivot companion digit")
        radius=F((Q*z+u*w)**2,A)
        need(a0+radius==m,"literal disk value mismatch")
        left=F(m-H)-F(1,7)
        right=left+delta
        need(F(X,3)<=left<right<=X and a0+H<left and m<right,
             "actual start location outside native chart")
        def active(s):
            return left<=s<=right and int(radius<=s+H-a0)-int(radius<=s-a0)==1
        need([active(s) for s in (left,m-H,m-F(1,7),F(m))]==[False,True,True,False],
             "literal disk endpoint convention failed")

        uleft=F(m)-H*F(3,4)+F(1,7)
        vright=F(m)-H*F(1,4)-F(1,11)
        for U,V,value in ((uleft,uleft+delta,F(3,4)*H-F(1,7)),(vright-delta,vright,F(3,4)*H-F(1,11))):
            need(F(X,3)<=U<V<=X and a0+H<=U,"clipped start interval outside native bulk")
            sharp=max(F(0),min(V,m)-max(U,m-H,a0+H))
            shifted=max(F(0),min(H,m-U)-max(0,m-V))
            need(sharp==shifted==value and 0<sharp<H,"literal Fubini interval mismatch")
        print(f"Phase {phase}, actual shared q={q}, residue {r}: lower time atom in, upper out, two clipped Fubini equalities.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root",type=Path,help="verify downloaded bytes at ROOT/<commit>/<path>")
    args = parser.parse_args()
    index = json.loads(Path(__file__).with_name("A303656_Wave476_status.json").read_text())
    if args.source_root is not None:
        for p in index["source_ids"]:
            verify_pin((args.source_root/p["commit"]/p["path"]).read_bytes(),p)
    validate_scope(index)
    powers(index)
    native(index)
    mutations(index)


if __name__=="__main__":
    main()
