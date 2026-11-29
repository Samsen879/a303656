#!/usr/bin/env python3
"""Build exact two-list CRT interval matches at cutoff2539.
The lists are generated from native phase integers, not a previous verifier.
All array arithmetic is guarded to stay inside signed64.
"""
from math import isqrt,prod
from fractions import Fraction
from pathlib import Path
import json,time
import numpy as np
root=Path(__file__).resolve().parent
start=time.perf_counter()
N=3**540+5**270+7986363
S=sorted(3**(5+18*u)+5**(200+9*v) for u in range(30) for v in range(19))
L=S[-1]+1; TOP=min(3**545+5**200,3**5+5**371)
def val(x,p):
 e=0
 while x%p==0:x//=p;e+=1
 return e
P=[p for p in range(3,2540,4) if all(p%d for d in range(2,isqrt(p)+1))]
V={p:[val(N-s,p) for s in S] for p in P}
E={p:max(V[p]) for p in P}
M=prod(p**E[p] for p in P)
lo=-((N-L)//M);hi=(TOP-1-N)//M
assert -(1<<63)<lo<0<hi<(1<<63)
allowed={};counts={}
for p in P:
 pe=p**E[p];inv=pow((M//pe)%p,-1,p)
 bad={(-((N-s)//pe)*inv)%p for s,e in zip(S,V[p]) if e==E[p]}
 assert 0 not in bad
 a=np.ones(p,dtype=np.bool_);a[list(bad)]=False
 allowed[p]=a;counts[p]=len(bad)
def wheel(primes):
 x=np.array([0],dtype=np.int64);q=1
 for p in primes:
  ap=np.flatnonzero(allowed[p])
  assert (q-1)*p<(1<<63) and (q-1)*(p-1)<(1<<63)
  x=(x[:,None]+q*((ap[None,:]-x[:,None])*pow(q,-1,p)%p)).reshape(-1)
  q*=p
 return q,x
left=(331,443,463);right=(503,523,563)
p1,x=wheel(left);p2,y=wheel(right);D=p1*p2
assert 2*D+abs(lo)<(1<<63)
assert max(p1,p2)**2<(1<<63)
A=((x*pow(p2,-1,p1))%p1)*p2
B=((y*pow(p1,-1,p2))%p2)*p1
A.sort();B.sort()
assert len(np.unique(A))==len(A) and len(np.unique(B))==len(B)
assert int(A[-1])<D and int(B[-1])<D
B.astype('<u8').tofile(root/'cutoff2539_B.bin')
# Each row specifies exactly one nonempty B interval for a fixed A.
# j=A+B-offset equals t-lo and is nonnegative throughout the native window.
records=[]
dtype=np.dtype([('A','<u8'),('begin','<u4'),('end','<u4'),('offset','<i8')])
for k in (0,1,2):
 lower=k*D+lo-A;upper=k*D+hi-A
 good=(lower<=D-1)&(upper>=0)
 aa=A[good];low=np.maximum(lower[good],0);up=np.minimum(upper[good],D-1)
 first=np.searchsorted(B,low,side='left');end=np.searchsorted(B,up,side='right')
 keep=end>first
 out=np.empty(int(np.count_nonzero(keep)),dtype=dtype)
 out['A']=aa[keep];out['begin']=first[keep];out['end']=end[keep];out['offset']=k*D+lo
 records.append(out)
records=np.concatenate(records)
records.tofile(root/'cutoff2539_ranges.bin')
match_count=int(np.sum(records['end'].astype(np.int64)-records['begin']))
remaining=sorted((p for p in P if p not in left+right),key=lambda p:(-Fraction(counts[p],p),p))
# Shift to j=t-lo before native C++ filtering.
header=['#pragma once','#include <cstdint>','namespace frozen2539 {',
        f'constexpr std::int64_t LO={lo}LL;',f'constexpr std::int64_t HI={hi}LL;',
        f'constexpr std::uint64_t EXPECTED_MATCHES={match_count}ULL;']
for p in remaining:
 shifted=allowed[p][(np.arange(p)+lo%p)%p]
 header.append(f'static constexpr char mask_{p}[]="'+''.join('1' if z else '0' for z in shifted)+'";')
# First16 filters compile with literal divisors; later only tiny survivor lists remain.
header.append('inline bool pass(std::uint64_t j){')
for p in remaining: header.append(f'  if(mask_{p}[j%{p}]==\'0\')return false;')
header+=['  return true;','}','}']
(root/'cutoff2539_masks.hpp').write_text('\n'.join(header)+'\n')
meta={'cutoff':2539,'inert_prime_count':len(P),'N':str(N),'M':str(M),'M_digits':len(str(M)),
      'L':str(L),'TOP':str(TOP),'t_min':lo,'t_max':hi,'coarse_candidate_count':hi-lo+1,
      'left_primes':left,'right_primes':right,'left_modulus':p1,'right_modulus':p2,
      'crt_modulus':D,'left_count':len(A),'right_count':len(B),'nonempty_ranges':len(records),
      'exact_two_list_matches':match_count,'remaining_filter_order':remaining,
      'prepare_elapsed_seconds':time.perf_counter()-start}
(root/'cutoff2539_prepare.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps({k:v for k,v in meta.items() if k not in ('M','N','L','TOP','remaining_filter_order')},indent=2))
