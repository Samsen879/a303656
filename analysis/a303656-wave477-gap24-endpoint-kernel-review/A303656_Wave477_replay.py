#!/usr/bin/env python3
"""Independent native endpoint, horizontal phase, and scope checks for #3362."""

import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha1, sha256
import json
from math import gcd
from pathlib import Path

E,QANCHOR,V = 1080,53,337
X,H = V**600,V**400


def need(ok, why):
    if not ok:
        raise ValueError(why)


def classify(index):
    c = index["claim"]
    need(c["pr"]==3362 and c["physical_horizontal_mode"]==0
         and c["actual_signed_phase_estimate"]=="open",
         "an arbitrary horizontal maximum is not the signed k=0 estimate")
    need(c["h_scale_favorable_gap"]=="open",
         "the absolute budget does not prove an H-long favorable-start gap")
    need(c["full_quantitative_boolean_lower_bound"]=="open",
         "the kernel and obstruction do not prove a full Boolean lower bound")


def mutations(index):
    edits = (("actual_signed_phase_estimate","proved_from_max","an arbitrary horizontal maximum"),
             ("h_scale_favorable_gap","proved","the absolute budget does not prove"),
             ("full_quantitative_boolean_lower_bound","proved","the kernel and obstruction do not prove"))
    for key,value,reason in edits:
        bad = deepcopy(index)
        bad["claim"][key] = value
        try:
            classify(bad)
        except ValueError as error:
            need(str(error).startswith(reason),"mutation failed for the wrong scope reason")
            print("Rejected scope mutation:",str(error))
        else:
            raise ValueError("false promotion accepted")


def native_row(k,j):
    Q,u = 11+216*k,8+216*k
    return Q,u,2+j*Q,2+j*u


def norm(row):
    Q,u,z,w = row
    return (Q-w)**2+(u+z)**2


def find(phase,residue,sign):
    q = QANCHOR
    for magnitude in range(35,600):
        j = sign*magnitude
        m = norm(native_row(3,j))
        if (m%216,m%5)!=(phase,residue):
            continue
        for a in range(3,5*q,5):
            row = native_row(a,j)
            m = norm(row)
            if row[0]%q==0 or m*(m+24)%q:
                continue
            lo,hi=0,V**300
            while hi-lo>1:
                mid=(lo+hi)//2
                if 2*norm(native_row(a+5*q*mid,j))<=X:
                    lo=mid
                else:
                    hi=mid
            row = native_row(a+5*q*lo,j)
            A=row[0]**2+row[1]**2
            if X < 10**6*A and 1000*A < X:
                return row
    raise ValueError("no new native row")


def tent(s):
    return max(F(0),1-abs(s))


def overlap(Z,m,bulk):
    return max(F(0),min(Z+H,m)-max(Z,m-H,bulk))/H


