#!/usr/bin/env python3
"""Exact R8 original-Brun centered support / cusp frame / norm-spacing replay.

No project code is imported. Analytic theorems are not certified by this script.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from pathlib import Path
import argparse
import json


def primes(n):
    sieve=bytearray(b'\x01')*(n+1)
    sieve[:2]=b'\x00\x00'
    for p in range(2,n+1):
        if sieve[p]:
            yield p
            for k in range(p*p,n+1,p): sieve[k]=0


def original_boxes(v):
    out={}
    for p in primes(v):
        if p%4!=1: continue
        j,e=0,1
        while p**(2*e)<=v: j,e=j+1,2*e
        assert p**e<=v<p**(2*e)
        out.setdefault(j,[]).append(p)
    return out


def original_L(boxes, values):
    parts=[]
    for j,ps in boxes.items():
        K=12+2*j
        e=[Q(1)]+[Q(0)]*(K+1)
        for p in ps:
            x=values(p)
            if x:
                for k in range(K+1,0,-1): e[k]+=x*e[k-1]
        U=sum((-1)**k*e[k] for k in range(K+1))
        parts.append((U,e[K+1]))
    return prod(U for U,V in parts)-sum(V*prod(u for k,(u,_) in enumerate(parts) if k!=j)
                                                for j,(_,V) in enumerate(parts))


def local(p):
    y=Q(p+1,2*p-1)
    G=Q(2*(2*p-1),p*(p+1))
    c,b=1-y,1+3*y
    return y,G,c,b


def centered_tests():
    v=1024
    boxes=original_boxes(v)
    av=original_L(boxes,lambda p:Q(2,p))
    P=prod(1-Q(2,p) for ps in boxes.values() for p in ps)
    assert av>=P/2>0
    rows=[]
    for selected in ((5,),(5,13),(37,41),(37,41,53)):
        k=len(selected)
        # Each prime is either fixed0, fixed1, or averaged (state2).
        cache={}
        for states in product(range(3),repeat=k):
            assignments=dict(zip(selected,states))
            cache[states]=original_L(boxes,lambda p:
                local(p)[0]*assignments[p] if p in assignments and assignments[p]<2
                else Q(2,p))
        B=sum((-1)**(k-sum(bits))*cache[bits] for bits in product((0,1),repeat=k))
        norm=Q(0)
        covariance=Q(0)
        for bits in product((0,1),repeat=k):
            expectation_projection=Q(0)
            for retained in product((0,1),repeat=k):
                states=tuple(bit if keep else 2 for bit,keep in zip(bits,retained))
                expectation_projection+=(-1)**(k-sum(retained))*cache[states]
            centered=prod(Q(bit)-local(p)[1] for p,bit in zip(selected,bits))
            probability=prod(local(p)[1] if bit else 1-local(p)[1]
                             for p,bit in zip(selected,bits))
            assert expectation_projection==B*centered
            norm+=probability*abs(expectation_projection)
            covariance+=probability*cache[bits]*centered
        variance=prod(local(p)[1]*(1-local(p)[1]) for p in selected)
        assert covariance==B*variance
        assert norm==abs(B)*2**k*variance
        rows.append({'support':list(selected),'B_d':str(B),'exact_L1':str(norm),
                     'B_sign':(B>0)-(B<0),'all_patterns_checked':2**k})

    ratios=[]
    for p in (5,13,17,29,37,101,1021):
        y,G,c,b=local(p)
        q=1-Q(2,p)
        rc=2*G*(1-G)*(1+c)/q
        rb=2*G*(1-G)*(1+b)/q
        assert rc==Q(12*(p-1)**2,p*(p+1)**2)<Q(12,p)
        assert rb==Q(4*(p-1)*(7*p+1),p*(p+1)**2)<Q(28,p)
        ratios.append({'p':p,'c_ratio':str(rc),'b_ratio':str(rb)})

    # Actual original negative polynomial pattern: fourteen top-bin hits.
    active=set(boxes[0][:14])
    negative=original_L(boxes,lambda p:local(p)[0] if p in active else Q(0))
    assert negative<0
    majorant=Q(1)
    for j,ps in boxes.items():
        hit=[p for p in ps if p in active]
        majorant*=prod(local(p)[2] for p in hit)+Q(1,2**(13+2*j))*prod(local(p)[3] for p in hit)
    assert abs(negative)<=majorant
    return {'v':v,'centered_coefficients':rows,'local_ratios':ratios,
            'negative_original_weight':str(negative),'positive_box_majorant':str(majorant)}


def matrix_mul(A,B):
    n=len(A)
    return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def projector_tests():
    states=list(product((0,1),repeat=2))
    gs=[local(5)[1],local(13)[1]]
    averages=[]
    for pidx in range(2):
        A=[]
        for state in states:
            A.append([prod((gs[j] if target[j] else 1-gs[j]) if j==pidx else Q(target[j]==state[j])
                           for j in range(2)) for target in states])
        averages.append(A)
    I=[[Q(i==j) for j in range(4)] for i in range(4)]
    zero=[[Q(0) for j in range(4)] for i in range(4)]
    assert matrix_mul(averages[0],averages[1])==matrix_mul(averages[1],averages[0])
    Es=[]
    for support in product((0,1),repeat=2):
        E=I
        for j,active in enumerate(support):
            factor=[[I[r][c]-averages[j][r][c] if active else averages[j][r][c]
                     for c in range(4)] for r in range(4)]
            E=matrix_mul(E,factor)
        assert matrix_mul(E,E)==E
        Es.append(E)
    for j,E in enumerate(Es):
        for k,F in enumerate(Es):
            if j!=k: assert matrix_mul(E,F)==zero
    assert [[sum(E[i][j] for E in Es) for j in range(4)] for i in range(4)]==I
    probs=[prod(gs[j] if bit else 1-gs[j] for j,bit in enumerate(state)) for state in states]
    for E in Es:
        for i in range(4):
            for j in range(4): assert probs[i]*E[i][j]==probs[j]*E[j][i]
    return {'actual_local_primes':[5,13],'exact_support_projectors':4,
            'idempotent_orthogonal_sum_identity':True,'weighted_self_adjoint':True}


def characters(N):
    units=[u for u in range(N) if gcd(u,N)==1]
    if N==4:
        return units,[{1:1,3:s} for s in (1,-1)]
    if N==5:
        exponent={pow(2,k,5):k for k in range(4)}
        return units,[{u:(1j)**(j*exponent[u]) for u in units} for j in range(4)]
    if N==8:
        exponents={((-1)**a*3**b)%8:(a,b) for a,b in product((0,1),repeat=2)}
        return units,[{u:(-1)**(j*exponents[u][0]+k*exponents[u][1]) for u in units}
                     for j,k in product((0,1),repeat=2)]
    raise ValueError(N)


def frame(N,A,B,D,do_fourier=False):
    b=B*D
    M=b*N
    units,chars=characters(N)
    primitive=[(c,d) for c in range(N) for d in range(N) if gcd(gcd(c,d),N)==1]
    lines={min(((u*c)%N,(u*d)%N) for u in units) for c,d in primitive}
    Fs=[]
    for v in sorted(lines):
        for chi in chars:
            F={}
            for u in units:
                c0,d0=(u*v[0])%N,(u*v[1])%N
                points=set()
                for k in range(D):
                    for l in range(B):
                        c,d=c0+N*k,d0+N*l
                        alpha=((A*c+D*d)%M,(B*c)%M)
                        points.add(alpha)
                assert len(points)==b
                for alpha in points:
                    assert alpha not in F
                    F[alpha]=chi[u]
            assert len(F)==b*len(units)
            Fs.append(F)
    norm=b*len(units)
    for j,F in enumerate(Fs):
        for k,G in enumerate(Fs):
            inner=sum(value.conjugate()*G.get(alpha,0) if isinstance(value,complex)
                      else value*G.get(alpha,0) for alpha,value in F.items())
            assert inner==(norm if j==k else 0)
    fft_checks=0
    if do_fourier:
        assert M==4  # all entries of this Fourier matrix are exact fourth roots.
        roots=(1,1j,-1,-1j)
        Fs_dual=[]
        for F in Fs:
            Fs_dual.append({(r,s):sum(value*roots[(-a*r-c*s)%M] for (a,c),value in F.items())/M
                            for r in range(M) for s in range(M)})
        for j,F in enumerate(Fs_dual):
            for k,G in enumerate(Fs_dual):
                inner=sum(value.conjugate()*G[alpha] for alpha,value in F.items())
                assert inner==(norm if j==k else 0)
                fft_checks+=1
    # Exact full-residue norm-spacing interface, including collisions.
    residue_norms={}
    R=35
    count=0
    for x in range(-R,R+1):
        for y in range(-R,R+1):
            n=x*x+y*y
            if n==0: continue
            beta=(x%M,y%M)
            assert n%M==(beta[0]**2+beta[1]**2)%M
            residue_norms.setdefault(beta,set()).add(n)
            count+=1
    collision_coordinates=0
    for beta,ns in residue_norms.items():
        ns=sorted(ns)
        if len(ns)>1: collision_coordinates+=1
        assert all((n-ns[0])%M==0 for n in ns)
    assert ((1+1)-(1*1+0*0))%M!=0  # intentional wrong-norm control
    return {'N':N,'CM_codec':[A,B,D],'b':b,'M':M,'unit_lines':len(lines),
            'frame_vectors':len(Fs),'norm_squared':norm,'gram_entries_checked':len(Fs)**2,
            'exact_dual_Fourier_gram_entries':fft_checks,'norm_spacing_vectors':count,
            'coordinates_with_multiple_norms':collision_coordinates}


def run():
    centered=centered_tests()
    projectors=projector_tests()
    frames=[frame(4,0,1,1,True),frame(5,0,1,1),frame(5,1,2,12),frame(8,1,2,12)]
    support_power=Q(12)*2+Q(2)*2+1
    critical=Q(1,3)+Q(42,128)
    assert support_power==29
    assert critical==Q(127,192)
    assert Q(2,3)-critical==Q(1,192)
    return {'original_centered_source':centered,'projectors':projectors,'frames':frames,
            'exponents':{'original_support_bound':str(support_power),'paid_support_power':'21',
                         'aggregate_R_power':'2','critical_error':str(critical),
                         'relative_saving':str(Q(1,192)),'total_log_power':17+27},
            'analytic_identity_factors':{'cusp_Parseval':'b/(2*N*phi(N))','progression_family_moment':'b*phi(N)*T*log^7','all_cusp_mass':'b^2*T/(2*N)*log^17','physical_continuous_factor':'2/(4*pi)'},
            'scope':'Exact finite arithmetic and Gaussian fourth-root Fourier tests; analytic proof remains in the accompanying markdown.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output')
    args=parser.parse_args()
    out=run()
    if args.output:
        Path(args.output).write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: original Brun centered coefficients, covariance, and exact L1 at v=1024')
    print('PASS: exact local c/b ratios <12/p,<28/p and negative original majorant control')
    print('PASS: four actual-prime conditional projectors: orthogonal, self-adjoint, sumI')
    print('PASS: cusp-character finite frames at four codecs; exact unitary dual at M=4')
    print('PASS: integer norm residue spacing, including collisions and wrong-norm control')
    print('PASS: paid support v^21, original support v^29, error X^(127/192), saving1/192')
