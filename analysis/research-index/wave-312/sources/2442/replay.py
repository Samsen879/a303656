from fractions import Fraction as Q

w = 145136801226917022041956472894336429954
a,b,c = 11000*w*w+35600*w-15989, 40000*w*w-492800, -640000
I,J = a*a-3*b, 9*a*b-2*a**3-27*c
D = a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
M,G,J0 = (391600*w+782401)//3, D//(2**12*3**2*5**6), abs(J)//2
s,u = Q(-a,3), Q(-40,11)
def g(x): return ((x+a)*x+b)*x+c
def red(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m
z1=1331*b-9680*a+52800
def Z(h): return 4800+z1*h+(1331*a-14520)*M*h*h+1331*M*M*h**3
def crt(rows):
    x,n=0,1
    for b,m in rows:
        x+=n*((b-x)*pow(n,-1,m)%m)
        n*=m
    return x

k=crt(((2,8),((-Z(1)*pow(3,-1,J0)-1)*pow(9*I,-1,J0),J0),
       (0,5*M*241),(2*pow(3*I,-1,G),G),(2,11)))
t=1+9*I*k-27*J*J*k**3
r=s+J*k
def lift(target):
    h=crt(((0,2**7*3**2*5**3),(1,J0),((-3*t-4800)*pow(z1,-1,M),M),
           (0,G),(23137,241**3),(red((target-u)/M,t*t),t*t)))
    assert Z(h)%t == 0
    return u+M*h, Z(h)//t

x,K=lift(r)
assert D%2473==1333 and red(x,2473)==2312
assert red(g(x),2473**2)==1258*2473
assert all(red(g(z),2473) for z in (s,r,u))
assert (-K//3)%433==405 and pow(405,216,433)==432
y=red((Q(-3*M,1331)-g(s))/(3*r*r+2*a*r+b),abs(t))
xx,KK=lift(r+t*y)
assert (-KK//3)%abs(t)==1 and (-KK//3)%17==12
assert pow(12,8,17)==16 and red(g(xx),2473)!=0
assert g(792)%29**2==0 and 792%29==9
assert [red(z,29**2)//29 for z in (g(s),s-792,g(r),r-792)]==[8,3,25,13]
for z in (x,xx):
    v=red(g(u)*(u-9)*g(z)*(z-9),29)
    assert v==21 and (8*3*25*13*v)%29==8 and pow(8,14,29)==28
