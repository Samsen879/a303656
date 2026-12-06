#!/usr/bin/env python3
"""Positive standard-library G1 check; no residual factorization oracle."""
from pathlib import Path
from math import gcd,isqrt,prod
import json,hashlib,time
from verify_double_axis_certificates import small_primes,prime_square_pair,mul
P=Path(__file__).resolve().parent

def verify(c,ps):
    n,c0,d0,C,D,r,R,h,eps,s,q=[c[k] for k in ('n','c','d','C','D','r','R','h','eps','s','q')]
    assert c0>=0 and d0>=0 and C>=0 and D>=0 and c0!=C and d0!=D
    assert r==n-3**c0-5**d0>0 and R==n-3**C-5**D>0
    assert h==gcd(r,R) and 1<h<min(r,R)
    epr=c['e_primes'];assert len(set(epr))==len(epr)
    assert eps in (1,2,5,10) and s>=1
    e=prod(epr);assert e>1 and h%e==0 and r==eps*s*s*e*q and gcd(e,q)==1
    plist=epr+([] if q==1 else [q])
    for p in plist:
        assert p%4==1 and p!=5 and p>=13
        for ell in ps:
            if ell*ell>p:break
            assert p%ell!=0
    pair={1:(1,0),2:(1,1),5:(1,2),10:(1,3)}[eps]
    for p in plist:pair=mul(pair,prime_square_pair(p))
    a,b=sorted([abs(s*pair[0]),abs(s*pair[1])])
    assert n==a*a+b*b+3**c0+5**d0
    return dict(n=n,c=c0,d=d0,C=C,D=D,r=r,R=R,h=h,a=a,b=b,e=e,q=q)

if __name__=='__main__':
    t=time.monotonic()
    source=P/'r5_inputs/run2e10_h11_p1_misses.txt'
    assert hashlib.sha256(source.read_bytes()).hexdigest()=='953530f2a7dda388308ccb61e003b314f4d7aeefdb4e490c4e4a90b05c1f58d8'
    ns=list(map(int,source.read_text().split()))
    certs=json.loads((P/'double_axis_G1_certificates.json').read_text())
    assert [x['n'] for x in certs]==ns and len(ns)==2387
    pmax=max(p for c in certs for p in c['e_primes']+[c['q']])
    ps=small_primes(isqrt(pmax));answer=[verify(c,ps) for c in certs]
    (P/'double_axis_G1_verified_coordinates.json').write_text(json.dumps(answer,indent=2)+'\n')
    summary={'verified':len(answer),'max_h':max(c['h'] for c in answer),'max_h_targets':[c['n'] for c in answer if c['h']==max(x['h'] for x in answer)],'max_prime':pmax,'trial_division_bound':isqrt(pmax),'elapsed_seconds':time.monotonic()-t}
    (P/'G1_verification_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
