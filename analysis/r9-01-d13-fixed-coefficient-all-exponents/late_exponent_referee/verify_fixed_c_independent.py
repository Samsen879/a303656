#!/usr/bin/env python3
"""Independent signed-exponent referee via Gaussian half-angle powers.

No implementation from coupling_descent or root_experiments is imported.
This is a finite characteristic certificate audit, not a factor search.
"""
import argparse
import hashlib
import json
import math
import time
from pathlib import Path

PANEL = [7,11,19,23,31,43,47,59,67,71,79,83,103,107,127,131,
         139,151,163,167,179,191,199,211,223,227,239,251]


def prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def local_table(ell, c):
    assert prime(ell) and ell % 4 == 3
    a, b = 1103 % ell, 1000 % ell
    if (a*a-b*b) % ell == 0:
        return {"prime": ell, "status": "BAD_REDUCTION", "reason": "a^2=b^2"}
    assert c['sigma'] % ell and c['Omega'] % ell
    L,T,M,V,A = [c[k] % ell for k in ['L','T','M','V','A']]
    assert (M*M-L*L-52*A) % ell == 0
    u,v = -103 % ell,2103 % ell
    assert u and v
    inv = [0] + [pow(k,-1,ell) for k in range(1,ell)]
    zeros = [0] * (ell+1)
    first_zero = [None] * (ell+1)
    # Source x=p/q, q=1. The two anchors x=0,infinity are treated by jets.
    for x in range(1,ell):
        d0 = (1+x*x) % ell
        assert d0
        l = ((L*(1-x*x)-2*T*x)*inv[d0]) % ell
        AA,BB = 1,0
        for r in range(ell+1):
            # (AA+iBB)=(1+ix)^r. After F_c, half-angle is u*BB/(v*AA).
            hA,hB = v*AA % ell,u*BB % ell
            d1 = (hA*hA+hB*hB) % ell
            assert d1
            m = ((M*(hA*hA-hB*hB)-2*V*hA*hB)*inv[d1]) % ell
            if (m*m-l*l-52*A) % ell == 0:
                zeros[r] += 1
                if first_zero[r] is None:
                    first_zero[r] = x
            AA,BB = (AA-x*BB) % ell,(BB+x*AA) % ell
    lam = u*inv[v] % ell
    return {"prime": ell, "status": "GOOD", "ordinary_zero_counts": zeros,
            "ordinary_first_zero_x": first_zero,
            "ordinary_root_free_residues": [r for r in range(ell+1) if zeros[r] == 0],
            "lambda": lam, "LT": L*T % ell, "MV": M*V % ell,
            "seed_norms_are_units": True}


def accepts(row,n):
    ell = row['prime']
    if row['status'] != 'GOOD' or row['ordinary_zero_counts'][n % (ell+1)]:
        return False
    lam,LT,MV = row['lambda'],row['LT'],row['MV']
    a0 = (LT-n*MV*lam) % ell
    aim = (n*MV*(lam if n % 2 == 0 else pow(lam,-1,ell))-LT) % ell
    return bool(a0 and aim)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--constants',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--bound',type=int,default=63066)
    args = ap.parse_args()
    start = time.perf_counter(); cpu = time.process_time()
    c = {k:int(v,16) if isinstance(v,str) else v
         for k,v in json.loads(args.constants.read_text()).items()}
    assert c['L']**2+c['T']**2 == c['sigma']
    assert c['M']**2+c['V']**2 == c['Omega']
    assert c['M']**2-c['L']**2 == 52*c['A']
    assert 5**63066 <= 2103**2*(c['Omega']//136) < 5**63067
    rows = [local_table(ell,c) for ell in PANEL]
    good = [r for r in rows if r['status']=='GOOD']
    remaining=[]; witness_counts={str(r['prime']):0 for r in good}; witnesses=[]
    sign_anchor_differences=[]
    for n in range(-args.bound,args.bound+1):
        if n == 0:
            continue
        witness = next((r['prime'] for r in good if accepts(r,n)),None)
        witnesses.append([n,witness])
        if witness is None:
            remaining.append(n)
        else:
            witness_counts[str(witness)] += 1
    for row in good:
        ell = row['prime']
        for n in range(-ell*(ell+1),0):
            r = n % (ell+1)
            if row['ordinary_zero_counts'][r]:
                continue
            def anchor_only(nn):
                k = row['lambda'] if n % 2 == 0 else pow(row['lambda'],-1,ell)
                return ((row['LT']-nn*row['MV']*row['lambda']) % ell,
                        (nn*row['MV']*k-row['LT']) % ell)
            if bool(all(anchor_only(n))) != bool(all(anchor_only(abs(n)))):
                sign_anchor_differences.append({"prime":ell,"negative_n":n,
                    "signed_anchors":anchor_only(n),"incorrect_abs_anchors":anchor_only(abs(n))})
                break
    encoded=json.dumps(witnesses,separators=(',',':')).encode()
    receipt={"implementation":"Independent Gaussian half-angle recurrence; no shared core imports",
        "bound":args.bound,"panel":PANEL,"valid_characteristics":len(good),
        "tables":rows,"remaining_exponents":remaining,
        "remaining_count":len(remaining),"first_witness_counts":witness_counts,
        "signed_witnesses_sha256":hashlib.sha256(encoded).hexdigest(),
        "negative_exponent_anchor_sign_controls":sign_anchor_differences,
        "tail_inequality_verified":True,
        "elapsed_seconds":time.perf_counter()-start,"cpu_seconds":time.process_time()-cpu}
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'independent_coverage_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    (args.output/'independent_signed_witnesses.json').write_bytes(encoded+b'\n')
    print(json.dumps({k:receipt[k] for k in ['bound','valid_characteristics','remaining_count',
        'first_witness_counts','elapsed_seconds','cpu_seconds']},indent=2))
    print('Remaining:',remaining)


if __name__=='__main__':
    main()
