#!/usr/bin/env python3
"""Actual integer controls in the same Pell sequence, explicitly SURROGATES.
These E0,S0 do not replace the frozen H91 E,S and are not positive terms.
Expanded exact integers verify genuine depth doubling of the two-trace ideal.
"""
from math import gcd
from time import monotonic
import json

def pmul(a,b):return(a[0]*b[0]+250*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pell(n):
 a=(1,0);b=(39480499,2496966)
 while n:
  if n&1:a=pmul(a,b)
  n//=2
  if n:b=pmul(b,b)
 return a
def rmul(a,b):return(a[0]*b[0]-49284*a[1]*b[1],a[0]*b[1]+a[1]*b[0]-356*a[1]*b[1])
def D(n):
 a,b=(2,0),(0,1)
 for j in range(n):
  t=rmul((0,1),b);a,b=b,(t[0]-a[0],t[1]-a[1])
 return a
def contraction(fs):
 columns=[v for f in fs for v in (f,rmul((0,1),f))]
 index=0
 for i in range(len(columns)):
  for j in range(i):
   index=gcd(index,columns[i][0]*columns[j][1]-columns[i][1]*columns[j][0])
 return index//gcd(*(v[1] for v in columns))
def valuation(x,p):
 assert x
 v=0
 while x%p==0:x//=p;v+=1
 return v

start=monotonic();rows=[]
p=113;P=p*p
assert all(p%d for d in range(2,11))
assert tuple(v%p for v in pell(2*57))==(1,0)
assert all(tuple(v%p for v in pell(2*j))!=(1,0) for j in (3,19))
T19=(4*pell(19)[0]**2-2)%P;T76=(4*pell(76)[0]**2-2)%P
assert T19==1581 and (T76-T19)%P==113*42
r=6101;assert (r*r+356*r+49284)%P==0
assert 19+57*((((r-T19)//p)*pow(42,-1,p))%p)==2527
assert (r*r-2)%P==564
assert 19+57*((((564-T19)//p)*pow(42,-1,p))%p)==1387
for g,e in ((19,2),(2527,1),(1387,2)):
 m=3;E0=g*e;S0=g*m;c=pow(e,-1,m);k=(e*c-1)//m
 xg,zg=pell(g);t=4*xg*xg-2
 xe,ze=pell(E0);xs,zs=pell(S0);W=100*ze**4+36*ze*ze+5
 fs=[]
 for j,value in ((m,2),(c,t),(m+c,t)):
  a,b=D(j);fs.append((a-value,b))
 H=gcd(W,zs);J=contraction(fs[:2]);I=contraction(fs)
 C=2000;D0=22*C;W2=W*W
 a0=(-pow(W2,-1,D0))%D0;j0=(1+a0*W2)//D0
 lam=4*xe*xe-2+125*C*W*(50*ze*ze+9)*j0
 assert (D0*j0-1)%W2==0 and (lam-(4*xe*xe-2))%(C*W)==0
 lam_mod=lam%W2
 assert (lam_mod*lam_mod+356*lam_mod+49284)%W2==0
 cols=[v for f in fs[:2] for v in(f,rmul((0,1),f))]
 assert gcd(*(v[1] for v in cols))==1
 # The existing index is J; adding (-lambda,1) preserves it exactly.
 assert gcd(J,*(v[0]+lam*v[1] for v in cols))==J
 assert H==113 and I==2000*113
 assert J==2000*(113 if g==19 else 113**2)
 R=8*k*xs*xe*ze*(50*ze*ze+9)*zs-c*W
 assert gcd(H*H,R)==J//2000
 h=valuation(zs,113);d=valuation(W,113)
 assert (h,d)==((1,2) if e==1 else (1,1))
 assert t%(113**2)==(1581 if g==19 else (6101 if e==1 else 564))
 rows.append({'g0':g,'E0':E0,'S0':S0,'m':m,'e':e,'c':c,'k':k,
 'H':H,'K':J//2000,'three_trace_contraction':I,'two_trace_contraction':J,
 'v113_Z_S':h,'v113_W_Z_E':d,'v113_R':valuation(R,113),
 'ordinary_integer_depth_formula':True,
 'explicit_ideal_normal_form':True,'lambda_bits':lam.bit_length(),'W_bits':W.bit_length(),'Z_S_bits':zs.bit_length(),
 'physical_trace_mod113_squared':t%(113**2)})
print(json.dumps({'status':'PASS','scope':'same Pell base; surrogate E0,S0 only',
 'frozen_H91_changed':False,'controls':rows,'elapsed_seconds':monotonic()-start},indent=2))
