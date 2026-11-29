#!/usr/bin/env python3
"""Independently verify positive G1 certificates, without factoring residuals.

Reads only the discovered witness CSV.  Does not import producer code or a
producer primality bitmap.  The separate prefix census proves completeness.
"""
import csv
import json
import time
import sys
import argparse
from math import gcd,isqrt
from pathlib import Path

def prime(p):
    if p<2:return False
    if p%2==0:return p==2
    return all(p%d for d in range(3,isqrt(p)+1,2))

def p1_certificate(v):
    # Direct square-times-prime recognition; no integer factorization.
    a=b=0;m=v
    while m%2==0:a+=1;m//=2
    while m%5==0:b+=1;m//=5
    s=isqrt(m)
    if s*s==m:return a,b,s,1
    if m%4!=1:raise AssertionError(('not P1',v))
    for s in range(1,isqrt(m)+1,2):
        if s%5 and m%(s*s)==0:
            q=m//(s*s)
            if q%4==1 and prime(q):return a,b,s,q
    raise AssertionError(('not P1',v))

def coordinates(p):
    # Trial-prime-certified p==1 mod4.  Cornacchia via a root of -1.
    if p==1:return 1,0
    assert p%4==1 and prime(p)
    z=2
    while pow(z,(p-1)//2,p)!=p-1:z+=1
    t=pow(z,(p-1)//4,p)
    assert t*t%p==p-1
    a,b=p,t
    while b*b>p:a,b=b,a%b
    c=isqrt(p-b*b)
    assert b*b+c*c==p
    return b,c

def mul(z,w):
    a,b=z;c,d=w
    return a*c-b*d,a*d+b*c

def main():
    start=time.monotonic();cpu=time.process_time()
    root=Path(__file__).resolve().parents[1]
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',nargs='?',type=Path,
                        default=root/'g1_scan/run1e10_h11_gcd_certificates.csv')
    parser.add_argument('--misses',type=Path,default=root/'g1_scan/run1e10_p1_misses.txt')
    parser.add_argument('--bound',type=int,default=10**10)
    parser.add_argument('--output-prefix',type=Path,default=root/'root_math/positive')
    args=parser.parse_args();source=args.source
    out=[]
    with source.open() as f:
        rows=list(csv.DictReader(f))
    for raw in rows:
        w={k:int(v) for k,v in raw.items()}
        n,c,d,C,D,r,R,h,ha,hb,v=(w[k] for k in ['n','c','d','C','D','r','R','h','a','b','quotient'])
        assert 3<=n<=args.bound
        assert all(0<=i<=args.bound.bit_length() for i in [c,d,C,D])
        assert r==n-3**c-5**d>0 and R==n-3**C-5**D>0
        assert r!=R and h==gcd(r,R) and 1<h<min(r,R)
        assert h==ha*ha+hb*hb and r==h*v
        assert h<=7858
        assert c!=C and d!=D
        eh2,eh5,sh,ph=p1_certificate(h)
        a,b,s,q=p1_certificate(v)
        assert v==2**a*5**b*s*s*q and (q==1 or q%4==1 and prime(q))
        z=coordinates(q)
        for _ in range(a):z=mul(z,(1,1))
        for _ in range(b):z=mul(z,(1,2))
        z=(s*z[0],s*z[1]);z=mul(z,(ha,hb));z=tuple(abs(x) for x in z)
        assert z[0]*z[0]+z[1]*z[1]==r
        out.append({'n':n,'label':[c,d],'partner':[C,D],'r':r,'R':R,'h':h,'h_squares':[ha,hb],
                    'gcd_certificate':{'v2':eh2,'v5':eh5,'square_root':sh,'prime_or_one':ph},
                    'quotient':v,'quotient_certificate':{'v2':a,'v5':b,'square_root':s,'prime_or_one':q},'squares':list(z)})
    ns=[w['n'] for w in out]
    expected=list(map(int,args.misses.read_text().split()))
    assert ns==expected and len(set(ns))==len(ns)
    Path(str(args.output_prefix)+'_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
    summary={'bound':args.bound,'verified_count':len(out),'full_residual_factorizations':0,
             'first':ns[0],'last':ns[-1],'max_selected_h':max(w['h'] for w in out),
             'wall_seconds':time.monotonic()-start,'cpu_seconds':time.process_time()-cpu}
    Path(str(args.output_prefix)+'_verifier_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
