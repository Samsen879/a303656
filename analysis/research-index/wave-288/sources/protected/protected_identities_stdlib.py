#!/usr/bin/env python3
"""Exact 9/47/e73 proof certificates, standard library only.

Positive identities are reduced by explicit sparse arithmetic in
Q[w,y]/(y^2-1-250w^2), not checked on sampled points. Negative gates
retain their entire progression through verified modular returns.
The Pell kernel uses Lucas-U doubling, independent of pair powering.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from hashlib import sha256
import ast, json

source=Path(__file__).parent/'sources'/'h91_crossphase.py'
raw=source.read_bytes()
assert sha256(raw).hexdigest()=='5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70'
fixture={}
for node in ast.parse(raw.decode()).body:
    if isinstance(node,ast.Assign):
        for name in node.targets:
            if isinstance(name,ast.Name) and name.id in ('E','S','negative'):
                fixture[name.id]=ast.literal_eval(node.value)
E,S=fixture['E'],fixture['S']

class P:
    def __init__(self,value=0):
        self.d=({k:F(v) for k,v in value.items() if v} if isinstance(value,dict)
                else ({(0,0):F(value)} if value else {}))
    def __add__(self,other):
        other=other if isinstance(other,P) else P(other)
        d=self.d.copy()
        for k,v in other.d.items():d[k]=d.get(k,0)+v
        return P(d)
    __radd__=__add__
    def __neg__(self):return P({k:-v for k,v in self.d.items()})
    def __sub__(self,other):return self+-other
    def __rsub__(self,other):return other+-self
    def __mul__(self,other):
        other=other if isinstance(other,P) else P(other)
        d={}
        for (i,j),a in self.d.items():
            for (k,l),b in other.d.items():
                if j+l<2:
                    key=(i+k,j+l);d[key]=d.get(key,0)+a*b
                else:
                    assert j+l==2
                    for extra,c in ((0,1),(2,250)):
                        key=(i+k+extra,0);d[key]=d.get(key,0)+c*a*b
        return P(d)
    __rmul__=__mul__
    def __truediv__(self,n):return P({k:v/F(n) for k,v in self.d.items()})
    def __pow__(self,n):
        assert n>=0
        a,b=P(1),self
        while n:
            if n&1:a=a*b
            b=b*b;n//=2
        return a

w,y=P({(1,0):1}),P({(0,1):1})
assert not (y*y-250*w*w-1).d
z=2*w*y;N=500*z**4+180*z*z
u=-60*w*w+(9+16*y)/25;v=80*w*w+(-12+12*y)/25
c,d=200*w*w+2,-100*w*w+3
points={
 0:(20*z*z-6*z,10*z*z+12*z),
 5:(20*z*z-4*z+2,10*z*z+8*z+1),
 17:(20*z*z+4,10*z*z+1),18:(20*z*z+3,10*z*z+3),
 26:(20*z*z+5,10*z*z-1),29:(20*z*z+2,10*z*z+5),
 1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
 16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
 13:(u*c-v*d,u*d+v*c)}
for offset,(a,b) in points.items():
    assert not (a*a+b*b-N-offset).d,offset

def pell(n,M):
    u,v=0,1;P0=78960998
    for bit in bin(n)[2:]:
        a=u*(2*v-P0*u)%M;b=(v*v-u*u)%M
        u,v=(b,(P0*b-a)%M) if bit=='1' else (a,b)
    return (v-39480499*u)%M,2496966*u%M
def val(n,p):
    assert n
    k=0
    while n%p==0:n//=p;k+=1
    return k
def prime(p):return p>=2 and all(p%k for k in range(2,isqrt(p)+1))
def target(z,M):return (500*pow(z,4,M)+180*z*z)%M

assert pell(E//2,25)==(1,4) and pell(S//2,25)==(1,0)
# Thus y=1 mod25 on EVERY ordinary t, and u,v above are integers.
assert E%4==S%4==0
forms={(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,d) for d in range(-31,90,4)}
negative=fixture['negative'];assert len(forms)==47 and len(negative)==24
for c,d,p,r,k in negative:
    assert prime(p) and p%4==3
    assert (E//2-r)%k==0 and (S//2)%k==0
    assert pell(k,p*p)==(1,0)
    x,z=pell(r,p*p);residue=(c*target(2*x*z,p*p)+d)%(p*p)
    assert residue%p==0 and residue!=0
small=(3,7,11,19,23,31)
for p in small:assert prime(p) and pell(E//2,p*p)==pell(S//2,p*p)==(1,0)
assert pell(E,4)[1]==pell(S,4)[1]==0
remainder=forms-{(c,d) for c,d,*_ in negative};assert len(remainder)==23
for c,d in remainder:
    k=val(d,2)
    assert (k+2<=6 and (d//2**k)%4==3) or any(val(d,p)<4 and val(d,p)%2 for p in small)
assert (2*target(pell(E,4259**2)[1],4259**2)+73)%4259**2==4259*4017
print(json.dumps({'status':'PASS','positive_offsets':sorted(points),
 'identity_method':'exact sparse rational quotient arithmetic; no samples',
 'negative_forms':47,'prime_square_gates':24,'small_gates':23,
 'e73_residue':4259*4017,'quantifier':'every ordinary original t>=0'},indent=2))
