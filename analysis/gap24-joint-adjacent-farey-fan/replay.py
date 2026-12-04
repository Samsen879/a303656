from fractions import Fraction as F
from itertools import product
from math import gcd
M=216*13**2
N=M*M; n=N**15
X,H,J=27*N**300,9*N**200,M**5
e,u=(1,2),(n,2*n+1)
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def make(t,w): return t*e[0]+w*u[0],t*e[1]+w*u[1]
seeds=(((5,3),(2403,1437),(63,33)),((1,245),(13,3161),(233,57061)))
for (bot,A73,A181),cell,alpha,sgn in product(seeds,(0,J-1),(73,181),(-1,1)):
    A0=A73 if alpha==73 else A181
    assert det(e,u)==1 and det(A0,bot)==24
    t0,ell,bs=det(bot,u)%M,det(A0,u)%M,det(e,A0)%M
    w=3*N**120+det(e,bot)
    lower=cell*w+(w+2)//3
    t=lower+(t0-lower)%M
    while gcd(t,w)>1: t+=M
    assert cell*w<t<(cell+1)*w
    r=make(t,w); Q=dot(r,r)
    assert gcd(*r)==1
    assert Q==w*w*dot(u,u)+2*w*t*dot(u,e)+t*t*dot(e,e)
    Nd=24-w*ell+t*bs
    assert Nd%M==0
    D=Nd//M
    y0=-D*pow(t,-1,w)%w
    b0=bs+M*y0
    base=sgn*4*N**135
    b=base+(b0-base)%(M*w)
    assert (24+t*b)%w==0
    A=make((24+t*b)//w,b)
    assert det(A,r)==24 and all((a-bb)%M==0 for a,bb in zip(A,A0))
    rationalF=-F(24*dot(e,r),Q)
    assert (((rationalF-b0)/(M*w))-((rationalF-bs)/(M*w)+F(D*pow(t,-1,w),w))).denominator==1
    f=(A[0]-r[1])**2+(A[1]+r[0])**2
    assert f%4==0 and f%13==0 and f%169!=0 and (f+96)%13!=0
    m=f//4; a=b*Q+24*dot(e,r)
    def boundary(m): return w*w*(Q*(4*m+48-Q)-24**2)
    assert m%216==alpha and X<=3*(m-H) and m<=X
    assert sgn*a>0 and a*a==boundary(m)
    assert boundary(m-H)<a*a<boundary(m+H)

a,r=5,3; w=3*N**120+243
q0=1; p=3; q=p**a; qwide=p**(a+r); Mp=M//(p**r)
assert w%q==0 and w%(3*q)!=0
seen={}; count=0
for alpha,seed in ((73,(13,3161)),(181,(233,57061))):
    ell,bs=det(seed,u)%M,det(e,seed)%M
    for j,h,lam in product(range(q),(1,3,q),(0,7,q-1)):
        t=q0+M*j
        assert gcd(t,qwide)==1
        assert (24-w*ell+t*bs)%M==0
        D=(24-w*ell+t*bs)//M
        lhs=(h*D*pow(t,-1,q)+lam*j)%q
        rhs=pow(Mp,-1,qwide)*(h*(24-w*ell)*pow(t,-1,qwide)+h*bs+lam*(t-q0))%qwide
        assert rhs%(p**r)==0 and rhs//(p**r)==lhs
        if h==1 and lam==0 and j in (0,9):
            seen[alpha,j]=t%q,lhs
        count+=1
    assert seen[alpha,0][0]==seen[alpha,9][0] and seen[alpha,0][1]!=seen[alpha,9][1]

B,Y,W,R,Jp,K=F(9,20),F(1,2),F(1,6),F(1,20),F(1,120),F(3,20)
P=B-R
exponents=(W+2*P-B,2*P-K,3*P/2,3*P/2-R+(K+Y-B)/2)
assert max(exponents)+Jp==F(2,3)-F(1,120)
assert Jp-2*R==-F(11,120)
assert F(3,8)-B+(Jp-3*R)/4==-F(53,480)
print("Sixteen actual first/last Farey-cell endpoints passed.")
print(f"{count} lifted nonunit phase checks and exact fan budgets passed.")

