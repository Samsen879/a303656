from pathlib import Path
from runpy import run_path
from hashlib import sha256
from math import isqrt
import sys
pr=Path(sys.argv[1]); orig=Path(sys.argv[2])
assert sha256(pr.read_bytes()).hexdigest()=="ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(orig.read_bytes()).hexdigest()=="17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
f=run_path(str(pr)); run_path(str(orig),run_name="__main__")
R,M,pell,K0,stride=(f[k] for k in ("R","M","powring","K0","A"))
for p in (4,11):
 assert pell(2*R,p)[1]==0 and pell(2*M,p)==(1,0)
def tr(z):return 500*z**4+180*z*z
p=5483
assert all(p%d for d in range(2,isqrt(p)+1)) and pow(11,(p-1)//2,p)==p-1
for a,d,u in [(274,1,2678),(4895700,2,4491)]:
 k=K0+a*stride
 if "bans" in f:
  assert all(a%p!=b for p,b in f["bans"].items())
 q=p**(d+1)
 z=pell(2*(R+M*k),q)[1]
 assert (tr(z)+25)*pow(5,-1,q)%q==p**d*u
 q=4259**2
 z=pell(2*(R+M*k),q)[1]
 assert (2*tr(z)+73)%q==4259*4017
def nn(z):return sum(x*x for x in z)
def mul(z,w):a,b=z;c,d=w;return a*c-b*d,a*d+b*c
def add(z,w):return z[0]+w[0],z[1]+w[1]
def scale(a,z):return a*z[0],a*z[1]
def qr(z,w):a,b=z;c,d=w;return (a*c+b*d,b*c-a*d),nn(w)
def div(z,w):
 a,m=qr(z,w)
 assert all(x%m==0 for x in a);return tuple(x//m for x in a)
def gcdg(z,w):
 while w!=(0,0):
  a,m=qr(z,w);q=tuple((2*x+m)//(2*m) for x in a)
  v=mul(q,w);z,w=w,(z[0]-v[0],z[1]-v[1])
 return z
for z,u,v,D0 in [(4,384,105,202),(12,8792,2615,6682)]:
 w=(tr(z)+25)//5; A=50*z*z+9
 assert u*u-11*v*v==w and A*A+44==25*w
 assert u%4==0 and v%2==1
 D,r=divmod(10*u-2*A,11); C=10*v
 assert r==0 and D==D0 and D%40==2
 assert C*C+16==D*(4*A+11*D)
 X=(4,-C)
 g=div(gcdg((D,0),X),(1,1))
 assert nn(g)==D
 B=(g[0],-g[1])
 P=div(X,g)
 assert all((a-b)%2==0 for a,b in zip(P,B))
 V=tuple((a-b)//2 for a,b in zip(P,B))
 zeta=add(add(mul(V,V),mul(V,B)),scale(3,mul(B,B)))
 assert mul(mul(g,g),zeta)==(8-A*D,-2*C)
 assert nn(zeta)==25*w
 h=gcdg(zeta,(5,0))
 assert nn(h)>=5
 gg=next(t for t in [(2,1),(2,-1)] if all(t0%5==0 for t0 in qr(zeta,t)[0]))
 sol=div(zeta,gg)
 assert nn(sol)==tr(z)+25
 print(z,D,sol)
print("Exact sign normalization and corrected Gaussian reconstruction passed")
