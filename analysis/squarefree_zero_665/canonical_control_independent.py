#!/usr/bin/env python3
"""Independent complete-box and native-fiber controls, using integers only.

Reads the frozen witness data but imports no producing code. Primality is
proved by recursive Lucas n-1 certificates; no probable-prime test is used.
"""
from pathlib import Path
from math import gcd, isqrt, prod
from itertools import product
import json

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT/'canonical_control.json').read_text())
N, X, Q, b, D = (data[k] for k in ('N','X','Q','b','D'))
assert X < N <= 2*X and N % Q == b
assert (X,Q,b,D) == (10**26,216,84,2)

def axis(base, lower_power, upper_power, step):
    exponents, e, value = [], 0, 1
    while value**upper_power <= X:
        if e % step == 0 and value**lower_power >= X:
            exponents.append(e)
        e += 1
        value *= base
    return exponents

cs = axis(3,8,4,2)
ds = axis(5,3,2,18)
assert cs == data['axes']['c'] == [8,10,12]
assert ds == data['axes']['d'] == [18]

certs = data['primality_certificates']
proved, checking = set(), set()
def prove_prime(n):
    if n in proved:
        return
    assert n not in checking and str(n) in certs
    checking.add(n)
    cert = certs[str(n)]
    if n == 2:
        assert cert == {'base': True}
    else:
        factors = {int(q): e for q,e in cert['factors'].items()}
        assert all(q<n and isinstance(e,int) and e>=1 for q,e in factors.items())
        assert prod(q**e for q,e in factors.items()) == n-1
        for q in factors:
            prove_prime(q)
        a = cert['a']
        assert 1 < a < n and pow(a,n-1,n) == 1
        assert all(gcd(pow(a,(n-1)//q,n)-1,n)==1 for q in factors)
    checking.remove(n)
    proved.add(n)
for n in sorted(map(int,certs)):
    prove_prime(n)
assert len(proved) == 22

u = data['squarefree_core_prime']
assert u in proved and u % 4 == 1
gx,gy = data['gaussian_core_coordinates']
assert gx*gx+gy*gy == u
a,bb,c,d = data['positive_sun_witness']
assert (a,bb) == (gx+gy,gx-gy)
assert (c,d) == (10,18)
assert a*a+bb*bb+3**c+5**d == N

box = []
for c,d in product(cs,ds):
    numerator = N-3**c-5**d
    assert numerator > 0 and numerator % D == 0
    v = numerator//D
    assert v == data['cores'][str(c)]
    assert v%4==1 and gcd(v,6)==1
    if c==10:
        assert v==u
        status = 'squarefree Gaussian norm: certified prime and explicit two squares'
    else:
        p,expected = data['negative_inert_controls']['c'+str(c)]
        assert p%4==3 and p in proved
        valuation,t=0,v
        while t%p==0:
            t//=p
            valuation+=1
        assert valuation==expected==1
        status = f'not a Gaussian norm: v_{p}={valuation}'
    box.append({'c':c,'d':d,'core':v,'status':status})

targets = {int(p):r for p,r in data['target_fiber_residues'].items()}
period_x,period_y = 2027025,225225
step_x,step_y = period_x//3,period_y//3

def exact_order_by_cycle(base,p):
    value,k = 1,0
    while True:
        value=value*base%p
        k+=1
        if value==1:
            return k
        assert k<p

masks,orders = {},{}
for p,target in targets.items():
    assert p%4==3 and N%p==target
    assert all(p%q for q in range(2,isqrt(p)+1))
    ox,oy = exact_order_by_cycle(9,p),exact_order_by_cycle(5**18,p)
    assert period_x%ox==0 and period_y%oy==0
    orders[p]=[ox,oy]
    points=[]
    for i,j in product(range(3),repeat=2):
        c=2*(period_x+i*step_x)
        d=18*(period_y+j*step_y)
        assert c>0 and d>0 and c%2==d%18==0
        if (pow(3,c,p)+pow(5,d,p)-N)%p==0:
            points.append([i,j])
    masks[p]={'points':points,'bits':sum(1<<(3*i+j) for i,j in points)}
assert {p:m['bits'] for p,m in masks.items()} == {163:7,1783:73,811:272,10531:160}
union=0
for m in masks.values():
    union |= m['bits']
assert union==511

result={
    'N':N,'X':X,'Q':Q,'b':b,'D':D,
    'complete_c_axis':cs,'complete_d_axis':ds,
    'recursive_Lucas_prime_nodes_verified':len(proved),
    'complete_box':box,'genuine_squarefree_norm_edges_in_complete_box':1,
    'Sun_witness':[a,bb,10,18],
    'native_four_rows_orders':orders,'native_conditional_fiber_masks':masks,
    'fiber_union_bits':union,
    'scope':'Conditional 3x3 fiber is covered, while this same N has exactly one true SF edge in its complete canonical box. This is not a full local cover.',
    'status':'PASS: all boundaries, primality certificates, identities, valuations and masks verified with exact integers',
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
