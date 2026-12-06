from fractions import Fraction as F
from hashlib import sha256
from math import floor, gcd, lcm
from pathlib import Path
from runpy import run_path
import sys

o,n = map(Path,sys.argv[1:])
assert sha256(o.read_bytes()).hexdigest()=="ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(n.read_bytes()).hexdigest()=="17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d=run_path(str(o))
R,M,K,T,pell=(d[k] for k in ("R","M","K","T","powring"))
run_path(str(n))
E=2*(R+M*(K+1010400*T))
z=pell(E,4259**2)[1]
assert pell(2*M*T,4259**2)==(1,0)
assert (2*(500*z**4+180*z*z)+73)%4259**2==4259*4017

p=1439
q=p*p
xi=2+F(808389013,p**4+1)
m,d=20*xi/(11-xi*xi),10*(11+xi*xi)/(11-xi*xi)
a,b,h=15*m/17,8*m/17,m/d
B=lcm(a.denominator,b.denominator)
A,C,L=int(B*a),int(B*b),int(B*B*m*d)
n0=A*A+C*C
assert gcd(A,C,B)==1 and L*L==n0*(11*n0+100*B*B)
assert B%83==0 and B%83**2 and n0%83 and pow(11,41,83)==1

def read(x,m):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,m)%m

z=pell(E,20*B*q)[1]
y,Y=45379278,1413098
tau=read(F(y,10)/h,q)
rows=[]
for k in (p,-p):
    x,w=read(a*(z+tau)-b*k,q),read(b*(z+tau)+a*k,q)
    rows.append((x,w,read((F(x*x+w*w)-y*y)/h+Y,q)))
assert rows==[(371998,759513,1630387),(85637,1555280,1630387)]
assert all((15*x+8*w)%q==1302469 for x,w,G in rows)

def close(center,r,M):
    x=r+M*floor((center-r)/M+F(1,2))
    return x,abs(x-center)

def crt(r,t):
    return r+q*((t-r)*pow(q,-1,20)%20)

hits=[]
for x,w,_ in rows:
    for s in range(0,20,5):
        for t in range(20):
            if (s*s+t*t)%20!=1:
                continue
            X,dx=close(a*z,crt(x,s),20*q)
            W,dw=close(b*z,crt(w,t),20*q)
            hits.append((max(dx,dw),X,W))
hits.sort()
H,X,W=hits[0]
assert H==F(69998471521735249978462383094305,25737573249119865464295359)
assert 2719699<H<2719700<hits[1][0]
J=abs(15*W-8*X)
assert J==55775640
zz=pell(E,20*B*q*lcm(8*L**3,J))[1]
s,r=divmod(zz-z,20*B*q)
assert r==0
X+=20*A*q*s
W+=20*C*q*s
assert gcd(X,W)==1 and X%5==0 and (X*X+W*W)%20==1
N,n1=X*X+W*W,2*(A*X+C*W)
e0,e1,e2=100*B*B+11*n0,200*B*zz+11*n1,100*zz*zz+18+11*N
g1=F(n0*e1+n1*e0,2*L)
G=(n0*e2+n1*e1+N*e0-g1*g1)/(2*L)
assert read(G,5*q)==7842550 and (N*e2-4-read(G,q)**2)%q==0
assert G.denominator%3**6==0 and G.denominator%3**7 and G.numerator%3
print(rows,H,"primitive boundary, v3(G)=-6")
