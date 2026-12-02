from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

root=Path(__file__).resolve().parent

# Retain the two actual logarithms formally, so the finite ramp check is exact.
D=19**3
exps={11**i*19**j:(i,j) for i in range(4) for j in range(4) if 11**i*19**j<=D}
def vec(d):
    i,j=exps[d]
    return -i,3-j
def mul(x,y):
    a,b=x
    c,d=y
    return a*c,a*d+b*c,b*d
def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))
def scale(a,c):
    return tuple(c*x for x in a)
def sign(d):
    return (-1)**sum(exps[d])
def mu(d):
    return sign(d) if max(exps[d])<=1 else 0
def signed(d):
    return scale(vec(d),sign(d))

for h in (0,6552,11,11**2*19,11*19**2):
    direct=(0,0,0)
    compressed=(0,0,0)
    for d,e in product(exps,repeat=2):
        g=gcd(d,e)
        if h%g==0:
            direct=plus(direct,scale(mul(signed(d),signed(e)),F(g,d*e)))
    for g in exps:
        a=sum(k*mu(g//k) for k in exps if g%k==0 and h%k==0)
        row=(0,0)
        for d in exps:
            if d%g==0:
                row=plus(row,scale(vec(d),F(sign(d//g),d//g)))
        compressed=plus(compressed,scale(mul(row,row),F(a,g*g)))
    assert compressed==direct

# Address-level signed factors, including both finite-valuation and zero fibres.
for p,e in product((11,19,127),range(1,8)):
    zero=sum((-1)**j for j in range(e+1))+F((-1)**(e+1),p+1)
    assert zero/F(p,p+1)==(F(1) if e%2==0 else F(1,p))
    for k in range(e):
        finite=sum((-1)**j for j in range(k+1))
        assert finite/F(p,p+1)==(1+F(1,p) if k%2==0 else 0)
print("signed CRT ramp d,e",len(exps),"five diagonal/off-diagonal shifts; finite and zero fibres PASS")

# Verify the exported two-row lattice without reduction or GMP.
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
line,info=(root/"receipts/export-lattice.stdout").read_text().strip().splitlines()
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

# Directed inequalities, both ordinary integer and sharpened rational reading.
assert 5**17000 > 2**37965
assert 5**4100 > 2**9491 and 5**13200 > 2**30621
def margins(low,high,dmax):
    # low/high bound 2*tau when b is the leading T coefficient.
    assert low-dmax>650000 and high<750000
    outer=[high-J+240000,-J-low+dmax+80000,
           high-2*J+240000,-low+dmax+80000]
    assert max(outer)<-570000 and low-dmax-80000>570000
    return low-dmax,outer
integer=margins(696150,738411,37999)
rational=margins(696150-8200,696150+26400,16999)
assert 2*(zeta+J)-2*J-37999>650000 and E-2*J-37999>650000
assert 2*(zeta+J-4100)-2*J-16999>650000
assert min(2*zeta,2*(zeta-4100))>16999+120000
print("integer and refined rational inner margins",integer[0],rational[0],"outer worst",max(integer[1]),max(rational[1]))

# The square-gate control uses a direct real/imaginary valuation difference.
v_real=min(zeta+J+4,3*zeta+2)
v_imag=min(2+zeta+J,3*zeta)
assert v_real==3*zeta+2 and v_imag==3*zeta
val=2*v_imag-(4*zeta+J+2)
assert val==2*zeta-J-2==-78013466376302
# Same polynomial identities and a true positive at a smaller point.
for x,u,v,y,z,w in product((1,2,5),repeat=6):
    T=y+z
    D1=x*x+y*y-u*u-z*z
    D2=x*x+y*y-v*v-w*w
    f0=(w*D1-25*z*T*T,25*w*D2-z*T*T)
    for f,D in (((f0[0]+50*z*T*T,f0[1]),D1),((f0[0],f0[1]+2*z*T*T),D2)):
        assert norm(f)-norm(f0)==T*T*(100*z*w)*D
assert [706+7**2+5**2,26+27**2+5**2,106+7**2+25**2]==[780]*3
print("native square gate v5",val,"small genuine integer",780)
