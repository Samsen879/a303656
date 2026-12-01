from fractions import Fraction as F
from sympy import symbols, together, Poly, cancel

def m(k): return (k**4-18*k*k-44)/100
def z(k,r): return (r+m(k)/r)/(2*k)

s,r,rp=symbols('s r rp')
lift=(4*s**4+198*s*s-1331)/3025
h=(r+rp)/s
xi=(3025*h*h-6*s*s-297)**2-5*(2*s*s+99)**2+5324
expr=z((25*r*r-11)/s,r)-z((25*rp*rp-11)/s,rp)-s*(r-rp)*xi/(8*11**4)
n= together(expr).as_numer_denom()[0]
assert Poly(n,rp,domain='QQ(s,r)').rem(Poly(r*rp-lift,rp,domain='QQ(s,r)')).is_zero
print('Identity: reduced numerator vanishes subject to exact r*rprime relation')

def residue(x,m): return x.numerator*pow(x.denominator,-1,m)%m
k,ra=F(925661038),F(44299)
zz=z(k,ra)
assert zz==89522465495867681358 and residue(zz,8)==6
a=10*zz*zz-(k*k-9)/5
y=m(k)/ra-ra
assert a==80142718284588195438901552183918752994153
assert y==165734916670448125272998970610
assert a*a+y*y==100*zz**4+36*zz**2+5
for k1 in range(-61,62):
 for k2 in range(1,14):
  if not k1: continue
  for rr in range(-31,32):
   if not rr: continue
   kf, rf=F(k1,k2),F(rr,11)
   z0=z(kf,rf)
   if z0.denominator%2 or z0.numerator%2: continue
   assert kf.denominator%2 and kf.numerator%4==2
   assert rf.denominator%2 and rf.numerator%2
   sf=(25*rf*rf-11)/kf
   rf1=(4*sf**4+198*sf**2-1331)/(3025*rf)
   kf1=(25*rf1**2-11)/sf
   assert residue(z(kf1,rf1)-z0,8)==4
print('Seed norm and mixed rational controls pass')
