#!/usr/bin/env python3
"""Here: python3 -I -B -S code/valuation_edge.py"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd,comb
from random import Random
R=Random(351)
def val(x,p):
 if not x:return 1000000
 a,b=x.numerator,x.denominator
 k=0
 while a%p==0:a//=p;k+=1
 while b%p==0:b//=p;k-=1
 return k
def red(x,p):return x.numerator*pow(x.denominator,-1,p)%p
def bound(p,N):
 M=1
 while p**M<=N:M+=1
 return M
def evalpiece(P,z):
 return sum(c*z**j for j,c in P.items())
ne=nx=nt=ll=nh=nq=0
for seed in range(80):
 r,s=R.randint(1,4),R.randint(1,4)
 u,v,U,V=[R.randrange(-3,4) for j in range(4)]
 if u*V-v*U==0:continue
 X,Y=F(9)**u*F(25)**v,F(9)**U*F(25)**V
 C={(i,j):F(R.choice([-7,-1,1,4,8]))*3**R.randrange(7)*5**R.randrange(7) for i in range(r+1) for j in range(s+1) if R.randrange(4)}
 C[0,0]=-sum(c*X**i*Y**j for (i,j),c in C.items() if i or j)
 C={ij:c for ij,c in C.items() if c}
 if not C:continue
 for p,q,a,b,x,y in [(3,25,u,U,v,V),(5,9,v,V,u,U)]:
  ph={(i,j):val(c,p)+2*(a*i+b*j) for (i,j),c in C.items()}
  low=min(ph.values()); W=[z for z in C if ph[z]==low]
  assert len(W)>=2
  found=0
  for (i,j),(I,J) in combinations(W,2):
   h,k=I-i,J-j; l=gcd(h,k); h//=l;k//=l
   def cross(z):return h*(z[1]-j)-k*(z[0]-i)
   if min(map(cross,W))<0<max(map(cross,W)):continue
   def index(z):return (z[0]-i)//h if h else (z[1]-j)//k
   L=[index(z) for z in W if not cross(z)]
   if min(L)<0 or max(L)>l:continue
   found+=1; ne+=1;ll+=l
   D=h*a+k*b; xi=h*x+k*y
   lo=min(index(z) for z in C if not cross(z))
   P={index(z)-lo:c*F(p)**(2*index(z)*D-val(C[i,j],p)) for z,c in C.items() if not cross(z)}
   assert all(val(c,p)>=0 for c in P.values())
   assert max(t for t,c in P.items() if val(c,p)==0)-min(t for t,c in P.items() if val(c,p)==0)==l
   rho=pow(q,xi,p)
   m=next(t for t in range(l+1) if sum(comb(e,t)*pow(rho,e-t,p)*red(c,p) for e,c in P.items() if e>=t)%p)
   nh+=m; M=bound(p,60)
   ex={z for z in range(-30,31) if pow(q,z,p)==rho and val(evalpiece(P,F(q)**z),p)>m*M}
   nq+=len(ex)
   assert len(ex)<=m
   if xi in ex:nx+=1
   else:
    nt+=1
    assert any(cross(z) and ph[z]-low<=m*M for z in C)
    assert min(F(ph[z]-low,2*abs(cross(z))) for z in C if cross(z))<=F(m*M,2)
  assert found
print(ne,ll,nh,nx,nt,nq)
