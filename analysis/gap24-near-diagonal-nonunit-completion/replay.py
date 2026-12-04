from fractions import Fraction as F
from itertools import product
from math import gcd
M=216*13**2
n=M
X,H=27*n**300,9*n**200
sheets=((3,2,73,966,1437),(3,2,181,30,33),
        (1,1458,73,462210,317),(1,1458,181,290166,199))
for (q0,t0,alpha,ell,bs),sign in product(sheets,(-1,1)):
    t=t0*(n**111+1); q=n**135+q0
    while gcd(q,t)>1:
        q+=M
    c=q+t; Q=c*c+q*q
    k=24
    Nd=k-q*ell+t*bs
    assert Nd%M==0
    D=Nd//M
    y0=-D*pow(t,-1,q)%q
    b0=bs+M*y0
    base=sign*5*n**150
    b=base+(b0-base)%(M*q)
    A=(24+b*c)//q
    assert A*q-b*c==24 and (A-b-ell)%M==0
    lhs=(-F(k*c,Q)-b0)/(M*q)
    rhs=F(k*(q+c),M*t*Q)-F(ell,M*t)-F(D*pow(q,-1,t),t)
    assert (lhs-rhs).denominator==1
    f=(A-q)**2+(b+c)**2
    assert f%4==0 and f%13==0 and f%169!=0 and (f+96)%13!=0
    m=f//4
    assert m%216==alpha and X<=3*(m-H) and m<=X
    a=b*Q+k*c
    def square(level):
        return q*q*(Q*(4*level+48-Q)-k*k)
    assert sign*a>0 and a*a==square(m)
    assert square(m-H)<a*a<square(m+H)

r=3; p=3; v=p**6; w=p**(6+r); Mp=M//(p**r); t=1458; q0=1
phases={}
N=0
for alpha,ell,bs in ((73,462210,317),(181,290166,199)):
    for j,h,lam in product(range(v),(1,3,v),(0,7,v-1)):
        u=q0+M*j
        assert (24-u*ell+t*bs)%M==0 and gcd(u,w)==1
        D=(24-u*ell+t*bs)//M
        lhs=(-h*D*pow(u,-1,v)+lam*j)%v
        rhs=pow(Mp,-1,w)*(-h*(24+t*bs)*pow(u,-1,w)+lam*u+h*ell-lam*q0)%w
        assert rhs%(p**r)==0 and rhs//(p**r)==lhs
        if h==1 and lam==0 and j in (0,27):
            phases[alpha,j]=(u%v,lhs)
        N+=1
    assert phases[alpha,0][0]==phases[alpha,27][0]
    assert phases[alpha,0][1]!=phases[alpha,27][1]
beta,gamma=F(9,20),F(37,100)
ke=beta-(gamma+F(1,2))/3
te=ke+F(1,2)-beta
assert beta+gamma-ke==3*gamma/2+te/2
assert F(2,3)-max(F(1,6)+gamma,beta+(gamma-te)/2,beta+gamma-ke)==F(1,150)
print("Eight native near-diagonal endpoint controls passed.")
print(f"{N} exact lifted 3^6/3^9 controls passed; raw collapse rejected in both phases.")

