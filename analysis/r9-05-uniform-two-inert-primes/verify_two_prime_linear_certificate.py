#!/usr/bin/env python3
"""Independent proof checker: linear identities, not gcd generation or norm search."""
import json
from pathlib import Path


def require(x,msg):
    if not x:raise ArithmeticError(msg)


def verify(z):
    require(z['kind']=='ORIGINAL_NO_Q4_PLUS_TWO_PRIME_CERTIFICATE','type')
    require(z['threshold']==3126 and z['modulus']==864,'original bounds')
    menu={}
    c=0
    while 3**c+1<=3126:
        d=0
        while 3**c+5**d<=3126:
            menu.setdefault(str(3**c+5**d),[]).append([c,d]);d+=1
        c+=1
    require(z['complete_source_menu']==menu,'original complete menu')
    require(menu['28']==[[1,2],[3,0]],'both28 labels')
    triples=z['triples']
    require(set(triples)=={str(i) for i in range(8)},'mod8 complete')
    for key,ss in triples.items():
        r=int(key)
        require(len(ss)==len(set(ss))==3,'distinct arithmetic rows')
        for s in ss:
            require(str(s) in menu and s<=128,'actual triple shift')
            require((r-s)%4==1 or (r-s)%8==2,'Q4-safe triple')
        for i in range(3):
            for j in range(i):
                v=abs(ss[i]-ss[j])
                for p in (2,3,5):
                    while v%p==0:v//=p
                require(v==1,'forbidden triple difference')
    q4={1,2,4,5,8,9,10,13,17,18,20,21,25,26,29}
    rows=z['linear_rows']
    require(len(rows)==864 and {x['r'] for x in rows}==set(range(864)), 'all classes once')
    for row in rows:
        r=row['r'];s0=row['anchor'];ss=[s0]+[s for s,b in row['terms']]
        require(type(r)==int and all(type(s)==int for s in ss),'integer residues and shifts')
        require(all(type(coef)==int for s,coef in row['terms']),'integer Bezout coefficients')
        require(len(ss)==len(set(ss)) and len(ss)>=2,'linear arithmetic rows')
        for s in ss:
            require(str(s) in menu and s<=3126,'actual linear shift')
            v=r-s
            require(v%32 in q4,'Q4 row')
            require(v%3!=0 or v%27 in (9,18),'3 norm row')
        a,b=row['alpha'],row['beta']
        require(type(a)==type(b)==int and a>=0 and b>=0,'23 exponents')
        target=2**a*3**b
        require(sum(coef*(s-s0) for s,coef in row['terms'])==target,'Bezout identity')
    lo,hi=z['finite_base_range']
    require((lo,hi)==(2,3125),'finite base literal endpoints')
    base=z['finite_base_witnesses']
    require(len(base)==hi-lo+1 and {x[0] for x in base}==set(range(lo,hi+1)),'base coverage')
    for n,a,b,c,d in base:
        require(type(n)==int,'ordinary original n')
        require(all(type(v)==int and v>=0 for v in (a,b,c,d)),'nonnegative original variables')
        require(n==a*a+b*b+3**c+5**d,'original base identity')
    return {'status':'PASS','ordinary_n':'all n>1','arbitrary_inert_prime_count':2,
            'Q4_free':True,'linear_residue_certificates':864,'finite_base_witnesses':3124,
            'scope':'No full original failure certificate in this support class; not all-n representation.'}


if __name__=='__main__':
    p=Path(__file__).with_name('two_prime_linear_certificate.json')
    z=json.loads(p.read_text())
    out=verify(z)
    # Negative controls alter proof content while preserving valid JSON syntax.
    import copy
    for kind in ('wrong_linear_coefficient','missing_residue','negative_exponent','rational_fake_bezout'):
        bad=copy.deepcopy(z)
        if kind=='wrong_linear_coefficient':bad['linear_rows'][0]['terms'][0][1]+=1
        elif kind=='missing_residue':bad['linear_rows']=bad['linear_rows'][:-1]
        elif kind=='negative_exponent':bad['finite_base_witnesses'][0][3]=-1
        else:
            row=bad['linear_rows'][842]
            row.update({'r':842,'anchor':6,'terms':[[34,1/14]],'alpha':1,'beta':0})
        try:verify(bad)
        except ArithmeticError:pass
        else:raise ArithmeticError('accepted malformed proof: '+kind)
    out['rejected_mutations']=4
    print(json.dumps(out,indent=2))
