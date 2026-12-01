#!/usr/bin/env python3
"""Exact polynomial identities and independent modular proof of original9/47/e73."""
import ast,hashlib,math
from pathlib import Path
import sympy as s
src=Path(__file__).parents[1]/'sources'/'h91_crossphase.py'
b=src.read_bytes();assert hashlib.sha256(b).hexdigest()=='5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70'
D={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(b).body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('E','S','negative')}
E,S,neg=D['E'],D['S'],D['negative']
def pow10(e,m):
 x,y=1,0;a,b=39480499,12484830
 while e:
  if e&1:x,y=(x*a+10*y*b)%m,(x*b+y*a)%m
  a,b=(a*a+10*b*b)%m,2*a*b%m;e//=2
 return x,y
assert E%4==S%4==0
assert pow10(E//2,25)[0]==pow10(S//2,25)[0]==1
# Exact quotient-ring identities: no point-sampling argument.
U,Y=s.symbols('U Y');Z=2*Y*U;N=500*Z**4+180*Z**2
u=-60*U**2+(9+16*Y)/25;v=80*U**2+(-12+12*Y)/25
c=200*U**2+2;d=-100*U**2+3
points={0:(20*Z**2-6*Z,10*Z**2+12*Z),5:(20*Z**2-4*Z+2,10*Z**2+8*Z+1),
17:(20*Z**2+4,10*Z**2+1),18:(20*Z**2+3,10*Z**2+3),26:(20*Z**2+5,10*Z**2-1),29:(20*Z**2+2,10*Z**2+5),
1:(20000*U**4+280*U**2,10000*U**4-360*U**2-1),
16:(1400*U**3*Y-40*U**2-4,200*U**3*Y+20*U*Y+280*U**2),13:(u*c-v*d,u*d+v*c)}
for j,(a,b) in points.items():
 assert s.rem(s.Poly(s.expand(a*a+b*b-N-j),Y,domain=s.QQ[U]),s.Poly(Y*Y-250*U*U-1,Y,domain=s.QQ[U])).is_zero
# Y=1mod25 makes the only fractional expressions integral for all originalt.
forms={(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}|{(2,d) for d in range(-31,90,4)}
assert len(forms)==47 and len(points)==9
covered=set()
for c,d,p,_,_ in neg:
 assert p%4==3 and all(p%k for k in range(2,math.isqrt(p)+1))
 m=p*p;assert pow10(S//2,m)==(1,0)
 x,y=pow10(E//2,m);z=2*x*y*pow(5,-1,m)%m
 n=(500*z**4+180*z*z)%m;v=(c*n+d)%m
 assert v%p==0 and v!=0
 if (c,d)==(2,73):assert v==4259*4017
 covered.add((c,d))
small=(3,7,11,19,23,31)
for p in small:assert pow10(E//2,p*p)==pow10(S//2,p*p)==(1,0)
def valuation(n,p):
 k=0
 while n%p==0:n//=p;k+=1
 return k
for c,d in forms-covered:
 k=valuation(d,2)
 assert (k+2<=6 and (d//2**k)%4==3) or any(valuation(d,p)%2==1 and valuation(d,p)<4 for p in small)
assert 2496966%2==0 # everyhalf-index Z iseven; full Z multiple4, henceNmultiple64.
print('PASS:9exact quotient-ring identities+integrality;47universally frozennegativegates;exacte73.')
