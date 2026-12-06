#!/usr/bin/env python3
"""Standalone exact obstruction for actual c=85/86 and n multiple24.

No producer code, no factorization package, no network. Frozen integer
inputs are read from the supplied plain JSON; only E,S are needed for
this universal all-n theorem. All polynomial operations are exact.
"""
from fractions import Fraction
from pathlib import Path
import json
import sys
from hashlib import sha256
from runpy import run_path

if not __debug__: raise SystemExit("Re-run without -O")
p=23
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('frozen_specification.json')
data=json.loads(src.read_text())
assert data['baseline']=='21ca85cc4eb2058ea165ceedabeb60425532a54d'
E,S=int(data['E']),int(data['S'])
fixture=Path(__file__).with_name('original_h91_first_joint_odd_veto.py')
assert sha256(fixture.read_bytes()).hexdigest()=='d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c'
original=run_path(str(fixture))
assert (E,S)==(original['E'],original['S'])
assert tuple(data['gamma_Qsqrt250'])==tuple(original['GAMMA'])
original['frozen_controls']()
assert E>0 and S>0 and E%24==0 and S%24==0
assert data['positive_offsets']==[0,1,5,13,16,17,18,26,29]
assert len(data['negative_certificates'])==47 and data['e']==73
assert data['target_tenth_offset']==25
print('PASS literal frozen E,S divisible24; 9/47/e73 scope retained')

def mul_pair(v,w):
 return ((v[0]*w[0]+250*v[1]*w[1])%p,(v[0]*w[1]+v[1]*w[0])%p)
gamma=(39480499%p,2496966%p)
assert gamma==(10,17)
g=(1,0); values={}
for n in range(1,25):
 g=mul_pair(g,gamma);values[n]=g
assert values[24]==(1,0) and values[12]==(22,0) and values[8]==(11,11)
print('PASS order gamma modulo23 exactly24; all native X_n=1')

c=Fraction(85,86);X=Fraction(1)
s=(2*(1+c*c)*X+4*c)/(2*c*X+1+c*c)
D=1-c*s+c*c
J=s**3-2*s
a=(s-2*c)/(D*J)
b=a*(s*s-1)-(1-c*c)/D
assert (s,a,b)==(2,43,-42)
def res(v):
 v=Fraction(v);assert v.denominator%p
 return v.numerator*pow(v.denominator,-1,p)%p
assert tuple(map(res,[c,2*c*X+1+c*c,s,D,J,a,b]))==(5,13,2,16,4,20,4)
assert all(res(v)!=0 for v in [2*c*X+1+c*c,D,J,a])
assert res(-4*b/a)==13 and (-2*pow(res(a),-2,p))%p==10
print('PASS exact coefficient specialization and all denominator units')

M=[1,356,49286,356,1]
assert sum(v*2**i for i,v in enumerate(M))%p==0
assert sum(i*v*2**(i-1) for i,v in enumerate(M) if i)%p==2
assert 48576*50000==2428800000
assert 2428800000==800**2*3795
assert 61**2<3795<62**2
print('PASS B0 degree4 and simple xi=2 place')

def trim(v):
 while len(v)>1 and v[-1]%p==0:v.pop()
 return [x%p for x in v]
def add(v,w):
 z=[0]*max(len(v),len(w))
 for i,x in enumerate(v):z[i]+=x
 for i,x in enumerate(w):z[i]+=x
 return trim(z)
def mul(v,w):
 z=[0]*(len(v)+len(w)-1)
 for i,x in enumerate(v):
  for j,y in enumerate(w):z[i+j]+=x*y
 return trim(z)
def rem(v,w):
 v=trim(v[:]);w=trim(w[:])
 while len(v)>=len(w) and v!=[0]:
  k=len(v)-len(w);x=v[-1]*pow(w[-1],-1,p)%p
  for j,y in enumerate(w):v[k+j]-=x*y
  v=trim(v)
 return v
f=[10,13,0,1]
q=[1]
for _ in range(23):q=rem(mul(q,[0,1]),f)
r=rem(add(q,[0,-1]),f)
assert r==[12,5,12]
A=[-9,-1];B=[-2,-2,2]
assert add(mul(A,f),mul(B,r))==[1]
vals=[sum(c*y**i for i,c in enumerate(f))%p for y in range(p)]
assert 0 not in vals
# Mutation: the proof rejects the missing constant and wrong Frobenius term.
assert add(mul(A,[9,13,0,1]),mul(B,r))!=[1]
assert add(mul(A,f),mul(B,[12,5,11]))!=[1]
print('PASS exact Frobenius remainder and Bezout identity; root-free cubic')
print('PROVED: all original c85/86 R_n irreducible over B0; no q,w,delta gate')
print('NOT CLAIMED: original integer V_n nonnorm; tenth Gaussian norm UNKNOWN')
