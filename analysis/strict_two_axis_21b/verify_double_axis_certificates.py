#!/usr/bin/env python3
"""Standard-library independent verification of explicit positive certificates.
No source residual factoring. Prime claims are certified by full trial division
through sqrt(q) using an Eratosthenes sieve independently built here.
"""
from pathlib import Path
from math import gcd,isqrt
import json,hashlib,time
HERE=Path(__file__).resolve().parent

def small_primes(B):
    f=bytearray(b'\1')*(B+1);f[:2]=b'\0\0'
    for k in range(2,isqrt(B)+1):
        if f[k]:f[k*k:B+1:k]=b'\0'*((B-k*k)//k+1)
    return [k for k in range(2,B+1) if f[k]]

def mul(u,v):return (u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0])

def prime_square_pair(p):
    if p==1:return (1,0)
    # q has already been trial-division certified prime and 1 mod 4.
    a=2
    while pow(a,(p-1)//2,p)!=p-1:a+=1
    root=pow(a,(p-1)//4,p)
    u,v=p,root
    while v*v>p:u,v=v,u%v
    y=isqrt(p-v*v)
    assert v*v+y*y==p
    return v,y

def verify(cert,primes):
    n,c,d,C,D,r,R,h,q=map(cert.__getitem__,('n','c','d','C','D','r','R','h','quotient'))
    assert all(isinstance(t,int) for t in (n,c,d,C,D,r,R,h,q))
    assert min(c,d,C,D)>=0 and c!=C and d!=D
    assert r==n-3**c-5**d>0 and R==n-3**C-5**D>0
    assert h==gcd(r,R) and 1<h<min(r,R) and r==h*q
    pairs=[]
    for m,key in ((h,'h_form'),(q,'quotient_form')):
        eps,s,p=cert[key]
        assert eps in (1,2,5,10) and s>=1 and m==eps*s*s*p
        if p!=1:
            assert p>=13 and p%4==1
            for ell in primes:
                if ell*ell>p:break
                assert p%ell!=0,('composite prime claim',p,ell)
        pq=prime_square_pair(p)
        ep={1:(1,0),2:(1,1),5:(1,2),10:(1,3)}[eps]
        z=mul(ep,pq);pairs.append((s*z[0],s*z[1]))
        assert pairs[-1][0]**2+pairs[-1][1]**2==m
    a,b=mul(*pairs);a,b=sorted((abs(a),abs(b)))
    assert n==a*a+b*b+3**c+5**d
    return {'n':n,'a':a,'b':b,'c':c,'d':d,'C':C,'D':D,'r':r,'R':R,'h':h}

if __name__=='__main__':
    t=time.monotonic()
    nsfile=HERE/'r5_inputs/run2e10_h11_p1_misses.txt'
    assert hashlib.sha256(nsfile.read_bytes()).hexdigest()=='953530f2a7dda388308ccb61e003b314f4d7aeefdb4e490c4e4a90b05c1f58d8'
    ns=list(map(int,nsfile.read_text().split()))
    certs=json.loads((HERE/'double_axis_F_certificates.json').read_text())
    assert len(certs)==len(ns)==2387 and [c['n'] for c in certs]==ns
    bound=isqrt(max(c[key][2] for c in certs for key in ('h_form','quotient_form')))
    primes=small_primes(bound)
    verified=[verify(c,primes) for c in certs]
    (HERE/'double_axis_verified_coordinates.json').write_text(json.dumps(verified,indent=2)+'\n')
    # Mutation controls exercise both axis guards and each proper endpoint.
    import copy
    bad=[]
    for changes in ({'C':certs[0]['c']},{'D':certs[0]['d']},{'R':0},{'h':certs[0]['r']},{'h':certs[0]['R']}):
        c=copy.deepcopy(certs[0]);c.update(changes)
        try:verify(c,primes)
        except AssertionError:bad.append(changes)
    assert len(bad)==5
    result={'verified':len(verified),'max_h':max(c['h'] for c in certs),'max_h_targets':[c['n'] for c in certs if c['h']==max(x['h'] for x in certs)],'prime_trial_division_bound':bound,'mutation_controls_rejected':len(bad),'elapsed_seconds':time.monotonic()-t}
    (HERE/'positive_verification_summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
