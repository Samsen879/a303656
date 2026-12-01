"""Independent modular coprimality and physical projection controls."""
from ast import Assign, literal_eval, parse
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd, prod
from pathlib import Path

vals={}
for row in parse(Path("sources/2089/verify.py").read_text()).body:
    if isinstance(row,Assign) and len(row.targets)==1:
        k=getattr(row.targets[0],"id",None)
        if k in ("cs","K"):
            vals[k]=literal_eval(row.value)
J,K=vals["cs"],vals["K"]
t=5**10
G=[comb(27,i)*t**(27-i)-(comb(20,i)*t**(20-i) if i<=20 else 0)
   for i in range(28)]
G[0]+=3**540-3**113+7986363
C,u=divmod(G[0],441*39929)
assert u==0 and C>0 and C.bit_length()==832 and C%4==1
assert gcd(C,2*3*7*863*J[0]*J[-1]*G[1])==1

def trim(v,m):
    a=[z%m for z in v]
    while a and a[-1]==0:
        a.pop()
    return a
def deriv(v):
    return [i*x for i,x in enumerate(v) if i]
def coprime(a,b,m):
    a,b=trim(a,m),trim(b,m)
    steps=0
    while b:
        # Every pivot must be a unit even with the unknown composite C.
        inv=pow(b[-1],-1,m)
        while len(a)>=len(b):
            k=len(a)-len(b)
            u=a[-1]*inv%m
            for i,x in enumerate(b):
                a[k+i]=(a[k+i]-u*x)%m
            while a and a[-1]==0:
                a.pop()
        a,b=b,a
        steps+=1
    assert len(a)==1 and gcd(a[0],m)==1
    return steps
degrees=[coprime(a,b,C) for a,b in ((G,deriv(G)),(J,deriv(J)),(G,J))]
Fpoly=[sum(G[i]*J[k-i] for i in range(len(G)) if 0<=k-i<len(J))
       for k in range(34)]
assert gcd(Fpoly[0],863)==1
monic_recip=trim(Fpoly[::-1],863)
assert len(monic_recip)==34 and monic_recip[0]==0 and monic_recip[1]!=0
st=coprime(monic_recip,deriv(monic_recip),863)

def jacobi(a,n):
    result=1
    a%=n
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                result=-result
        if a%4==n%4==3:
            result=-result
        a,n=n%a,a
    return result if n==1 else 0
assert jacobi(J[0]*G[1],C)==-1
assert J[0]==501228532251972**2+1005558538971546**2
assert gcd(501228532251972,1005558538971546)==2*21**8
assert J[-1]==K*K==73357241204652567645542560**2+258332181548692548**2
assert gcd(73357241204652567645542560,258332181548692548)==4*863
print("unit-pivot coprimality at the composite C and reciprocal 863",degrees,st,jacobi(J[0]*G[1],C))

L,n=2940465204810,1339546211
s0=3**10+5**8
def reads(e,b,p,T):
    return [pow(b,e+L*j,p) for j in range(T)]
def table(p,q):
    X,Y=reads(10,3,p,q),reads(8,5,p,q)
    U,V=reads(10,3,q*q,q),reads(8,5,q*q,q)
    full=Counter((u+v-s0)%(q*q)//q for u in U for v in V)
    deleted=Counter((u+v-s0)%(q*q)//q for i,(x,u) in enumerate(zip(X,U))
                    for y,v in zip(Y,V) if (x+y-n)%p==0)
    return full-deleted
P=F(1)
local={}
for p,q in ((431,43),(827,59),(2287,127)):
    B=table(p,q)
    K=sum(B.values())
    pp=F(q-1,q)*F(q+1,q)**2+sum(F(v,K)**2 for v in B.values())/(q*q)
    P*=pp
    local[q]=pp
    # Average leading norm kernels inside a fixed aligned q^2 shift coset.
    for e in range(2,9):
        prob=F(1,q**(e-2))
        weight=prob*F(q**e,q**(2*((e+1)//2)))
        weight+=sum(F(q-1,q**(j-1))*F(q+1,q) for j in range(2,e,2))
        assert weight==1
assert P-1==F(4323174453243645796742668742119343,90295787251603282549463042762501640)
a,b=F(24,23),1-F(1,23*22)
assert a*a/23+b*b*F(22,23)==1+F(1,11638)
print("square projection exact floor",P-1)
print("fresh 23 exact increment",P/11638)

p,q,r,T=431,43,947,473
# Build the three independent physical reads on the same index pairs,
# then evaluate the joint conditional means directly.
X,Y=reads(10,3,p,T),reads(8,5,p,T)
U,V=reads(10,3,q*q,T),reads(8,5,q*q,T)
H,I=reads(10,3,r,T),reads(8,5,r,T)
joint=Counter(((u+v-s0)%(q*q)//q,(h+i)%r) for h,u,x in zip(H,U,X)
              for i,v,y in zip(I,V,Y) if (x+y-n)%p)
K=sum(joint.values())
A=[sum(joint[j,k] for k in range(r)) for j in range(q)]
B=[sum(joint[j,k] for j in range(q)) for k in range(r)]
# Aggregate numerators on integer scales for the two classes of q^2 targets.
unaligned=sum(((r+1)*K-r*z)**2 for z in B)
aligned=sum(((r+1)*A[j]-r*joint[j,k])**2 for j in range(q) for k in range(r))
q_r=F(q-1,q)*F(q+1,q)**2*F(unaligned,r**3*K*K)+F(aligned,q*q*r**3*K*K)
r_only=F(unaligned,r**3*K*K)
assert q_r-local[q]*r_only==F(3983946884,1800359225818127481375)
assert q_r-local[q]==F(43872263408,35894971411069723425)
print("947 exact joint clock increment after all three squares",
      (q_r-local[q])*local[59]*local[127])
