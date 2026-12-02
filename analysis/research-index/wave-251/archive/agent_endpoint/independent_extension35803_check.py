#!/usr/bin/env python3
"""Independent complete SF35803 extension replay, including refined17.
Requires adjacent sf35803_rows.json, sf35803_extension_certificate.json,
and refined17_robust_independent.py. Imports no producer implementation.
"""
from math import isqrt,lcm
from collections import Counter
from fractions import Fraction as F
import json,time,sys,runpy,contextlib,io,gzip
sys.set_int_max_str_digits(0)
from pathlib import Path
ROOT=str(Path(__file__).resolve().parent)+'/'
def fac(n):
 d={};q=2
 while q*q<=n:
  while n%q==0:d[q]=d.get(q,0)+1;n//=q
  q+=1 if q==2 else 2
 if n>1:d[n]=d.get(n,0)+1
 return d
def prime(n):
 return isinstance(n,int) and n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def ordinary_header(move):
 assert move['axis'] in (0,1) and isinstance(move['e'],int) and move['e']>=1 and prime(move['ell'])
def pencil_header(ell):
 assert prime(ell) and ell>=5
negative_controls=[]
for bad in [{'axis':2,'ell':7,'e':1},{'axis':0,'ell':15,'e':1},{'axis':0,'ell':7,'e':0}]:
 try:ordinary_header(bad)
 except AssertionError:negative_controls.append({'ordinary_rejected':bad})
 else:raise AssertionError('bad ordinary accepted')
for bad in (2,3,15,49):
 try:pencil_header(bad)
 except AssertionError:negative_controls.append({'pencil_rejected':bad})
 else:raise AssertionError('bad pencil accepted')
