#!/usr/bin/env python3
"""Small deterministic producers and adversarial controls for strict kernel."""
from __future__ import annotations
import copy
import json
from math import gcd,isqrt
from pathlib import Path
from certificate_verifier import verify,Rejected,original_menu,exact_v

ROOT=Path(__file__).resolve().parent
SCHEMA='A303656-R8-05-v1'


def factor(n):
    out=[];p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:n//=p;e+=1
            out.append([p,e])
        p=3 if p==2 else p+2
    if n>1:out.append([n,1])
    return out


def add_prime(p,nodes):
    if p==2 or str(p) in nodes:return
    if factor(p)!=[[p,1]]:raise ValueError('producer called with a composite')
    fs=factor(p-1)
    for q,e in fs:add_prime(q,nodes)
    for a in range(2,p):
        if pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1 for q,e in fs):
            nodes[str(p)]={'a':a,'factors':fs}
            return
    raise RuntimeError('primitive root not found')


def negative_certificate(n,pairs,claim='RESTRICTED_NO',allow_q4=False):
    rows=[];proofs={}
    for c,d in pairs:
        m=n-3**c-5**d
        if m<=0:raise ValueError('zero and negative residuals cannot be NO')
        v2=exact_v(m,2)
        if allow_q4 and m//2**v2%4==3:
            rows.append({'c':c,'d':d,'kind':'ODD_PART_3','v2':v2})
            continue
        bad=[(p,e) for p,e in factor(m) if p%4==3 and e%2]
        if not bad:raise ValueError('a true norm appears in the menu')
        p,e=bad[0];add_prime(p,proofs)
        rows.append({'c':c,'d':d,'kind':'INERT_ODD','p':str(p),'e':e})
    out={'schema':SCHEMA,'claim':claim,'n':str(n),'rows':rows,'prime_proofs':proofs}
    if claim=='RESTRICTED_NO':out['declared_labels']=[list(x) for x in pairs]
    return out


def representation(n,a,b,c,d):
    return dict(schema=SCHEMA,claim='REPRESENTATION',n=str(n),a=str(a),b=str(b),c=c,d=d)


