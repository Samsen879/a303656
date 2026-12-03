#!/usr/bin/env python3
"""Build Bezout witnesses; verifier does not use gcd or this producer."""
import json
from pathlib import Path


def egcd(a,b):
    if b==0:return a,1,0
    g,x,y=egcd(b,a%b)
    return g,y,x-(a//b)*y


def smooth23(g):
    if g<=0:return None
    ex=[]
    for p in (2,3):
        e=0
        while g%p==0:g//=p;e+=1
        ex.append(e)
    return ex if g==1 else None


root=Path(__file__).parent
source=json.loads((root/'uniform_two_prime_results.json').read_text())
rows=[]
for row in source['residue_proof']:
    S=row['safe_shifts'];s0=S[0];g=0;coeff=[];selected=[]
    for s in S[1:]:
        gg,x,y=egcd(g,s-s0)
        coeff=[x*z for z in coeff]+[y]
        selected.append(s);g=gg
        fac=smooth23(g)
        if fac is not None:break
    if fac is None:raise ArithmeticError('no Bezout output')
    nonzero=[(s,z) for s,z in zip(selected,coeff) if z]
    rows.append({'r':row['r'],'anchor':s0,'terms':nonzero,'alpha':fac[0],'beta':fac[1]})
menu={}
c,x=0,1
while x+1<=3126:
    d,y=0,1
    while x+y<=3126:
        menu.setdefault(str(x+y),[]).append([c,d]);d+=1;y*=5
    c+=1;x*=3
cert={'kind':'ORIGINAL_NO_Q4_PLUS_TWO_PRIME_CERTIFICATE','threshold':3126,
      'modulus':864,'complete_source_menu':menu,'triples':source['triples'],
      'linear_rows':rows,'finite_base_range':[2,3125],
      'finite_base_witnesses':source['finite_base_witnesses']}
path=root/'two_prime_linear_certificate.json'
path.write_text(json.dumps(cert,separators=(',',':'))+'\n')
print({'output':str(path),'bytes':path.stat().st_size,'linear_rows':len(rows),
       'nonzero_terms':sum(len(x['terms']) for x in rows)})