start=time.monotonic()
raw=json.load(gzip.open(ROOT+'sf35803_rows.json.gz','rt'));rows={int(p):r for p,r in raw.items()}
expected=[p for p in range(5,35804) if all(p%d for d in range(2,isqrt(p)+1))]
assert sorted(rows)==expected
for p,r in rows.items():
 m=p if p%4==3 else p*p;assert r['modulus']==m
 for ax,o in enumerate(r['orders']):
  b=9 if ax==0 else pow(5,18,m)
  if b==0:assert (p,ax,o)==(5,1,1);continue
  fs=fac(o)
  assert {int(q):e for q,e in r['factors'][ax].items()}==fs
  assert pow(b,o,m)==1 and all(pow(b,o//q,m)!=1 for q in fs)
proof=json.load(gzip.open(ROOT+'sf35803_extension_certificate.json.gz','rt'))
assert proof['limit']==35803
with contextlib.redirect_stdout(io.StringIO()):
 refined=runpy.run_path(ROOT+'refined17_robust_independent.py')['out']
assert refined['status']=='PASS'
active=set(rows);density=F(1);summary=[];ordinary_cost=F(0);pencil_costs=[]
def pencil_cost(C):
 ell,h,ps=C['ell'],C['survivors_lower'],C['rows']
 A=beta=J=F(1);lam=F(0)
 for p in ps:
  A*=F(p-1,p);beta*=F(p*(p-2),(p-1)**2);J*=F(p-1,p-2);lam+=F(1,p)
 gap=1-F(C['axes_bound']+C['nonzero_sum'],ell*ell);good=gap-F(2,ell)
 assert A>F(1,2) and good>0
 V=beta*(1+(J-1)/ell)-1
 cost=V/good+F(ell*ell,h)*lam**3/6
 pencil_costs.append({'ell':ell,'rows':len(ps),'h':h,'gap':str(gap),'cost_float':float(cost)})
 return cost
block_cost=F(0)
for move in proof['moves']:
 if 'block' not in move:
  ordinary_header(move)
  ax,ell,e=move['axis'],move['ell'],move['e']
  ee=max(rows[p]['factors'][ax].get(str(ell),0) for p in active)
  top={p for p in active if rows[p]['factors'][ax].get(str(ell),0)==ee}
  assert e==ee and top==set(move['rows']) and 0<len(top)<ell
  for j,p in enumerate(sorted(top)):
   mod=rows[p]['modulus'];q=ell-j
   assert q>=2
   ordinary_cost+=F(mod-q,mod*mod*(q-1))
  density*=F(ell-len(top),ell);active-=top;continue
 if move['block']=='refined_native17':
  C=move['certificate'];assert C['ell']==17 and C['survivors_lower']==2
  top={p for p in active if any(o%17==0 for o in rows[p]['orders'])}
  assert top==set(refined['block_rows'])==set(move['rows'])==set(C['rows'])
  assert all(o%289 for p in top for o in rows[p]['orders'])
  assert (C['axes_bound'],C['nonzero_sum'])==(49,67)
  density*=F(2,289);active-=top;block_cost+=pencil_cost(C)
  summary.append({'ell':17,'rows':len(top),'survivors_lower':2,'total':289,'rule':'refined17_allunit'})
  continue
 assert move['block']=='native_pencil'
 C=move['certificate'];ell=C['ell'];pencil_header(ell);top={p for p in active if any(o%ell==0 for o in rows[p]['orders'])}
 assert top==set(move['rows'])==set(C['rows'])
 assert all(p%4==3 for p in top)
 assert all(o%(ell*ell)!=0 for p in top for o in rows[p]['orders'])
 sx=[];sy=[];mixed=[]
 for p in sorted(top):
  A,B=rows[p]['orders']
  if A%ell==0 and B%ell==0:
   cert=next(r for r in C['mixed'] if r['p']==p)
   q=p-1
   while q%ell==0:q//=ell
   g=pow(3,q,p);h=pow(5,q,p);H=[pow(g,i,p) for i in range(ell)]
   assert len(set(H))==ell and h in H
   rr=H.index(h);assert cert['r']==rr
   ids={};lab=0
   for a in range(1,p):
    if a not in ids:
     for t in H:ids[a*t%p]=lab
     lab+=1
   assert len(ids)==p-1 and lab==(p-1)//ell
   hist=Counter((ids[u],ids[(1-u)%p]) for u in range(2,p))
   mm=max(hist.values());assert mm==cert['nonzero_max']
   assert dict(Counter(hist.values()))=={int(k):v for k,v in cert['histogram_counts'].items()}
   mixed.append((p,rr,mm,lcm(A,B)))
  elif A%ell==0:sx.append(p)
  else:sy.append(p)
 assert sx==sorted(C['single_x']) and sy==sorted(C['single_y'])
 a,b=len(sx),len(sy);assert max(a,b)<ell
 M=max(a,b);axis=ell*(a+b)-a*b;baseline=sum(r[2] for r in mixed)
 assert C['axes_bound']==axis and C['nonzero_sum']==baseline
 lowers=[]
 for c in range(2):
  for d in range(18):
   cost={}
   for p,rr,mm,orderH in mixed:
    ratio=-pow(5,d,p)*pow(pow(3,c,p),-1,p)%p
    if pow(ratio,orderH,p)==1:cost[rr]=min(cost.get(rr,ell),mm)
   extra=sum(max(0,ell-M-v) for v in cost.values()) if M else (1+sum(max(0,ell-1-v) for v in cost.values()) if cost else 0)
   upper=axis+baseline+extra
   pp=next(r for r in C['phases'] if (r['c0'],r['d0'])==(c,d))
   assert pp['upper']==upper and {int(k):v for k,v in pp['per_r_min_cost'].items()}==cost
   lowers.append(ell*ell-upper)
 assert min(lowers)==C['survivors_lower']>0
 density*=F(min(lowers),ell*ell);active-=top;block_cost+=pencil_cost(C)
 summary.append({'ell':ell,'rows':len(top),'survivors_lower':min(lowers),'total':ell*ell})
assert not active
total_cost=ordinary_cost+block_cost
assert total_cost<F(7,40)
x=F(7,40);exp_majorant=1+x+x*x/(2*(1-x/3))
assert exp_majorant==F(10769,9040)<F(6,5)
out={'status':'PASS','all_rows_verified':len(rows),'covered_prefix':proof['limit'],'covered_rows':len(expected),'ordinary_moves':len(proof['moves'])-len(summary),'pencil_blocks':summary,'survival_float':float(density),'ordinary_cost_float':float(ordinary_cost),'pencil_costs':pencil_costs,'total_cost_float':float(total_cost),'total_cost_upper':'7/40','exponential_majorant':'10769/9040','inverse_moment_upper':'6/5','phases':36,'seconds':time.monotonic()-start,'negative_controls':negative_controls,'independence':'No producer import; trial-primality/order proof checks, orbit-id cosets and independent refined17 cyclic-subgroup/CRT replay.'}
Path(ROOT+'independent_extension35803_check.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
