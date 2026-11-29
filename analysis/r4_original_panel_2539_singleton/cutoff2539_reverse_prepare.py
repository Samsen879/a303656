#!/usr/bin/env python3
"""Second implementation: regenerate residue conditions without the first tables.
Uses iterated division to obtain maximal-valuation rows, and direct evaluation
of each allowed digit. The engine performs an online monotone two-pointer join.
"""
import json,time
from pathlib import Path
from fractions import Fraction
from math import isqrt,prod
import numpy as np
root=Path(__file__).resolve().parent
clock=time.perf_counter()
N=3**540+5**270+7986363
X=[3**5]
for k in range(29):X.append(X[-1]*3**18)
Y=[5**200]
for k in range(18):Y.append(Y[-1]*5**9)
S=sorted(x+y for x in X for y in Y)
assert len(S)==len(set(S))==570
original=[N-s for s in S]
flags=bytearray([1])*2540;flags[0:2]=bytes(2)
for q in range(2,isqrt(2539)+1):
 if flags[q]:flags[q*q::q]=bytes((2539-q*q)//q+1)
P=[p for p in range(3,2540,4) if flags[p]]
E={};forbidden={}
for p in P:
 level=0;current=original
 while True:
  nxt=[r//p for r in current if r%p==0]
  if not nxt:break
  current=nxt;level+=1
 E[p]=level
 forbidden[p]={(-r)%p for r in current}
 assert 0 not in forbidden[p]
M=prod(p**E[p] for p in P)
L=S[-1]+1;TOP=min(X[-1]*3**18+Y[0],X[0]+Y[-1]*5**9)
lo=-((N-L)//M);hi=(TOP-1-N)//M
masks={};unshifted={}
for p in P:
 c=(M//p**E[p])%p
 assert c
 masks[p]=[c*(j+lo)%p not in forbidden[p] for j in range(p)]
 unshifted[p]=[j for j in range(p) if c*j%p not in forbidden[p]]
 assert len(unshifted[p])==p-len(forbidden[p])
def make_group(ps):
 modulus=ps[0];r=np.array(unshifted[ps[0]],dtype=np.int64)
 for p in ps[1:]:
  keep=np.array(unshifted[p],dtype=np.int64)
  # The mod-p linear equation is solved for the progression number.
  adjustment=(keep[np.newaxis,:]-r[:,np.newaxis])%p
  adjustment=adjustment*pow(modulus,-1,p)%p
  r=(r[:,np.newaxis]+modulus*adjustment).reshape(-1)
  modulus*=p
 return modulus,r
outer_ps=(503,523,563);inner_ps=(331,443,463)
po,ro=make_group(outer_ps);pi,ri=make_group(inner_ps)
D=po*pi
assert hi-lo+1<D and -D<lo<hi<D and 2*D+abs(lo)<2**63
assert max(po,pi)**2<2**63
outer=(ro*pow(pi,-1,po)%po)*pi
inner=(ri*pow(po,-1,pi)%pi)*po
outer.sort();inner.sort()
assert np.all(outer[1:]>outer[:-1]) and np.all(inner[1:]>inner[:-1])
outer.astype('<u8').tofile(root/'cutoff2539_reverse_outer.bin')
inner.astype('<u8').tofile(root/'cutoff2539_reverse_inner.bin')
order=sorted((p for p in P if p not in outer_ps+inner_ps),key=lambda p:(-Fraction(len(forbidden[p]),p),p))
h=['#pragma once','#include <cstdint>','namespace reverse2539 {',
   f'constexpr std::int64_t minimum={lo}LL;',f'constexpr std::int64_t maximum={hi}LL;',
   f'constexpr std::int64_t period={D}LL;']
for p in order:
 words=[]
 for i in range(0,p,64):words.append(sum(int(b)<<j for j,b in enumerate(masks[p][i:i+64])))
 h.append('static constexpr std::uint64_t bits_'+str(p)+'[]={'+','.join(str(w)+'ULL' for w in words)+'};')
h.append('inline bool permitted(std::uint64_t j){')
for p in order:
 h.append(f' {{auto r=j%{p}ULL; if(((bits_{p}[r>>6]>>(r&63))&1ULL)==0)return false;}}')
h+=[' return true;','}','}']
(root/'cutoff2539_reverse_bits.hpp').write_text('\n'.join(h)+'\n')
meta={'M':str(M),'t_min':lo,'t_max':hi,'coarse_count':hi-lo+1,'crt_period':D,
      'outer_modulus':po,'inner_modulus':pi,'outer_count':len(outer),'inner_count':len(inner),
      'prime_count':len(P),'remaining_order':order,'seconds':time.perf_counter()-clock}
(root/'cutoff2539_reverse_prepare.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps({k:v for k,v in meta.items() if k not in ('M','remaining_order')},indent=2))
