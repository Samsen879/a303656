"""Here: python3 -I -B -S code/radialpower.py | cmp - code/receipts/radialpower.txt"""
from fractions import Fraction as F
from functools import cache
from math import prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialsubset import fk,k,m,norm,weight,invI,SCALE,A,QT
from radialgrid import hi
from radial import bg
from rays import price
@cache
def vals(l):
    i=1/invI(l)
    A=1+i/(l-1)
    a=bg(l,1)[0];b=bg(l,2)[0]
    s=i/(l-1)*(a+b/(l-1))
    M=A*A+(i/(l-1))**2*(a+b/(l*l-1))
    r=s/(A+s)
    assert r==(F(2*l-1,3*l*(l+2))if l<=31 else F(1,(l+1)**2+1))
    return i,A,M,s,r
@cache
def mu(l,b):
    i,A,*_=vals(l)
    return weight(l,b)*(A+sum((bg(l,j)[0]*i/(l**(j-1)*(l-1)) for j in range(1,b+1)),F()))
@cache
def N(l,b,c):
    return weight(l,b)*weight(l,c)*(1+sum((bg(l,j)[0] for j in range(1,min(b,c)+1)),F()))
@cache
def J(l,j):
    return F(l**j*invI(l))-(l**(j-1)*invI(l) if j>1 else 1)
def psd(t):
    n=len(t);positive=0
    for j in range(n):
        d=t[j][j];assert isinstance(d,F) and d>=0
        if not d:
            assert all(v==0 for v in t[j][j+1:]);continue
        positive+=1
        for a in range(j+1,n):
            for b in range(j+1,n):t[a][b]-=t[a][j]*t[j][b]/d
    return positive
def algebra():
    n=nn=rank=count=0
    for l in fk.primes_upto(251)[1:]+[997,65537]:
        i,a,B,s,r=vals(l)
        assert a*a<B<norm(l) and 0<r<1
        for b in range(1,12):
            j=J(l,b);x,y=bg(l,b)
            assert 0<=x<=j/(l+1) and j-x==y*(1-F(1,l**(b-1)*(l+1)))
            if l**b<10**6:assert j==price(l**b)
            n+=1
        for b in range(10):
            assert mu(l,b)+weight(l,b)*sum(((J(l,j)-bg(l,j)[0])*i/((l-1)*l**(j-1))for j in range(1,b+1)),F())==m(l,0,b)
            for c in range(10):
                y=weight(l,b)*weight(l,c)*sum((J(l,j)-bg(l,j)[0]for j in range(1,min(b,c)+1)),F())
                assert N(l,b,c)+y==k(l,0,b,c)
                nn+=1
        def R(b,c):return N(l,b,c)-mu(l,b)*mu(l,c)/B
        def W(b,c):return r*(mu(l,b)*int(b==c)-mu(l,b)*mu(l,c)/B)-R(b,c)
        for fun in (R,W):
            rank+=psd([[fun(b,c) for c in range(10)] for b in range(10)])
            count+=1
    print('coefficients kernel entries PSD blocks positive pivots',n,nn,count,rank,flush=True)
def supports():
    for z in (8,10,12,14,16,18,20,24):
        Q=1<<z
        P=fk.primes_upto(max(31,1<<(z//2)))[1:]
        P=[(l,vals(l)[-1]) for l in P]
        assert all(a[1]>=b[1]for a,b in zip(P,P[1:]))
        out=[]
        def rec(i,w,t):
            out.append(t)
            for j in range(i,len(P)):
                l,r=P[j]
                if w*r<=1:break
                rec(j+1,w*r,(*t,l))
        rec(0,F(Q),())
        print('E',z,len(out),max(map(len,out)),max(prod(t) for t in out),max(max(t,default=1) for t in out))
        if z==16:
            print('rad E',*sorted(prod(t) for t in out))
    print('supports checked',flush=True)
def saved(l,L,w):
    i,a=vals(l)[:2]
    def pr(h):
        return J(l,h)*(i/((l-1)*l**(h-1)))**2/norm(l)
    assert l**L==w
    H=1-a*a/norm(l)-sum(pr(h)for h in range(1,L+1))
    x,y=[sum(pr(h)/l**(k*(L+1-h))for h in range(1,L+1))for k in (1,2)]
    return H,x,y
def tails():
    Z=(28,32,40)
    b0=SCALE
    partial=[[0,0,0]for z in Z]
    tot=[[0,0]for z in Z]
    den=SCALE*SCALE
    for l in fk.primes_upto(A)[1:]:
        d=(l-1)**2
        if l>97:
            for (a,b,c),t in zip(partial,tot):
                t[0]+=(a*b0+SCALE*d-1)//(SCALE*d)
                t[1]+=((b*b+c*SCALE)*b0+den*d-1)//(den*d)
        a,b=(4,3) if l<=31 else(2,1)
        dd=d*b*b;z=dd+a*b*(3*l-1)
        b0=(b0*z+dd-1)//dd
        L=1;w=l
        for m,row in zip(Z,partial):
            while w*l<=1<<m:L+=1;w*=l
            assert w<=1<<m<w*l
            tri=((a*b*l,z*w),(a*(b*l-a+b*(L-1)*(l-1)),z*w),(a*(b*w-a),z*w*w))
            if l<=251:assert tuple(F(x,y)for x,y in tri)==saved(l,L,w)
            for j,(x,y) in enumerate(tri):row[j]+=(SCALE*x+y-1)//y
    print('log2Q H, mean, square x2^102 at 2^24 then weighted H and J2 through 2^24 x2^102')
    for m,row,t in zip(Z,partial,tot):
        a,b,c=[F(y,SCALE)for y in row]
        H=F(t[0],SCALE)+QT*(a+F(2,A))
        J2=F(t[1],SCALE)+QT*((b+F(2,A))**2+c+F(1,A*A))
        print(m,*row,*t)
        print('ceil H x1e18 J2 x1e24 J x1e15',m,ceil(H*10**18),ceil(J2*10**24),ceil(hi(J2)*10**15))
if __name__=='__main__':
    algebra();supports();tails();print('PASS')
