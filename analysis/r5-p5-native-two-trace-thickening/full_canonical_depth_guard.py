#!/usr/bin/env python3
"""Frozen full-B coefficient coprimality using a separate Lucas-matrix kernel.
Only the two frozen decimal constants are imported; no algorithm is shared.
No prime enumeration and no value of W(Z_E) is expanded.
"""
from integral_bezout import E,S
from math import gcd
import json

def zmod(n,M):
 def mul(a,b):
  return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%M
               for i in range(2) for j in range(2))
 a=(1,0,0,1);p=(78960998%M,-1%M,1,0)
 while n:
  if n&1:a=mul(a,p)
  p=mul(p,p);n//=2
 return 2496966*a[2]%M

g=gcd(E,S);e=E//g;B=S//g;c=pow(e,-1,B);k=(e*c-1)//B
assert e*c-B*k==1 and 0<c<B
rows={}
for name,n in [('g',g),('B',B),('e',e),('c',c),('k',k)]:
 z=zmod(E,n);w=(100*z**4+36*z*z+5)%n
 rows[name]={'bits':n.bit_length(),'gcd_W':gcd(w,n)}
 assert rows[name]['gcd_W']==1
exceptional={}
for p in (3,11,23):
 assert S%p==E%p==0
 z=zmod(E,p);w=(100*z**4+36*z*z+5)%p
 assert z==0 and w!=0
 exceptional[str(p)]={'Z_E':z,'W':w}
assert 4-2*356+49284==2**6*3*11*23
assert 356**2-4*49284==-2**8*5**2*11
print(json.dumps({'status':'PASS','full_B_coefficients':rows,
 'exceptional_primes_excluded':exceptional,
 'frozen_full_B_unequal_depth_thickening_excluded':True,
 'equal_depth_cancellation_excluded':False,'H_B_claim':None},indent=2))
