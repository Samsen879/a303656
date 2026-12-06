from fractions import Fraction as F
from math import gcd, isqrt, prod

X,Z,M = 2**120,2**72,432*343
q,w,y = 4304109499,4322983723,4326129427
Q,J = q*w,32*M
s,t = 3**33+5**41,3**41+5**33
h = t-s
n0 = 1428056216230616132961699010649753788
a = n0%M
assert X<n0<=2*X and a%432==220
assert all(z%7!=0 or z%49==0 and z%343!=0 for z in (n0-s,n0-t))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def crt(a,m,b,d):
    return a+m*((b-a)*pow(m,-1,d)%d)
def circ(v):
    v %= 1
    return min(v,1-v)
def branch(x,p):
    core=sorted((q,w,x,y))
    K=Q*x*y
    D=M*K*p
    assert len(set(core))==4
    assert all(prime(v) and v%4==3 and v**5>X for v in core)
    assert prime(p) and p%4==3 and p>7 and gcd(K*p,h*M)==1
    assert prod(core[1:])<=2**128<K and K*min(core)>Z**2
    cap=min(Z//max(Q,x*y),Z//(min(Q,x*y)*p))
    assert cap==1 and D>=1024*J*X
    c=crt(crt((a-s)%M,M,0,y*x*p),M*y*x*p,h,Q)
    low=F((a-s)*pow(K*p,-1,M)%M,M)
    return F(c,D),low,D

x,p,z,p2=4389077131,163,4305279523,167
rho,low,D=branch(x,p)
rhop,lowp,Dp=branch(z,p2)
m,mp=x*p,z*p2
d=mp-m
assert x!=z and p!=p2 and abs(d)>X//(Q*y) and gcd(d,Q)==1
assert 0<circ(rho-rhop)<F(1,128*J)
assert 2*J<min(y,q,w) and 4*J*y<Q
r=next(r for r in range(M) if circ(r*(low-lowp))>=F(3,8))
js=[j for j in range(J+r,2*J+1,M) if j%p and j%p2]
assert len(js)==31

hi=F(4*X+1,2)-s
for j in js:
    u=j*h*pow(M*y,-1,Q)*(pow(m,-1,Q)-pow(mp,-1,Q))%Q
    assert gcd(u,Q)==1
    thetaq=F(u*pow(w,-1,q)%q,q)
    thetaw=F(u*pow(q,-1,w)%w,w)
    theta=thetaq+thetaw+j*(low-lowp)
    assert circ(j*(rho-rhop)-theta)==0
    assert circ(theta)+j*hi*(F(1,D)+F(1,Dp))<F(1,16)

raw_lower=F(len(js),2)
phi=(q-1)*(w-1)
induced_upper=len(js)*(F(1,q-1)+F(1,w-1)+F(1,phi))
print(a,a%432,n0%343,n0%7,r,len(js),d)
print("first factors",1,1)
print("upper and lower",induced_upper,raw_lower)
print("relative upper floor times 10^12",
      induced_upper*10**12//raw_lower)
