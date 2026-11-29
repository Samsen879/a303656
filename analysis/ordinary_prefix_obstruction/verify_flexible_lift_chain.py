#!/usr/bin/env python3
"""Complete finite certificate check, standard library, no construction imports."""
from math import gcd,isqrt,prod
from pathlib import Path
from hashlib import sha256
import json

path=Path(__file__).with_name('flexible_lift_chain.json')
data=json.loads(path.read_text());pair=data['shared_balanced_labels']
c,d=pair['c'],pair['d']
def prime(p):return p>=2 and all(p%t for t in range(2,isqrt(p)+1))
assert c>=3 and c%2==1 and 9*d<=20*c<=11*d and pair['L']==2
assert 5*(c+1)<=3*d and 10*(d+1)<=24*c and 2*(d+1)<=3*d
assert 3**6<5**5 and 5**3<3**5
assert data['expanded_target_claim'] is False
old_h,old_a=32,16393864666
assert [(r['h'],r['J']) for r in data['layers']]==[(32,36),(375,64),(910,100)]
for index,row in enumerate(data['layers']):
    h,a,J=row['h'],row['a'],row['J'];M=9<<h
    assert 0<a<M and a%16==10 and a%3
    assert index==0 or a%(9<<old_h)==old_a
    assert (2*pow(3,c,M)+4*pow(5,d,M))%M==a
    assert sorted(w['j'] for w in row['blockers'])==list(range(J))
    E={}
    for w in row['blockers']:
        j,p,e=w['j'],w['p'],w['actual_e'];A=a+j*M
        assert prime(p) and p>3 and p%4==3 and e%2==1
        assert A%p**e==0 and A%p**(e+1)!=0
        if index:
            er=w['reference_e'];q=12*j+7
            assert er%2==1 and q%p**er==0 and q%p**(er+1)!=0
            E[p]=max(E.get(p,0),er)
    w=row['primitive_positive'];A=w['u']**2+w['v']**2
    assert gcd(w['u'],w['v'])==1 and A==w['A'] and A%M==a and 4*A<=M*M+36
    if index:
        assert row['s']==old_h and row['prefix']==old_a
        cutoff=row['w'];assert cutoff==isqrt(12*J)
        P=prod(p**(e+1 if p<=cutoff else 1) for p,e in E.items())
        assert P==row['P0'] and prod(E)==row['R']
        assert row['full_square_modulus']==prod(p**(e+1) for p,e in E.items())
        assert (12*a-7*M)%P==0
        assert a==old_a+(9<<old_h)*(row['t0']+P*row['ell'])
        n=row['negative_control'];Mn=9<<n['h'];p=n['p'];An=n['a']+n['j']*Mn
        assert 0<n['a']<Mn and n['a']%(9<<old_h)==old_a
        assert (12*n['a']-7*Mn)%P==0 and p>cutoff
        assert An%(p*p)==0 and An%(p*p*p)!=0
    print('PASS h=',h,'J=',J,'a SHA256=',sha256(str(a).encode()).hexdigest())
    old_h,old_a=h,a
assert pair['h']==old_h and pair['a']==old_a and d>=100*old_h
print('PASS: all blocked candidates are ordinary nonnorms, for every matching actual label')
print('PASS: primitive positive witnesses and rejected even-valuation CRT controls')
print('certificate SHA256',sha256(path.read_bytes()).hexdigest())
