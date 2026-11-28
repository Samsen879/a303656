"""Frozen degree-ten necessary gate: common determinant t^6/t^5 layers.
Two anchor branches, full fourth-root completion, no claim beyond this scope.
"""
import rank8_poly as m
from itertools import product
from time import perf_counter
p=11

def sqrt6(g):
 return [z for a,b in product(range(p),repeat=2) if m.rem(m.mul(z:=m.trim([a,b]),z),g)==[6]]
e=(1,1,1);f=(3,1,7);h=(10,8,9)
def cols(X,Y,Z):return [m.add(m.add(m.scale(X,e[i]),m.scale(Y,f[i])),m.scale(Z,h[i])) for i in range(3)]
def coeff(f,j):return f[j] if j<len(f) else 0
def key(Y):return tuple(coeff(y,j) for y in Y for j in range(1,7))
def act(k,t):return tuple(v*pow(t,j%6+1,p)%p for j,v in enumerate(k))
def canonical(k):return min(act(k,t) for t in range(1,p))
def allfirst():
 count=0;orbits=0;denoms=0
 Y=[9]
 for z1,z2,z3 in product(range(p),repeat=3):
  Z=m.trim([0,z1,z2,z3]);X=m.scale(m.add([6],m.mul(Z,Z),-1),5)
  yy=cols(X,Y,Z);count+=1;k=key(yy)
  if k==canonical(k):orbits+=1;yield yy
 for b,c in product(range(p),range(1,p)):
  Y=[9,b,c];roots=sqrt6(Y)
  if not roots:continue
  denoms+=1
  for z0 in roots:
   h0=-coeff(z0,0)*5%p
   for h1,h2 in product(range(p),repeat=2):
    Z=m.add(z0,m.mul(Y,[h0,h1,h2]));assert coeff(Z,0)==0
    X=m.div(m.add([6],m.mul(Z,Z),-1),Y)
    assert len(X)<=7 and len(Z)<=5
    yy=cols(X,Y,Z);count+=1;k=key(yy)
    assert all(coeff(yy[i],j)==coeff(yy[0],j) for i in (1,2) for j in (5,6))
    if k==canonical(k):orbits+=1;yield yy
 assert (count,orbits,denoms)==(14641,1466,55),(count,orbits,denoms)
 print('first_three_complete',{'paths':count,'scaling_orbits':orbits,'quadratic_denominators':denoms},flush=True)
def root(a,c0):
 a=m.trim(a)
 if not a or len(a)>13 or a[0]!=c0*c0%p:return None
 n=(len(a)-1)//2
 if 2*n!=len(a)-1:return None
 out=[c0]
 for j in range(1,n+1):out.append((a[j]-sum(out[k]*out[j-k] for k in range(1,j)))*pow(2*c0,-1,p)%p)
 return m.trim(out) if m.mul(out,out)==a else None

def completions(Y):
 xx=m.mul(Y[0],Y[0]);yy=m.mul(Y[1],Y[1]);L=m.scale(m.add(xx,yy,-1),3);J=m.add(m.add(xx,L),[9],-1)
 assert len(L)<=11
 D=m.add(m.scale(m.mul(m.add(L,[2],-1),m.add(L,[2],-1)),9),J)
 assert coeff(D,0)==7 and len(D)<=21
 ff=m.factor(D)
 for exps in product(*(range(k+1) for q,k in ff)):
  deg=sum(k*(len(q)-1) for k,(q,_) in zip(exps,ff))
  if deg>10 or len(D)-1-deg>10:continue
  E=[1]
  for k,(q,_) in zip(exps,ff):
   for j in range(k):E=m.mul(E,q)
  E=m.scale(E,5*pow(E[0],-1,p));G=m.div(D,E)
  H=m.scale(m.add(E,G),6);C=m.scale(m.add(E,G,-1),6)
  z2=m.scale(m.add(m.add(m.add(H,m.scale(J,7)),m.scale(L,-9)),[9],-1),8)
  for sign in (1,-1):
   Z=root(z2,sign*9%p)
   if Z is None:continue
   if any(coeff(Z,j)!=coeff(Y[0],j) for j in (5,6)):continue
   A=m.scale(m.add(m.add(m.add(m.mul(Z,Z),J,-1),m.scale(L,4)),[1],-1),9)
   B=m.add(L,m.scale(A,-7));K=m.add(J,m.scale(A,2))
   assert len(A)<=11 and len(B)<=11 and len(C)<=11
   assert m.add(m.mul(A,B),K,-1)==m.mul(C,C)
   roots=Y+[Z]
   for ai,bi,yi in zip((1,5,3,4),(9,4,1,3),roots):
    assert m.add(m.add(m.add(K,m.scale(A,-bi)),m.scale(B,-ai)),[ai*bi])==m.mul(yi,yi)
   yield sign,Z,C,A,B,K

if __name__=='__main__':
 import sys
 limit=int(sys.argv[1]) if len(sys.argv)>1 else 100000
 start=perf_counter();hits={};scanned=0
 for Y in allfirst():
  scanned+=1
  for sign,Z,C,A,B,K in completions(Y):
   U=key(Y+[Z]);can=canonical(U);kk=(sign,can)
   if kk not in hits:
    hits[kk]={'sign':sign,'coefficients':can,'sample_C':C}
    if any(can):print('nonconstant_orbit',len(hits),hits[kk],flush=True)
  if scanned>=limit:break
 result={'scanned':scanned,'complete':limit>scanned,'orbits':len(hits),'nonconstant':sum(any(k[1]) for k in hits),'records':list(hits.values()),'seconds':perf_counter()-start}
 assert scanned==1466 and result['complete']
 assert set(hits)=={(1,(0,)*24),(-1,(0,)*24)}
 print('PASS: 1466 orbits, two constant signed completions, no nonconstant completion',flush=True)
