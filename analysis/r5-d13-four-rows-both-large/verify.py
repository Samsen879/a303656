from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from sys import argv

src = Path(argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae")
prefix, mark, _ = src.decode().partition("\nmods = (32,13,73,53)\n")
assert mark
old = {}
exec(compile(prefix, argv[1], "exec"), old)
for name in "A B C S d e F E I G H L R V packets phi exact read products".split():
    globals()[name] = old[name]

P,Q = F[-2:]
stock = [t for t in packets if t != (919*123343105382171675857,1)]
X,Y = products(stock[:16]),sorted(products(stock[16:]))
a = exact(G,Q)*P*73*919*X[2729]*Y[56484]
b = exact(A,a)

def sha(x):
    return sha256(format(x,"x").encode()).hexdigest()

assert sha(a) == "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"

# Primitive exchange from the original middle pair to the two-row seed.
u = prod((28729,87211,1116289,15121,101917,17443,13339,757,2440513,
          12283273,10512289,27361,19441,2851,53923,68477,307,1871,363889))
v = prod((7,41,109,137,2281,3673))
assert b%u==0 and a%v==0 and gcd(u,v)==1
a0,b0 = exact(a*u,v),exact(b*v,u)
U0,ok0,bad0 = read(a0)
assert (U0%2**32,ok0,bad0)==(3790546779,(P,Q),())
assert sha(U0) == "7072ae50ccb4602ec365e92fdcd1e8c97781db2cbd2974549d0c3888eee01fb1"

# Primitive exchange from the two-row seed to the four-row point.
h = prod((37,103,109,613,1021,2053,2161,2281,3079,25309,31769,
          34511,54163,61561,78031,133723,139537,436357,796177,
          1261639,3302353))
k = 19**2*prod((229,307,409,457,6481,15121,27361,30091,53923,
                279073,302329,1600789,2440513,10512289,12283273,
                39039719,49637281))
fixed = 2*3*13*73*P*Q
assert b0%h==0 and a0%k==0 and gcd(h,k)==1 and gcd(h*k,fixed)==1
aa,bb = exact(a0*h,k),exact(b0*k,h)
assert aa*bb==A and d*e==S and L<=aa<=H and bb%13==8*e%13==3

x = exact(3*bb+2*e-13*(3*aa+2*d),26)
y = exact(-2*bb+3*e-13*(-2*aa+3*d),26)
t,z = 2*x+3*aa+2*d,2*y-2*aa+3*d
assert (3*t-2*z,2*t+3*z)==(bb,e)
U = B+2*(x*x+y*y)
norms = (x*x+y*y,(x+3*aa)**2+(y-2*aa)**2,
         (x+2*d)**2+(y+3*d)**2,(x+3*aa+2*d)**2+(y-2*aa+3*d)**2)
assert tuple(2*w for w in norms)==(U-B,U-C,U+C,U+B)
assert 26*U==169*aa*aa+bb*bb+R and B<U<=V
assert (U%64,U%3,U%2**32,U%13**4)==(27,2,2613388187,8456)
assert 10000*(25+U*U)//(25+B*B)==15604

# Compute all seven square-level rows from the original targets.
ok = []
for j,p in enumerate(F,1):
    m2 = p*p
    ds = [(U*U-pow(3,t,m2))%m2 for t in E]
    vals = tuple(int(w%p==0)+int(w==0) for w in ds)
    if vals==tuple((i&j).bit_count()%2 for i in range(1,len(E)+1)):
        ok.append(p)
assert tuple(ok)==(73,29,P,Q)
assert tuple(U%p**2 for p in ok)==(658,608,752335170862,7737603318100)
assert len(I)*len(E)==42
assert all((U*U-pow(3,t,p))%p for p in I for t in E)
assert read(aa)==(U,tuple(ok),())
assert sha(U)=="657d7d11d03c4852a08c8f7a7050a7463a98e96e147322da972a6048d383ef2d"

# Check the scope relative to the earlier actual-numerator cap.
n = 612
z = phi(n)
while (w:=gcd(z,n*fixed))!=1:
    z//=w
m = 69768
K = gcd(b,z*gcd(m//n,pow(z,m.bit_length(),m//n)))
g = gcd(u*h,v*k)
uu,vv = exact(u*h,g),exact(v*k,g)
assert uu>K and b%uu==0 and a%vv==0 and exact(a*uu,vv)==aa
print("verified",U%2**32,tuple(ok))

def gmul(c1,c2):
    x,y=c1
    z,t=c2
    return (2*(x*z-y*t),2*(x*t+y*z))
q0=(x,y)
q1=(x+3*aa,y-2*aa)
q2=(x+2*d,y+3*d)
q3=(x+3*aa+2*d,y-2*aa+3*d)
n=25+U*U
assert n==3**184756+25+sum(t*t for t in gmul(q0,q3))
assert n==3**45220+25+sum(t*t for t in gmul(q1,q2))
print("independent native two-representation replay passed")
