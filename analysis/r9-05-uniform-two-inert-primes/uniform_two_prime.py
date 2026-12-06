#!/usr/bin/env python3
"""Literal finite residue/gcd proof for arbitrary two-prime original certificates.

No imports from finite_palette or reduced_conductor. The optional tiny base
interval is explicitly separate from the unbounded theorem.
"""
from math import gcd, isqrt
from collections import Counter
import json


def need(x,msg):
    if not x:
        raise ArithmeticError(msg)


def labels(bound):
    out={}
    c,x=0,1
    while x+1<=bound:
        d,y=0,1
        while x+y<=bound:
            out.setdefault(x+y,[]).append([c,d])
            d+=1;y*=5
        c+=1;x*=3
    return out


def run():
    table={0:[6,14,86],1:[4,8,28],2:[8,32,128],3:[2,6,10],
           4:[2,10,26],5:[4,8,28],6:[4,28,52],7:[2,6,10]}
    menu=labels(3126)
    need(len(menu)==40 and sum(map(len,menu.values()))==41,'complete source menu')
    need(menu[28]==[[1,2],[3,0]],'duplicate28')
    for r,shifts in table.items():
        need(len(set(shifts))==3 and all(s in menu and s<=128 for s in shifts),'real triple')
        need(all((r-s)%4==1 or (r-s)%8==2 for s in shifts),'Q4-safe triple')
        for i in range(3):
            for j in range(i):
                delta=abs(shifts[i]-shifts[j])
                for p in (2,3,5):
                    while delta%p==0:delta//=p
                need(delta==1,'a possible inert prime>3 could hit two rows')

    # All these are exact ordinary residue sets; every included p-valuation is finite.
    safe2={1,2,4,5,8,9,10,13,17,18,20,21,25,26,29}
    safe3={r for r in range(27) if r%3}|{9,18}
    counts=Counter();proof=[]
    for r in range(864):
        S=[s for s in sorted(menu) if (r-s)%32 in safe2 and (r-s)%27 in safe3]
        need(len(S)>=2,'too few robust-safe rows')
        g=0
        for s in S:
            g=gcd(g,s-S[0])
        need(g in (2,4,6,12,24),'unexpected inert divisor of differences')
        counts[g]+=1
        proof.append({'r':r,'safe_shifts':S,'gcd_differences':g})
    need(dict(counts)=={2:408,4:414,6:8,12:2,24:32},'independent class counts')

    # Real omission control: before shift3126 one class retains the inert factor7.
    r=842
    S=[s for s in sorted(menu) if s<3126 and (r-s)%32 in safe2 and (r-s)%27 in safe3]
    g=0
    for s in S:g=gcd(g,s-S[0])
    need(S==[6,34,706] and g==28,'omission control')
    n=6026
    need(n%864==842 and n%7==6,'same ordinary n in omission control')
    need(all((n-s)%7==0 for s in S),'true simultaneous7 divisibility')
    need(n==64**2+36**2+3**2+5**4,'outside robust cap original success')
    need(n==20**2+50**2+3**0+5**5,'new shift3126 success')

    # Finite base only, not the source of the unbounded theorem.
    bound=3125
    norms={}
    for a in range(isqrt(bound)+1):
        for b in range(a,isqrt(bound-a*a)+1):
            norms.setdefault(a*a+b*b,(a,b))
    small_menu=labels(bound)
    base=[]
    for n in range(2,bound+1):
        for s in sorted(small_menu):
            if s>n:break
            if n-s in norms:
                a,b=norms[n-s];c,d=small_menu[s][0]
                need(n==a*a+b*b+3**c+5**d,'base witness')
                base.append([n,a,b,c,d]);break
        else:
            raise ArithmeticError('finite base not covered: '+str(n))
    need(len(base)==3124,'finite base complete')
    return {'status':'PASS','unbounded_threshold':3126,'residue_modulus':864,
            'arbitrary_prime_cardinality':2,'Q4_free_channel':True,
            'complete_original_shift_count':40,'original_label_count':41,
            'gcd_histogram':dict(sorted(counts.items())),
            'triples':table,'residue_proof':proof,
            'omission_control':{'residue842_safe_before3126':S,'gcd':28,
                'same_n':6026,'original_success_beyond_robust_cap':[64,36,2,4],
                'success_at3126':[20,50,0,5]},
            'finite_base_status':'PASS','finite_base_range':[2,3125],
            'finite_base_witnesses':base,
            'result':'No ordinary original counterexample admits Q4 plus at most two distinct explicit inert-prime witnesses.'}


if __name__=='__main__':
    out=run()
    from pathlib import Path
    path=Path(__file__).with_name('uniform_two_prime_results.json')
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('residue_proof','finite_base_witnesses')},indent=2))
