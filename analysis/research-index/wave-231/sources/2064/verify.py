from fractions import Fraction as F
from math import isqrt

SCORE=10**18
N=155939673538953189365634
M=695533608
anchor=-(-N//M)
assert anchor==224201493278458 and anchor*M-N==452050830
target=224202369437801
budget=F(target-anchor-2,SCORE)
assert budget*SCORE==876159341
A0=F(7041247172467641,SCORE)
s=170
w=2**s
z=21*2**164
t=F(23,2**30)
c=F(2*w,3)
ell_low=F(69,100)*(s-2)
ell_up=max(F(128),F(25,36)*(s-1))
split_bound=F(23,2)
assert split_bound**2>=F(51,50)*ell_up
B=(F(227,200)+F(547,100)/ell_low)/isqrt(z)
B+=F(427,1000)/(z*ell_low)+F(5*3**40,4*z)
R=(24*B+F(3936,25*z))*F(2500,24649)
R+=(139*(1+F(25,18)*s)+512)/c
phi=F(135,8)*ell_up/c
assert phi<F(1,16) and z>=3**99
p=F(104,69)*z
assert F(w,32)>100+10*2**33+220
assert F(w,2)>p+230 and w>2*p+230 and w>p+70
a=A0*split_bound
assert t<F(48,10**9)
eps=F(1,2**220)
f=1+F(1,SCORE)
q=(F(225,10**6)+a*t/3)*phi
r=2**300
sq=F(isqrt((q.numerator*r*r)//q.denominator)+1,r)
losses=(a*t/3,f*(R+phi+3*eps)/t**2,2*f*(sq+3*eps)/t)
ceil=lambda y:-((-y.numerator*SCORE)//y.denominator)
assert tuple(map(ceil,losses))==(578168121,283017582,3)
total=ceil(sum(losses))
assert sum(losses)<budget and total==861185705
cap=anchor+total+2
assert cap==224202354464165 and target-cap==14973636

s=169
zmax=F(69,208)*2**s
spread_lo=F(51,50)*max(F(128),F(69,100)*(s-2))
hi=F(25,36)*s
K=24*F(2500,24649)*(F(227,200)+F(547,100)/hi)
ratio=F(9,16)*A0**4*spread_lo**2*K*K/zmax/budget**6
assert ratio>1
print('finite cap ticks:',cap,'margin:',target-cap,'loss:', total)
print('conservative family ratio lower, 1e-9:',int(ratio*10**9))
