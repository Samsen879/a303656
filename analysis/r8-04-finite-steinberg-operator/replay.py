#!/usr/bin/env python3
"""Independent exact local operator check on the actual split-prime model.

It is a finite operator control, not a physical-window spectral counterexample.
Uses only Python standard library; no sibling implementation is imported.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json


def check(p):
    q = p + 1
    order = p * (p*p-1)
    counts = [[0]*q for _ in range(q)]
    divisor_count = 0
    for a in range(p):
        for b in range(p):
            for c in range(p):
                ds = [(1+b*c)*pow(a,-1,p) % p] if a else (range(p) if b*c % p == p-1 else ())
                for d in ds:
                    assert (a*d-b*c) % p == 1
                    if a*b*c*d % p:
                        continue
                    divisor_count += 1
                    for x in range(q):
                        num,den = (a,c) if x == p else ((a*x+b)%p,(c*x+d)%p)
                        y = num*pow(den,-1,p)%p if den else p
                        counts[y][x] += 1
    G = F(2*(2*p-1),p*(p+1))
    assert divisor_count == 2*(2*p-1)*(p-1) and F(divisor_count,order) == G
    h = [F(int(x in (0,p)))-F(2,q) for x in range(q)]
    chi = [F(0) if x in (0,p) else F(1 if pow(x,(p-1)//2,p)==1 else -1) for x in range(q)]
    nh = sum(x*x for x in h)
    nc = sum(x*x for x in chi)
    positive = F(2*(p-2),p*q)
    negative = -F(2,p*q)
    assert nh == F(2*(p-1),q) and nc == p-1
    assert sum(h)==sum(chi)==sum(h[i]*chi[i] for i in range(q))==0
    for i in range(q):
        for j in range(q):
            actual = F(counts[i][j],order)-G/q
            exact = positive*h[i]*h[j]/nh + negative*chi[i]*chi[j]/nc
            assert actual == exact
    y = F(p+1,2*p-1)
    assert positive/G == F(p-2,2*p-1)
    assert y*positive/(1-F(2,p)) == F(2,2*p-1)
    return {'p':p,'SL2_order':order,'actual_D_count':divisor_count,
            'centered_kernel_entries_checked':q*q,
            'positive_eigenvalue':str(positive),'negative_eigenvalue':str(negative),
            'zero_multiplicity_in_full_P1_space':p-1,
            'norm_divided_by_G':str(positive/G),
            'original_Brun_centered_norm_divided_by_mean':str(F(2,2*p-1))}


if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--output')
    args=ap.parse_args()
    out={'status':'PASS','controls':[check(p) for p in (5,13,17,29,37)],
         'scope':'Exact local finite operator identities; no every-window negative spectral claim.'}
    if args.output:
        Path(args.output).write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: all local kernel entries equal the two exact rank-one projectors')
    print('PASS: positive and negative eigenvalues retain the original split-prime normalization')
    print('SCOPE: finite operator obstruction only; not a physical-window counterexample')
