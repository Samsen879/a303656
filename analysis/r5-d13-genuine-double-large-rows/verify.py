from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv

src = Path(argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae")
prefix, mark, _ = src.decode().partition("\nmods = (32,13,73,53)\n")
assert mark
old = {}
exec(compile(prefix,argv[1],"exec"),old)
for name in "A B C S d e F E I G H L R V packets phi exact read products".split():
    globals()[name] = old[name]

P,Q = F[-2:]
stock = [t for t in packets if t!=(919*123343105382171675857,1)]
X,Y = products(stock[:16]),sorted(products(stock[16:]))
a = exact(G,Q)*P*73*919*X[2729]*Y[56484]
b = exact(A,a)

def sha(x):
    return sha256(format(x,"x").encode()).hexdigest()

assert sha(a)=="1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"
up = (28729,87211,1116289,15121,101917,17443,13339,757,2440513,
      12283273,10512289,27361,19441,2851,53923,68477,307,1871,363889)
down = (7,41,109,137,2281,3673)
assert all(all(p%r for r in range(2,isqrt(p)+1)) for p in up+down)
u,v = prod(up),prod(down)
assert v==35906673730123

m = 69768
fixed = 2*3*13*73*P*Q
def order_part(n):
    z = phi(n)
    while (h:=gcd(z,n*fixed))!=1:
        z//=h
    return z*gcd(m//n,pow(z,m.bit_length(),m//n))

K = gcd(b,order_part(612))
assert u<K and b%u==0 and a%v==0 and gcd(u,v)==1
assert gcd(u*v,fixed)==1 and u%647
assert u%17443==0 and pow(3,17442,17443)==1
assert all(pow(3,17442//p,17443)!=1 for p in (2,3,17,19))
assert gcd(b,order_part(17442))>K

aa,bb = exact(a*u,v),exact(b*v,u)
assert aa*bb==A and d*e==S and L<=aa<=H and bb%13==8*e%13==3
x = exact(3*bb+2*e-13*(3*aa+2*d),26)
y = exact(-2*bb+3*e-13*(-2*aa+3*d),26)
t,z = 2*x+3*aa+2*d,2*y-2*aa+3*d
assert (3*t-2*z,2*t+3*z)==(bb,e)
U = B+2*(x*x+y*y)
norms = (x*x+y*y,(x+3*aa)**2+(y-2*aa)**2,
         (x+2*d)**2+(y+3*d)**2,
         (x+3*aa+2*d)**2+(y-2*aa+3*d)**2)
assert tuple(2*w for w in norms)==(U-B,U-C,U+C,U+B)
assert (U%64,U%3)==(27,2) and B<U<=V
assert 26*U==169*aa*aa+bb*bb+R

rows = []
for j,p in enumerate(F,1):
    m2 = p*p
    ds = [(U*U-pow(3,t,m2))%m2 for t in E]
    vals = tuple(int(w%p==0)+int(w==0) for w in ds)
    if vals==tuple((i&j).bit_count()%2 for i in range(1,len(E)+1)):
        rows.append(p)
assert rows==[P,Q]
assert all((U*U-pow(3,t,p))%p for p in I for t in E)
assert read(aa)==(U,(P,Q),())
assert (U%2**32,U%13**4)==(3790546779,3774)
assert (U%P**2,U%Q**2)==(800520060416,2576985065238)
assert 10000*(25+U*U)//(25+B*B)==16969
assert sha(U)=="7072ae50ccb4602ec365e92fdcd1e8c97781db2cbd2974549d0c3888eee01fb1"

# Exhaust the denominator choices for this literal numerator.
roots = {P:(445424,510929,305889,650464),
         Q:(65227,5236306,2631673,2669860)}
heads = [r for r in range(1,32,2)
         if (169*pow(a*pow(r,-1,128),2,128)+pow(b*r,2,128)+R)%128
             ==26*27%128]
assert (a&-a)==8 and (b&-b)==2
assert (169*a*a+b*b+R)%3==26*2%3
menus = {}
for p in (P,Q):
    assert A%p==0 and A%(p*p) and len(set(roots[p]))==4
    assert all(h*h%p==(s-R)%p for h,s in zip(roots[p],(-26,-26,26,26)))
    menus[p] = [h*pow(b,-1,p)%p if a%p==0
                else 13*a*pow(h,-1,p)%p for h in roots[p]]
word = {13:[8*e*pow(b,-1,13)%13],32:heads}|menus
M = prod(word)
lo,hi = -(-a*u//H),a*u//L
cand = set()
for zs in product(*word.values()):
    r = sum(z*(M//p)*pow(M//p,-1,p) for p,z in zip(word,zs))%M
    z = r*u%M
    cand.update(range(z+M*(-(-(lo-z)//M)),hi+1,M))
assert sorted(cand)==[35906673730123,77680800871259]
assert [gcd(a,w) for w in sorted(cand)]==[v,1]
print("integral double P,Q point and its unique denominator verified")

# Independently build the two actual sum-of-two-squares coordinates.
def make(c1,c2):
    x,y=c1
    u,v=c2
    return (2*(x*u-y*v),2*(x*v+y*u))
C0=(x,y)
C1=(x+3*aa,y-2*aa)
C2=(x+2*d,y+3*d)
C3=(x+3*aa+2*d,y-2*aa+3*d)
N=25+U*U
for k,coords in ((184756,make(C0,C3)),(45220,make(C1,C2))):
    assert N==3**k+5**2+sum(z*z for z in coords)
assert len(E)==len(F)==7 and len(I)*len(E)==42
print("both original integer representations verified")
