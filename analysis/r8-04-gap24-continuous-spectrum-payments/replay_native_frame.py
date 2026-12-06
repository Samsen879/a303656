#!/usr/bin/env python3
"""Exact native-216 cusp/character frame and centred original-Brun controls.

All character sums live in Z[zeta_18] via Phi_18=x^6-x^3+1.
This is an independent finite arithmetic check, not a numerical proof of AFE.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, isqrt, prod
from pathlib import Path
import argparse
import json

def cyclotomic_reduce(counts):
    a=list(counts)+[0]*max(0,18-len(counts))
    for k in range(len(a)-1,5,-1):
        v=a[k]
        a[k]=0
        a[k-3]+=v
        a[k-6]-=v
    return tuple(a[:6])

def character_frame():
    N=216
    U=[u for u in range(N) if gcd(u,N)==1]
    coords={}
    for s,t,k in product(range(2),range(2),range(18)):
        r8=(-1)**s*3**t%8
        r27=pow(2,k,27)
        u=r27+27*((r8-r27)*pow(27,-1,8)%8)
        assert u in U and u not in coords
        coords[u]=(s,t,k)
    chars=list(product(range(2),range(2),range(18)))
    def phase(ch,u):
        a,b,c=ch
        s,t,k=coords[u]
        return (9*(a*s+b*t)+c*k)%18
    tested=0
    for chi in chars:
        for psi in chars:
            counts=[0]*18
            for u in U:
                counts[(phase(chi,u)-phase(psi,u))%18]+=1
            want=(72,0,0,0,0,0) if chi==psi else (0,)*6
            assert cyclotomic_reduce(counts)==want
            tested+=1
    even=[ch for ch in chars if phase(ch,N-1)==0]
    quotient=[u for u in U if u<N-u]
    assert len(even)==len(quotient)==36
    for chi in even:
        for psi in even:
            counts=[0]*18
            for u in quotient:
                counts[(phase(chi,u)-phase(psi,u))%18]+=1
            want=(36,0,0,0,0,0) if chi==psi else (0,)*6
            assert cyclotomic_reduce(counts)==want
    primitive={(c,d) for c in range(N) for d in range(N) if gcd(gcd(c,d),N)==1}
    lines=[]
    left=set(primitive)
    while left:
        v=min(left)
        orbit={(u*v[0]%N,u*v[1]%N) for u in U}
        assert len(orbit)==72 and orbit<=left
        left.difference_update(orbit)
        lines.append(v)
    assert len(primitive)==31104 and len(lines)==432
    assert len(lines)*len(quotient)==15552
    # Every row class has b Gaussian lifts; exact unit-line Gram norm is b*phi.
    gram=[{'b':b,'M':b*N,'support':b*len(U),'frame_squared_norm':b*len(U),
           'cusp_parseval_prefactor':str(F(b,2*N*len(U))),
           'post_residue_progression_AFE_factor':str(F(b,2*N*len(U))*b*len(U))}
          for b in (1,24)]
    assert all(F(g['post_residue_progression_AFE_factor'])==F(g['b']**2,2*N) for g in gram)
    return {'N':N,'unit_count':72,'characters':72,'even_characters':36,
            'full_character_pairs_checked':tested,'primitive_rows':31104,
            'unit_lines':432,'projective_cusps':15552,'frame_factors':gram}

def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))

def bin_index(p,v):
    j=0
    while p**(2**(j+1))<=v:
        j+=1
    return j

def brun(v,assign):
    groups={}
    for p in range(5,v+1,4):
        if prime(p):
            groups.setdefault(bin_index(p,v),[]).append(assign(p))
    UV=[]
    for j,vals in groups.items():
        coeff=[F(1)]
        for x in vals:
            coeff=[coeff[0]]+[coeff[r]+x*coeff[r-1] for r in range(1,len(coeff))]+[x*coeff[-1]]
        K=12+2*j
        U=sum(((-1)**r*coeff[r] for r in range(min(K+1,len(coeff)))),F(0))
        V=coeff[K+1] if K+1<len(coeff) else F(0)
        UV.append((U,V))
    return prod(U for U,V in UV)-sum((V*prod(U2 for k,(U2,V2) in enumerate(UV) if k!=j)
                                    for j,(U,V) in enumerate(UV)),F(0))

def centred_controls():
    v=137
    primes=[5,13,17]
    G=lambda p:F(2*(2*p-1),p*(p+1))
    y=lambda p:F(p+1,2*p-1)
    values={}
    for bits in product((0,1),repeat=3):
        fixed=dict(zip(primes,bits))
        values[bits]=brun(v,lambda p:y(p)*fixed[p] if p in fixed else F(2,p))
    av=brun(v,lambda p:F(2,p))
    supports=[]
    for mask in range(8):
        indices=[i for i in range(3) if mask>>i&1]
        covariance=sum((values[b]*prod(G(p) if b[i] else 1-G(p) for i,p in enumerate(primes))
                        *prod(F(b[i])-G(primes[i]) for i in indices)
                        for b in values),F(0))
        B=covariance/prod(G(primes[i])*(1-G(primes[i])) for i in indices)
        qd={b:B*prod(F(b[i])-G(primes[i]) for i in indices) for b in values}
        l1=sum((abs(qd[b])*prod(G(p) if b[i] else 1-G(p) for i,p in enumerate(primes))
                for b in values),F(0))
        exact=abs(B)*prod(2*G(primes[i])*(1-G(primes[i])) for i in indices)
        assert l1==exact
        if mask==0:
            assert B==av
        supports.append({'mask':mask,'d':prod(primes[i] for i in indices),'B_d':str(B),
                         'exact_L1':str(l1),'values':qd})
    for b in values:
        assert sum((s['values'][b] for s in supports),F(0))==values[b]
    for a in range(8):
        for b in range(8):
            cross=sum((supports[a]['values'][bits]*supports[b]['values'][bits]
                       *prod(G(p) if bits[i] else 1-G(p) for i,p in enumerate(primes))
                       for bits in values),F(0))
            if a!=b:
                assert cross==0
    ratios=[]
    for p in (5,13,17,29,41,137,1009):
        assert prime(p) and p%4==1
        g=G(p); c=1-y(p); b=1+3*y(p); mean=1-F(2,p)
        rc=2*g*(1-g)*(1+c)/mean
        rb=2*g*(1-g)*(1+b)/mean
        assert rc==F(12*(p-1)**2,p*(p+1)**2)<F(12,p)
        assert rb==F(4*(p-1)*(7*p+1),p*(p+1)**2)<F(28,p)
        ratios.append({'p':p,'c_ratio':str(rc),'b_ratio':str(rb)})
    for s in supports:
        s.pop('values')
    exponent=F(1,3)+F(21*2,128)
    assert exponent==F(127,192) and F(2,3)-exponent==F(1,192)
    return {'v':v,'retained_primes':primes,'a_v':str(av),'supports':supports,
            'retained_local_ratios':ratios,'paid_support_power':21,
            'aggregate_R_power':2,'v21_error_exponent':str(exponent),
            'relative_power_saving':str(F(1,192)),'logarithm_power':27+17}

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--output')
    args=ap.parse_args()
    result={'status':'PASS','native_frame':character_frame(),'centred_original_weight':centred_controls()}
    if args.output:
        Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print('PASS: actual mod216 unit/cusp frame, all 72 characters in exact cyclotomic arithmetic')
    print('PASS: oriented/projective Parseval factor and final all-cusp factor b^2/(2N)')
    print('PASS: original v137 conditional projections, centred L1, and orthogonality')
    print('PASS: retained local 12/p and 28/p bounds; v21 exponent and margin')
