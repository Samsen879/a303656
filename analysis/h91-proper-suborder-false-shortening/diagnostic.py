from pathlib import Path
from runpy import run_path
audit = run_path(str(Path(__file__).with_name("check.py")))
J,N,exact_support,polynomial = (audit[k] for k in ("J","N","exact_support","polynomial"))
from math import gcd
d=99
x,y=1,0
for i in range(5*d//3): x,y=3*x+10*y,x+3*y
R=(4*x*x+3)//3
s=-20*y%R
a=(7969+2520*s)*pow(31,-1,R)%R
b=(39480499+12484830*s)%R
E,D=exact_support(R,b,d,(3,11))
X=pow(a,2*J,R)*pow(b,2*N,R)%R
Y=pow(a,2*J,R)*pow(b,2*(N%9),R)%R
g=gcd(d,2*(N-N%9))
assert g==9 and gcd(R,X-Y)==gcd(R,pow(b,g,R)-1)==D
assert D==164103042002881528216333 and gcd(R,polynomial(X,R))==199
assert gcd(R,pow(b,g,R)-1,polynomial(X,R))==gcd(R,polynomial(Y,R))==1
assert (X%199,Y%199,polynomial(Y,199))==(56,16,113)
Z=pow(a,2*J,R)*pow(b,2*(N%33),R)%R
assert Z==X
Tx,Ty=(X+pow(X,-1,R))%R,(Y+pow(Y,-1,R))%R
assert gcd(R,X*Y-1,Tx+Ty+356)==1
assert gcd(R,X*Y-1)==gcd(R,Tx+Ty+356)==1
assert (pow(X,-2,R)*polynomial(X,R)-pow(Y,-2,R)*polynomial(Y,R))%R==(
    (X-Y)*(X*Y-1)*pow(X*Y,-1,R)*(Tx+Ty+356))%R
for modulus,base,m,n,r in ((133,23,9,3,0),(133,23,9,10,1)):
    assert pow(base,m,modulus)==1
    xx,yy=pow(base,2*n,modulus),pow(base,2*r,modulus)
    k=gcd(m,2*(n-r))
    assert gcd(modulus,xx-yy)==gcd(modulus,pow(base,k,modulus)-1)
assert gcd(133,(pow(23,6,133)-1)**2)==7
assert gcd(133,pow(23,12,133)+pow(23,6,133)+1)==19
print("PASS disjoint proper-suborder agreement and native exact-order polynomial root")
