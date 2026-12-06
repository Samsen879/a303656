from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
o = base / "verify_frozen.py"
n = base / "verify_nine.py"
assert sha256(o.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(n.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d = run_path(str(o))
R,M,K,T,pell = (d[k] for k in ("R","M","K","T","powring"))
run_path(str(n))
E,S = 2*(R+M*K),2*M*T
z = pell(E,4259**2)[1]
assert pell(S,4259**2) == (1,0)
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017

p,q = 1439,1439**3
assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
assert pow(11,719,p)==p-1 and pell(S*719*p*p,q)==(1,0)
z,zz = (pell(E+S*i,q)[1] for i in (1010400,915614))

def W(z):
    return 100*z**4+36*z*z+5

assert W(z)%q==1567535797 and W(zz)%q==1604808775
assert (p*932)**2%q==5*W(z)%q and (p*808)**2%q==5*W(zz)%q
assert pow(-(100*zz*zz+18)*pow(22,-1,p)%p,719,p)==p-1

ys = (413,1026)
assert all((22*y*y+100*z*z+18)%p==0 for y in ys)
cases = [(2017,10228,5576),(2017,11252,3016),(2017,11528,1676),
         (2017,11596,1112),(2297,12768,1710),(2297,12882,0),
         (2297,11704,5054),(3061,16472,6106)]
rows=[]
for B,A,C in cases:
    n0=A*A+C*C
    e0=11*n0+100*B*B
    L=isqrt(n0*e0)
    assert L*L==n0*e0 and B*n0*L%p
    h=n0*pow(L,-1,p)%p
    rows.append(tuple((9*pow(100,-1,p)-z*z*pow(2,-1,p)
                       -y*z*pow(5*h,-1,p))%p for y in ys))
assert rows==[(189,124)]*4+[(517,1235)]*2+[(1224,528),(22,291)]
assert [tuple(pow(k,719,p) for k in row) for row in rows]==(
    [(p-1,1)]*6+[(p-1,p-1),(p-1,1)])

B,A,C=cases[4]
n0=A*A+C*C
e0=11*n0+100*B*B
L=isqrt(n0*e0)
y,k=2631546374,942113425
h=n0*pow(L,-1,q)%q
assert (11*y**4+(100*z*z+18)*y*y-4)%q==0
assert (k*k-9*pow(50,-1,q)-11*y*y*pow(100,-1,q)
        +10*y*z*pow(50*h,-1,q))%q==0
tau=y*pow(10*h,-1,q)%q
x=(A*(z+tau)-C*k)*pow(B,-1,q)%q
w=(C*(z+tau)+A*k)*pow(B,-1,q)%q
N,n1=x*x+w*w,2*(A*x+C*w)
e1,e=11*n1+200*B*z,100*z*z+18+11*N
inv=pow(2*L,-1,q)
g1=(n0*e1+n1*e0)*inv%q
G=(n0*e+n1*e1+N*e0-g1*g1)*inv%q
assert (x,w,G)==(1879761660,1448785835,1046358777)
assert (N*e-4-G*G)%q==0
print(rows,(x,w,G))
