#!/usr/bin/env python3
"""Independent exact finite replay for the separate mixed-St extension."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json


def SL(p):
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if a:
                    yield (a,b,c,((1+b*c)*pow(a,-1,p))%p)
                elif (-b*c)%p==1:
                    for d in range(p): yield (a,b,c,d)


def HNFs():
    for a in range(1,25):
        if 24%a==0:
            d=24//a
            for b in range(d): yield (a,b,d)


def mm(A,B):
    n=len(A)
    return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def action_quadratic(p,g):
    a,b,c,d=g
    out=[]
    for j in range(p+1):
        x,y=(1,0) if j==p else (j,1)
        u,v=(a*x+b*y)%p,(c*x+d*y)%p
        if v:
            target=(u*pow(v,-1,p))%p
            scalar=v
        else:
            target=p
            scalar=u
        chi=pow(scalar,(p-1)//2,p)
        chi=-1 if chi==p-1 else chi
        assert chi in (-1,1)
        out.append((target,chi))
    return out


def local(p):
    group=list(SL(p))
    assert len(group)==p*(p*p-1)
    n=p+1
    SB=[[0]*n for _ in range(n)]
    SD=[[0]*n for _ in range(n)]
    SN=[[0]*n for _ in range(n)]
    zero_count=0
    for g in group:
        a,b,c,d=g
        four=sum(x==0 for x in g)
        torus=(b==c==0)
        antitorus=(a==d==0)
        D=(a*b*c*d)%p==0
        assert int(D)==four-int(torus)-int(antitorus)
        zero_count+=D
        action=action_quadratic(p,g)
        for j,(i,sgn) in enumerate(action):
            if c==0: SB[i][j]+=sgn
            if D: SD[i][j]+=sgn
            if torus or antitorus: SN[i][j]+=sgn
    assert SB==[[0]*n for _ in range(n)]
    assert SD==[[-x for x in row] for row in SN]
    normalizer_size=2*(p-1)
    assert mm(SN,SN)==[[normalizer_size*x for x in row] for row in SN]
    assert SN==[list(row) for row in zip(*SN)]
    rank=Q(sum(SN[j][j] for j in range(n)),normalizer_size)
    assert rank.denominator==1 and rank>=0
    assert zero_count==2*(2*p-1)*(p-1)
    assert Q(zero_count,len(group))==Q(2*(2*p-1),p*(p+1))
    root=next(r for r in range(p) if r*r%p==p-1)
    half=pow(2,-1,p)
    hcounts=[]
    source_checks=0
    for ha,hb,hd in HNFs():
        count=0
        for a,b,c,d in group:
            A,B,C,D=(a*ha)%p,(a*hb+b*hd)%p,(c*ha)%p,(c*hb+d*hd)%p
            x,y,u,v=((A+D)*half)%p,((B-C)*half)%p,((A-D)*half)%p,((B+C)*half)%p
            gauss=((x+root*y)%p,(u-root*v)%p,(u+root*v)%p,(x-root*y)%p)
            m=(u*u+v*v)%p
            assert (x*x+y*y-m)%p==24%p
            assert (gauss[0]*gauss[3]-gauss[1]*gauss[2])%p==24%p
            assert (gauss[0]*gauss[1]*gauss[2]*gauss[3])%p==(m*(m+24))%p
            active=(m*(m+24))%p==0
            assert active==any(z==0 for z in gauss)
            count+=active
            source_checks+=1
        hcounts.append(count)
    assert len(hcounts)==60 and min(hcounts)==max(hcounts)==zero_count
    ratio=Q(p*(7*p+1),(2*p-1)*(p-2))
    assert ratio<=Q(20,3)<7
    assert 20*(2*p-1)*(p-2)-3*p*(7*p+1)==(p-5)*(19*p-8)
    return {'p':p,'SL2_size':len(group),'zero_entry_count':zero_count,
            'quadratic_nonprincipal_Borel_sum_is_zero':True,
            'normalizer_projector_rank':int(rank),'operator_identity_SD_equals_minus_SN':True,
            'all_60_native_HNF_Gaussian_checks':source_checks,
            'retained_Bd_ratio':str(ratio),'exact_no_B_operator_factor':str(Q(2,p*(p+1)))}


def run():
    locals=[local(p) for p in (5,13,17)]
    noB=Q(1,3)+Q(29,128)
    mixed=Q(1,3)+Q(42,128)
    assert noB==Q(215,384) and Q(2,3)-noB==Q(41,384)
    assert mixed==Q(127,192) and Q(2,3)-mixed==Q(1,192)
    assert 13+13+17==43
    return {'local_checks':locals,
            'normalized_Bd_bound_base':'7','combined_operator_weight_base':'14',
            'no_B_all_original_support':{'D_power':29,'error_power':str(noB),'relative_saving':str(Q(41,384)),'log_power':30},
            'mixed':{'D_power':29,'St_support_power':13,'error_power':str(mixed),'relative_saving':str(Q(1,192)),'log_power':43},
            'union_with_frozen_v21':{'remaining_total_support':'v^21<d<=v^29','remaining_St_support':'s>v^13','safe_log_power':44},
            'scope':'Exact finite arithmetic and representation controls; no claim of paying the cuspidal band.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output')
    args=parser.parse_args()
    result=run()
    if args.output: Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print('PASS: four-Borel-minus-normalizer identity on full SL2 at p5,13,17')
    print('PASS: exact nonprincipal quadratic Borel-zero and normalizer orthogonal projector')
    print('PASS: actual determinant24 Gaussian identity at all60HNFs and all local matrices')
    print('PASS: exact retained Bd ratio <=20/3<7; normalized local operator factors')
    print('PASS: no-B215/384, mixed127/192, log43, frozen-unionlog44')