def exact_menu_audit(n):
    yes=[];no=[]
    squares={a*a:a for a in range(isqrt(n)+1)}
    for c,d,s in original_menu(n):
        r=n-s
        witness=None
        for a in range(isqrt(r//2)+1):
            b=squares.get(r-a*a)
            if b is not None:
                witness=[a,b];break
        if witness is None:
            p,e=next((p,e) for p,e in factor(r) if p%4==3 and e%2)
            no.append({'c':c,'d':d,'shift':s,'p':p,'e':e})
        else:yes.append({'c':c,'d':d,'shift':s,'a':witness[0],'b':witness[1]})
    return {'n':n,'menu_rows':len(yes)+len(no),'yes':yes,'no':no}


def main():
    dest=ROOT/'strict_certificates';dest.mkdir(exist_ok=True)
    n=741506
    pairs=[(c,d) for c,d,s in original_menu(59673)]
    prefix=negative_certificate(n,pairs)
    valid={
        'restricted_prefix_741506.json':prefix,
        'restricted_shift_2_at_29.json':negative_certificate(29,[(0,0)]),
        'restricted_q4_at_5.json':negative_certificate(5,[(0,0)],allow_q4=True),
        'representation_741506.json':representation(741506,354,746,10,4),
        'representation_zero_2.json':representation(2,0,0,0,0),
        'representation_zero_28_label_1_2.json':representation(28,0,0,1,2),
        'representation_zero_28_label_3_0.json':representation(28,0,0,3,0),
        'representation_pseudoprime_control.json':representation(47083,115,184,0,0),
    }
    accepted={}
    for name,cert in valid.items():
        accepted[name]=verify(cert)
        (dest/name).write_text(json.dumps(cert,indent=2)+'\n')

    invalid={}
    x=copy.deepcopy(prefix);x['claim']='ORIGINAL_COUNTEREXAMPLE';del x['declared_labels']
    invalid['truncated_menu_promoted_to_original']=x
    x=copy.deepcopy(prefix);x['declared_labels']=[r for r in x['declared_labels'] if r!=[3,0]]
    invalid['delete_second_28_label']=x
    x=copy.deepcopy(prefix);x['rows'].append(copy.deepcopy(x['rows'][0]))
    invalid['duplicate_one_label']=x
    x=negative_certificate(29,[(0,0)]);x['rows'][0]['e']=1
    invalid['depth_three_changed_to_one']=x
    x=negative_certificate(29,[(0,0)]);x['rows'][0]['e']=2
    invalid['even_exponent']=x
    x=negative_certificate(29,[(0,0)]);x['rows'][0]['p']='5'
    invalid['split_prime']=x
    x=negative_certificate(29,[(0,0)]);x['n']='2';x['claim']='ORIGINAL_COUNTEREXAMPLE';del x['declared_labels']
    invalid['zero_residual_blocker']=x
    x=negative_certificate(29,[(0,0)]);x['n']='1'
    invalid['n_one_outside_problem']=x
    x=negative_certificate(29,[(0,0)]);x['rows'][0]['e']=True
    invalid['boolean_exponent']=x
    x=negative_certificate(29,[(0,0)]);x['n']='029'
    invalid['noncanonical_integer']=x
    x=copy.deepcopy(valid['restricted_q4_at_5.json']);x['rows'][0]['v2']=1
    invalid['wrong_binary_unit']=x
    x=copy.deepcopy(prefix);first=next(iter(x['prime_proofs']));x['prime_proofs'][first]['factors']=[]
    invalid['missing_prime_factorization']=x
    x=copy.deepcopy(prefix);first=next(iter(x['prime_proofs']));x['prime_proofs'][first]['a']=1
    invalid['invalid_lucas_witness']=x
    # 2047=23*89 is a base-2 Fermat pseudoprime.  Its single composite-base
    # valuation on 47081=115^2+184^2 is 1: a real false-NO if p is not certified.
    forged={};fs=factor(2046)
    for p,e in fs:add_prime(p,forged)
    forged['2047']={'a':2,'factors':fs}
    if pow(2,2046,2047)!=1 or exact_v(47081,2047)!=1:
        raise RuntimeError('pseudoprime adverse identity failed')
    invalid['fermat_pseudoprime_as_inert_prime']={
        'schema':SCHEMA,'claim':'RESTRICTED_NO','n':'47083','declared_labels':[[0,0]],
        'rows':[{'c':0,'d':0,'kind':'INERT_ODD','p':'2047','e':1}],
        'prime_proofs':forged}
    rejected={}
    for name,cert in invalid.items():
        try:verify(cert)
        except Rejected as exc:rejected[name]=str(exc)
        else:raise RuntimeError('unsound acceptance: '+name)
    audit=exact_menu_audit(n)
    if len(audit['yes'])!=9 or len(audit['no'])!=107:
        raise RuntimeError('full actual-menu audit disagrees')
    out={'status':'PASS','accepted':accepted,'rejected_mutations':rejected,
         'full_menu_audit':audit,
         'pseudoprime_control':{'p':2047,'factorization':[[23,1],[89,1]],
          'Fermat_base_2_passes':True,'residual':47081,'two_squares':[115,184],
          'composite_base_exact_valuation':1,'Lucas_kernel_rejects':True},
         'scope':'No genuine ORIGINAL_COUNTEREXAMPLE certificate is known or supplied.'}
    (ROOT/'strict_certificate_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':'PASS','valid_controls':len(accepted),'rejected_mutations':len(rejected),
        'full_menu_labels':audit['menu_rows'],'full_menu_yes':len(audit['yes']),
        'full_menu_no':len(audit['no']),'prime_proof_nodes_in_prefix':len(prefix['prime_proofs'])},indent=2))


if __name__=='__main__':main()
