from fractions import Fraction as F
from itertools import product
from math import gcd
M=216*13**2; N=M; n=N**12; J=N**51
X,H=27*N**600,9*N**400
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def make(c,a,d,b): return c*a[0]+d*b[0],c*a[1]+d*b[1]
def first(lo,cls,mod): return lo+(cls-lo)%mod
edges=(((n,2*n+1),(1,2),3,4),((2*n+1,3*n+2),(2,3),2,2))
seeds=(((5,3),(2403,1437),(63,33)),((1,245),(13,3161),(233,57061)))
for (e,v,cw,cb),(r0,A73,A181),f,alpha,sgn in product(edges,seeds,(0,1),(73,181),(-1,1)):
    u=make(J,e,-1,v)
    A0=A73 if alpha==73 else A181
    assert det(e,u)==1 and det(A0,r0)==24
    t0,ell,bs=det(r0,u)%M,det(A0,u)%M,det(e,A0)%M
    w=cw*N**207//(1+f)+det(e,r0)
    cell=f*(J-1)
    t=first(cell*w+w//3,t0,M)
    while gcd(w,t)>1: t+=M
    assert cell*w<t<(cell+1)*w
    r=make(t,e,w,u); Q=dot(r,r)
    assert gcd(*r)==1 and Q==w*w*dot(u,u)+2*w*t*dot(u,e)+t*t*dot(e,e)
    Nd=24-w*ell+t*bs
    assert Nd%M==0
    D=Nd//M
    b0=bs+M*(-D*pow(t,-1,w)%w)
    b=first(sgn*(cb*N**237//(1+f)),b0,M*w)
    assert (24+t*b)%w==0
    A=make((24+t*b)//w,e,b,u)
    assert det(A,r)==24 and all((a-bb)%M==0 for a,bb in zip(A,A0))
    F0=-F(24*dot(e,r),Q)
    assert ((F0-b0)/(M*w)-(F0-bs)/(M*w)-F(D*pow(t,-1,w),w)).denominator==1
    rN=(A[0]-r[1])**2+(A[1]+r[0])**2
    assert rN%4==0 and rN%13==0 and rN%169!=0 and (rN+96)%13!=0
    m=rN//4; a=b*Q+24*dot(e,r)
    def bound(z): return w*w*(Q*(4*z+48-Q)-24**2)
    assert m%216==alpha and X<=3*(m-H) and m<=X
    assert sgn*a>0 and a*a==bound(m) and bound(m-H)<a*a<bound(m+H)

e,v,cw,cb=edges[1]; u=make(J,e,-1,v); r0,A73,A181=seeds[1]
w=cw*N**207+det(e,r0); p=3; a=5; r=3; q=p**a; qw=p**(a+r); Mp=M//(p**r)
assert w%q==0 and w%(3*q)!=0
count=0
for seed in (A73,A181):
    t0,ell,bs=det(r0,u)%M,det(seed,u)%M,det(e,seed)%M
    seen={}
    for j,h,lam in product(range(q),(1,3,q),(0,7,q-1)):
        t=t0+M*j
        assert (24-w*ell+t*bs)%M==0 and gcd(t,qw)==1
        D=(24-w*ell+t*bs)//M
        lhs=(h*D*pow(t,-1,q)+lam*j)%q
        rhs=pow(Mp,-1,qw)*(h*(24-w*ell)*pow(t,-1,qw)+h*bs+lam*(t-t0))%qw
        assert rhs%(p**r)==0 and rhs//(p**r)==lhs
        if h==1 and lam==0 and j in (0,9): seen[j]=t%q,lhs
        count+=1
    assert seen[0][0]==seen[9][0] and seen[0][1]!=seen[9][1]

B,Y,W,S,R=F(9,20),F(1,2),F(1,6),F(1,50),F(21,200)
Jp=R-S; P=B-R; K=(2*B+R-2*S-Y)/3
terms=(W+2*P-B,2*P-K,3*P/2,3*P/2+S-R+(K+Y-B)/2)
assert max(terms)+Jp+2*S==F(2,3)-F(1,150)
assert 2*S+Jp-2*R==-F(17,200)
print("Thirty-two genuine growing-edge fan endpoint fixtures passed.")
print(f"{count} lifted nonunit phase controls and the exact aperture budget passed.")

