#!/usr/bin/env python3
"""Actual linear-variance tail coefficients on a finite interval.
All positive decimal arithmetic is rounded upward; multiplicative orders
are checked by exact modular arithmetic. No survival claim beyond35801.
"""
from decimal import Decimal as D,localcontext,ROUND_CEILING
from array import array
from math import isqrt
from pathlib import Path
import argparse,json,time
ap=argparse.ArgumentParser();ap.add_argument('--limit',type=int,default=1000000);args=ap.parse_args()
T=args.limit;Y=35801;assert T>=Y
t0=time.monotonic();spf=array('I',range(T+1))
for p in range(2,isqrt(T)+1):
 if spf[p]==p:
  for n in range(p*p,T+1,p):
   if spf[n]==n:spf[n]=p

def factors(n):
 out=[]
 while n>1:
  p=spf[n];out.append(p)
  while n%p==0:n//=p
 return out

def order(base,p,split):
 d=p-1;fs=factors(d)
 for q in fs:
  while d%q==0 and pow(base,d//q,p)==1:d//=q
 assert pow(base,d,p)==1 and all(pow(base,d//q,p)!=1 for q in factors(d))
 if split and pow(base,d,p*p)!=1:d*=p
 m=p*p if split else p
 assert pow(base,d,m)==1
 return d

with localcontext() as ctx:
 ctx.prec=60;ctx.rounding=ROUND_CEILING
 Delta=D(1);ratio=D(1);total=D(0);inert=D(0);splitcost=D(0);naive9=D(0);rows=0;counts=[0,0]
 for p in range(5,T+1):
  if spf[p]!=p:continue
  split=p%4==1;m=p*p if split else p
  if p>Y:
   o9=order(9,p,split);o5=order(5**18,p,split);h=max(o9,o5)
   c=Delta*D(m)/D((m-1)**2*h)
   c9=Delta*D(m)/D((m-1)**2*o9)
   total+=c;naive9+=c9;rows+=1;counts[split]+=1
   if split:splitcost+=c
   else:inert+=c
  Delta*=D(m)/D(m-1)
  if split:ratio*=D(p)/D(p+1)
 # Use the independently proved RS/order tail envelope with conservative
 # fixed root Y constants, but actual anchor ratio at T.
 g=D(3)*ratio/D(5)
 root=D(isqrt(T))  # lower square-root bound => upper reciprocal
 tail=g*D(107)/D(100)*D(10001)/D(10000)*D(5)/D(2)*D(24)/D(7)/root + g*D(11)/D(10)*D(10001)/D(10000)/D(T)
 allbound=total+tail
 zero=allbound*D(4)/D(3)
 zero6=allbound*D(6)/D(5)
 out={'cutoff_start':Y,'cutoff_end':T,'rows_exact_order_checked':rows,'inert_rows':counts[0],'split_rows':counts[1],'decimal_precision':ctx.prec,'rounding':'ROUND_CEILING for every positive arithmetic operation','finite_c_upper':str(total),'finite_inert_c_upper':str(inert),'finite_split_c_upper':str(splitcost),'finite_9_only_c_upper':str(naive9),'anchor_ratio_upper':str(ratio),'delta_inverse_upper':str(Delta),'analytic_remainder_upper':str(tail),'C_35801_upper':str(allbound),'terminal_zero_mass_upper_via_inverse_4over3':str(zero),'terminal_zero_mass_upper_via_inverse_6over5':str(zero6),'seconds':time.monotonic()-t0,'scope':'actual linear-variance coefficients only; analytic RS/order tail theorem is separate input; no finite survival at endpoint asserted'}
 Path(__file__).with_name(f'explicit_native_tail_{T}.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out,indent=2))
