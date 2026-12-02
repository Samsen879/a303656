from pathlib import Path
root=Path(__file__).resolve().parent
def complex_mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def norm(x):
    return sum(v*v for v in x)

E,U,W=20186395111860173428050,696150,156026934144900
K=E-U*(127*103*131*151+1)//2
J,zeta=W//2,U//2
assert all(t%2==0 for t in (E,U,W,K,J))
assert min(E//2,zeta,zeta+J)>40000
m=5**40000
r=2
digits=1
while digits<40000:
    q=5**min(2*digits,40000)
    r=(r-(r*r+1)*pow(2*r,-1,q))%q
    digits*=2
assert (r*r+1)%m==0 and r%5==2
d1=(pow(3,E,m)-pow(3,K+U,m))%m
d2=(pow(3,E,m)-pow(3,K,m))%m
assert d1%3125==625 and d2%5==3
Q=d1*pow(d2,-1,m)%m
line,info=(root/"sources/wave-78/lattice-basis.txt").read_text().strip().splitlines()
tag,*coords=line.split()
assert tag=="BASIS" and len(coords)==8
a0,a1,b0,b1=tuple(tuple(int(k,16) for k in coords[j:j+2]) for j in range(0,8,2))
ev=lambda x,root: (x[0]+root*x[1])%m
for a,b in ((a0,a1),(b0,b1)):
    assert (ev(a,r)-Q*ev(b,r))%m==0
    ac,bc=(a[0],-a[1]),(b[0],-b[1])
    assert (ev(ac,-r)-Q*ev(bc,-r))%m==0
det=sub(complex_mul(a0,b1),complex_mul(a1,b0))
A=norm(a0)+norm(a1)
bound=2**37966
assert norm(det)==m and A>bound and m>A*bound
assert info=="46438 46440 PASS 14700"
print("Gaussian determinant index and both split kernels PASS",A.bit_length(),(m//A).bit_length())

