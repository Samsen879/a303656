"""Independent fourth-root reconstruction by complete divisor splitting.
Only the F_11 polynomial factor kernel is reused from public PR150;
no prior fourth-root mask, candidate file or lift code is used.
"""
import sys,json,time
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path('sources/pr150/analysis/r5_local_gram_normalization_simple_root').resolve()))
import rank8_poly as f
p=11
add=f.add;mul=f.mul;scale=f.scale;trim=f.trim
sub=lambda a,b:add(a,b,-1)
sq=lambda a:mul(a,a)
deg=lambda a:len(a)-1
D=lambda a,q:scale(a,pow(q,-1,11))
def divs(h,c0,cap):
 fac=f.factor(h)
 for ee in product(*(range(e+1) for _,e in fac)):
  dd=sum(e*deg(q) for e,(q,_) in zip(ee,fac))
  if dd>cap or deg(h)-dd>cap:continue
  q=[1]
  for e,(g,_) in zip(ee,fac):
   for _ in range(e):q=mul(q,g)
  yield scale(q,c0*pow(q[0],-1,11))
def canonical(rows):
 w1=(rows[0][1]-rows[1][1])%11
 assert w1
 u=pow(w1,-1,11)
 return [[x*pow(u,j,11)%11 for j,x in enumerate(row)]+[0]*(5-len(row)) for row in rows]
a=(1,5,25,125);b=(9,81,1,729)
start=time.perf_counter();counts=[0,0,0];found=[]
for tail in product(range(11),repeat=4):
 # Complete parameter-scaling quotient, independently enumerate each orbit.
 if tail!=min(tuple(x*pow(u,j+1,11)%11 for j,x in enumerate(tail)) for u in range(1,11)):continue
 w=trim([7,*tail]);prod_uv=sub([2],sq(w))
 for uu in divs(prod_uv,9,4):
  vv=f.div(prod_uv,uu)
  S=D(add(uu,vv),2)
  yy=[D(add(S,w),2),D(sub(S,w),2),D(sub(vv,uu),4)]
  counts[0]+=1
  L=scale(sub(sq(yy[0]),sq(yy[1])),3)
  J=add(sub(sq(yy[0]),[9]),L)
  Delta=add(scale(sq(sub(L,[2])),9),J)
  for E in divs(Delta,5,8):
   G=f.div(Delta,E);counts[1]+=1
   H=D(add(E,G),2);C=D(sub(E,G),2)
   Y3sq=D(sub(sub(add(H,scale(J,7)),scale(L,9)),[9]),7)
   y3=f.root(Y3sq,9)
   if y3 is None:continue
   A=D(sub(H,scale(sub(L,[2]),3)),2)
   B=sub(L,scale(A,7));K=add(J,scale(A,2))
   rows=yy+[y3]
   if any(sq(rows[i])!=add(sub(sub(K,scale(A,b[i])),scale(B,a[i])),[a[i]*b[i]]) for i in range(4)):raise AssertionError('recovery')
   assert sq(C)==sub(mul(A,B),K)
   counts[2]+=1
   if any(deg(y)>0 for y in rows):found.append(canonical(rows))
assert len(found)==4 and len({json.dumps(x) for x in found})==4
expected=json.loads(Path('seed_lifting/quartic_seeds.json').read_text())
assert sorted(found)==sorted(expected)
print('PASS',counts,'four canonical nonconstant seeds; plus fourth-sign reflection','seconds',time.perf_counter()-start)
Path('seed_lifting/independent_census_results.json').write_text(json.dumps({'counts':counts,'canonical_nonconstant_seeds':found,'fourth_signs':[1,-1],'runtime_seconds':time.perf_counter()-start},indent=2))
