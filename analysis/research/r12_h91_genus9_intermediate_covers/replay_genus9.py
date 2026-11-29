from fractions import Fraction as Q
from math import isqrt, prod
import sympy as S

x,y,z,r,t,a=S.symbols("x y z r t a")
roots=(0,70,-300)
def be(e): return prod(e-j for j in roots if j!=e)
def q(x,y): return (y+75*(x-70))/((x-75)*(x-70))
def U(q): return 1-5*q*q
f=x*(x-70)*(x+300)

D=(5250,-388500)
moves=((-1,-1,5,1),(0,1,5,0),(-5,-1,5,5))
chi=(-1,-5,5)
for e,(A,B,C,L),ratio in zip(roots,moves,(
        -4/(5*z+1)**2,-1/(5*z*z),4/(5*(z+1)**2))):
    R=q(x,y)
    new=q(e+be(e)/(x-e),-be(e)*y/(x-e)**2)
    num=S.together(new-(A*R+B)/(C*R+L)).as_numer_denom()[0]
    assert S.rem(num,y*y-f,y)==0
    assert S.cancel(U((A*z+B)/(C*z+L))/U(z)-ratio)==0

def sf(n):
    sign,n=(-1 if n<0 else 1),abs(n)
    for p in range(2,isqrt(n)+1):
        while n%(p*p)==0: n//=p*p
    return sign*n

expected=[
    ((1,210,-14,-15),(210,1,-15,-14)),
    ((1,70,-1295,-74),(1295,74,-1,-70)),
    ((1,-3,-74,222),(222,-74,-3,1))]
for e,goal in zip(roots,expected):
    vals=[1]+[be(e) if j==e else j-e for j in roots]
    trans=tuple(sf(u*v) for u,v in zip(vals,(1,)+chi))
    refl=tuple(sf(u*(D[0]-e)) for u in trans)
    assert (trans,refl)==goal

models=[
  (0,-4,-296,z*z-2*z-374,z**4-436*z*z+2368*z+138692,
   z**4+z**3-514*z*z+966*z+111296,z*z+z-296,Q(-77,2),Q(5057,4)),
  (-300,-280,1400,z*z-10*z-50,z**4+1220*z*z-11200*z+30500,
   z**4+5*z**3+890*z*z-2550*z-28000,z*z+5*z+280,Q(-61,2),Q(6161,4))]

for e,c,d,B,delta,P,Q0,z0,w0 in models:
    assert (e+Q(be(e),D[0]-e),Q(-be(e)*D[1],(D[0]-e)**2))==(c,d)
    A=3*c+230-z*z
    J=3*c*c+460*c-21000+2*d*z
    assert S.expand(A*A-4*J-delta)==0
    xx,yy=c+r,z*r-d
    N=(xx-e)*(((xx-75)*(xx-70))**2-5*(yy+75*(xx-70))**2)
    assert S.rem(4*N-B*(P+Q0*(2*r+A))**2,r*r+A*r+J,r)==0
    assert S.gcd(B*delta,S.diff(B*delta,z),z)==1
    assert S.degree(B*delta,z)==6 and S.Poly(B*delta,z).LC()==1
    x0,y0=Q(5041,4),Q(-387021,8)
    assert (y0+d)/(x0-c)==z0
    assert B.subs(z,z0)==Q(4741,4) and delta.subs(z,z0)==w0*w0

F=(models[1][3]*models[1][4]).subs(z,t-70)
H=(a-150)*(a*a-280*a+19520)
assert S.cancel(F-t**3*H.subs(a,t+5550/t))==0
assert S.cancel(t**6*F.subs(t,5550/t)-5550**3*F)==0
assert 150**2-4*5550==300 and isqrt(300)**2!=300
assert 68**2<4741<69**2

# Positive rows of the independently regenerated four-prime table.
rows=((0,0,0,0),(12,120,0,0),(24,60,0,0))
assert all(m%12==n%12==u==v==0 for m,n,u,v in rows)
print("PASS")

