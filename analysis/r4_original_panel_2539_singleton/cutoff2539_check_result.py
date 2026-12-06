#!/usr/bin/env python3
"""Post-check actual surviving integers and the original positive anchor."""
from pathlib import Path
from math import isqrt,gcd,prod
import json
base=Path(__file__).resolve().parent
r=json.loads((base/'cutoff2539_mitm_result.json').read_text())
m=json.loads((base/'cutoff2539_prepare.json').read_text())
assert not r['benchmark'] and r['checked']==m['exact_two_list_matches']==19004448636
assert r['surviving_t']==[0]
N=3**540+5**270+7986363
S=sorted(3**(5+18*u)+5**(200+9*v) for u in range(30) for v in range(19))
P=[p for p in range(3,2540,4) if all(p%d for d in range(2,isqrt(p)+1))]
def val(x,p):
 e=0
 while x%p==0:x//=p;e+=1
 return e
M=prod(p**max(val(N-s,p) for s in S) for p in P)
assert M==int(m['M']) and len(P)==189
L=S[-1]+1;TOP=min(3**545+5**200,3**5+5**371)
assert m['t_min']==-((N-L)//M) and m['t_max']==(TOP-1-N)//M
for t in r['surviving_t']:
 n=N+M*t
 assert L<=n<TOP
 assert all(val(n-s,p)==val(N-s,p) for p in P for s in S)
a=599897200366067856329526934199224695322220806134214082693321720455211399614784968069852428907134472952975626257745763245963297714
b=286669866991340395471136606258910668277187414441475385063186268622794227145581448166532975043313964296564389381268813176748259071
assert N==3**23+5**209+a*a+b*b and gcd(a,b)==1
assert S[18]==3**23+5**209
print('POSTCHECK PASS:107730 exact entries; original N positive rank19 identity')