def check_both_tents(phase,residue,sigma):
    Q,u,z,w = row = find(phase,residue,sigma)
    q=QANCHOR
    A=Q*Q+u*u
    m=norm(row)
    need(gcd(Q,u)==1 and Q*w-u*z==6 and (Q%1080,u%1080)==(659,656)
         and 0<u<Q and (m%216,m%5)==(phase,residue)
         and (Q+w)**2+(u-z)**2==m+24 and m*(m+24)%q==0 and Q%q!=0,
         "literal determinant, opposite leg, or anchor read")
    delta = 0 if m%q==0 else 24
    v1,v2 = (Q-w,u+z) if delta==0 else (Q+w,u-z)
    need((v1%q,v2%q)!=(0,0) and (v1*v1+v2*v2)%q==0,"anchor must be a true nonzero leg")
    a0=A+F(36,A)-12
    bulk=a0+H
    center0=F(-6*u,A)
    coeff=F(A,Q*Q)
    projected=F((Q*z+u*w)**2,A)
    need(a0+projected==m and (z-center0)*sigma>0,"wrong physical determinant branch")
    lead=F(m-H)
    need(F(X,3)<=lead<=m<=X and bulk<lead,"wrong real start location or bulk")

    # Separate closed-disk counts preserve the true endpoint atoms.
    def active(t):
        return int(projected<=t+H-a0)-int(projected<=t-a0)
    need([active(t) for t in (lead-F(1,7),lead,m-F(1,7),F(m))]==[0,1,1,0],
         "wrong sharp time atom")
    need(overlap(lead,m,bulk)==1 and overlap(lead,lead,bulk)==0 and
         overlap(lead,lead+2*H,bulk)==0,"wrong H-average boundary mass")

    # A moved rational center gives a different *real* H-long interval.
    near=F(z)+sigma*F(1,7)
    far=2*center0-near
    middle=a0+coeff*(near-center0)**2
    Z=middle-H
    need(Z!=lead and F(X,3)<=Z<Z+H<=X and bulk<=Z,"not a moved real H-long interval")
    ell=H/(2*coeff*abs(near-center0))
    epsilon=H/(middle-a0)
    need(0<epsilon<F(1,100) and abs(near-far)>4*ell,"overlapping physical supports")
    for center,sgn in ((near,sigma),(far,-sigma)):
        for s in (F(-2),F(-1),F(-2,3),F(0),F(3,4),F(1),F(2)):
            zz=center+s*ell
            mm=a0+coeff*(zz-center0)**2
            need((mm-middle)/H==sgn*s+epsilon*s*s/4,"exact quadratic remainder differs")
            exact=overlap(Z,mm,bulk)
            approx=tent((zz-near)/ell)+tent((zz-far)/ell)
            need(exact==tent((mm-middle)/H) and abs(exact-approx)<=epsilon,"wrong moving tent on one branch")

    # Periodization uses the literal CRT class, not a reflected integer.
    P=q*Q
    zE=z%E
    y=(z-zE)//E
    nu=y%P
    need(nu%Q==pow(E,-1,Q)*(-6*pow(u,-1,Q)-zE)%Q,"wrong determinant lift")
    total=F(0)
    for offset in (-1,0,1):
        zz=z+offset*E*P
        ww,rem=divmod(6+u*zz,Q)
        n=norm((Q,u,zz,ww))
        need(not rem and (n%216,n%5)==(phase,residue) and (n+delta)%q==0
             and zz==zE+E*(nu+P*(y//P+offset)), "wrong actual CRT progression")
        mass=overlap(Z,n,bulk)
        need(mass==0 if offset else mass>0,"wrong support on actual progression")
        total+=mass
    need(2*abs(z-center0)<E*P and total==overlap(Z,m,bulk),"outer shifts can reenter support")
    d=ell/(E*P)
    need(F(1,10000)*F(H,q*X)<d<100*F(H,q*X),"wrong native support scale")


def horizontal_labels():
    q=QANCHOR
    Q0=V**300//90
    Q=Q0+(659-Q0)%E
    while Q%q==0:
        Q+=E
    u0=Q//3+(656-Q//3)%E
    picked=[]
    for u in range(u0,u0+E*1000,E):
        A=Q**2+u**2
        if gcd(Q,u)!=1 or A%q in (0,6,q-6):
            continue
        d,rem=divmod(6-2*(Q-u),E)
        need(not rem,"bad anchor chart origin")
        z0=2+E*((-d*pow(u,-1,Q))%Q)
        w0,rem=divmod(6+u*z0,Q)
        need(not rem and (z0% E,w0%E)==(2,2),"bad primitive origin")
        found=False
        for a in range(q):
            j=270+E*a
            row=(Q,u,z0+j*Q,w0+j*u)
            m=norm(row)
            need((m%216,m%5)==(73,3),"wrong fixed phase shift")
            if m*(m+24)%q==0:
                found=True
                break
        if found:
            picked.append(u)
            if len(picked)==2:
                break
    need(len(picked)==2 and all(Q//4<u<=Q//2 for u in picked)
         and (picked[1]-picked[0])%(q*Q)!=0,"missing two distinct horizontal classes")
    # Synthetic coefficients, supported on two genuine u labels.
    # Exact character autocorrelation avoids numerical approximations.
    coeff=dict(zip(picked,(1,-1)))
    correlation=Counter()
    for u,a in coeff.items():
        for v,b in coeff.items():
            correlation[(u-v)%(q*Q)]+=a*b
    need(correlation[0]==2 and sum(coeff.values())==0,"max-versus-physical-phase control failed")
    print("Two genuine nonshared horizontal labels: synthetic coefficients have C(0)=0 but max |C|^2 >= 2.")


def audit():
    # At X=337^600 the exact checked dyad has X^b=337^(5/8), not the reused comment.
    need(all(V**5<=q**8<2**8*V**5 for q in (41,53,73))
         and F(1,1200)<F(1,960)<F(1,600)<F(1,87),"fixture parameters do not fit")
    for phase in (73,181):
        for residue in (0,1,3):
            for sign in (1,-1):
                check_both_tents(phase,residue,sign)
        print(f"Phase {phase}: both literal determinant branches in residues 0,1,3; both sharp atoms and moved real H-long tents.")
    horizontal_labels()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root",type=Path,help="verify downloaded bytes at ROOT/<commit>/<path>")
    a=p.parse_args()
    index=json.loads(Path(__file__).with_name("A303656_Wave477_status.json").read_text())
    if a.source_root is not None:
        for pin in index["source_ids"]:
            raw=(a.source_root/pin["commit"]/pin["path"]).read_bytes()
            blob=f"blob {len(raw)}".encode()+bytes([0])+raw
            need(len(raw)==pin["bytes"] and sha256(raw).hexdigest()==pin["sha256"] and
                 sha1(blob).hexdigest()==pin["git_blob"],"wrong source identity")
    classify(index)
    audit()
    mutations(index)


if __name__=="__main__":
    main()
