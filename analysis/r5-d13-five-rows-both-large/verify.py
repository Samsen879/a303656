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
exec(compile(prefix,argv[1],"exec"),old)
for name in "A B C S d e F E I G H L R V packets phi exact read products".split():
    globals()[name] = old[name]

P,Q = F[-2:]
fixed = 2*3*13*73*P*Q
stock = [t for t in packets if t!=(919*123343105382171675857,1)]
X,Y = products(stock[:16]),sorted(products(stock[16:]))
a = exact(G,Q)*P*73*919*X[2729]*Y[56484]
b = exact(A,a)

def sha(x):
    return sha256(format(x,"x").encode()).hexdigest()

assert sha(a)=="1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"

def exchange(aa,bb,u,v):
    assert bb%u==0 and aa%v==0 and gcd(u,v)==1 and gcd(u*v,fixed)==1
    return exact(aa*u,v),exact(bb*v,u)

# Original middle pair to the two-row seed.
u = prod((28729,87211,1116289,15121,101917,17443,13339,757,2440513,
          12283273,10512289,27361,19441,2851,53923,68477,307,1871,363889))
v = prod((7,41,109,137,2281,3673))
a2,b2 = exchange(a,b,u,v)
U2,ok,bad = read(a2)
assert (U2%2**32,ok,bad)==(3790546779,(P,Q),())

# Two-row seed to the four-row seed.
h = prod((37,103,109,613,1021,2053,2161,2281,3079,25309,31769,
          34511,54163,61561,78031,133723,139537,436357,796177,
          1261639,3302353))
k = 19**2*prod((229,307,409,457,6481,15121,27361,30091,53923,
                279073,302329,1600789,2440513,10512289,12283273,
                39039719,49637281))
a4,b4 = exchange(a2,b2,h,k)
U4,ok,bad = read(a4)
assert (U4%2**32,ok,bad)==(2613388187,(73,29,P,Q),())
assert sha(U4)=="657d7d11d03c4852a08c8f7a7050a7463a98e96e147322da972a6048d383ef2d"

m = 69768
def order_part(n):
    z = phi(n)
    while (t:=gcd(z,n*fixed))!=1:
        z//=t
    return z*gcd(m//n,pow(z,m.bit_length(),m//n))

# Four-row seed to the five-row point.
up = prod((761,129159847,595081,16569793,49637281,2440513,530713,
           409,1597,15121,7,738721,10512289,229,3877,19**2,6481,
           1600789,53923))
down = prod((1871,1116289,3079,433,7753,248749,5,2281,2851,2697697,
             13339,25309,919,12853,1021,34511,1261639,68477,19927,
             6790753,436357,757,103,28729))
# Withdraw the indicated prime from a cofactor when it has a separate
# prime-level transfer choice.
for na,nb,strip in ((51,72,12853),(3672,2584,26423713),(153,342,1)):
    up *= gcd(b4,order_part(nb))
    down *= exact(gcd(a4,order_part(na)),strip)

aa,bb = exchange(a4,b4,up,down)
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
assert (U%64,U%3,U%2**32,U%13**4)==(27,2,2725315867,24474)
assert 10000*(25+U*U)//(25+B*B)==13487

rows = []
for j,p in enumerate(F,1):
    mm = p*p
    ds = [(U*U-pow(3,t,mm))%mm for t in E]
    vals = tuple(int(z%p==0)+int(z==0) for z in ds)
    if vals==tuple((i&j).bit_count()%2 for i in range(1,len(E)+1)):
        rows.append(p)
assert tuple(rows)==(73,29,53,P,Q)
assert tuple(U%p**2 for p in rows)==(1753,318,54,283722200864,1181849545559)
assert len(I)*len(E)==42
assert all((U*U-pow(3,t,p))%p for p in I for t in E)
assert read(aa)==(U,tuple(rows),())
assert sha(U)=="87b3e1e5124b5c9d96c67614c0e8258a73e5eab67c8d27956537396773173ed0"

K = gcd(b,order_part(612))
g = gcd(u*h*up,v*k*down)
un,vn = exact(u*h*up,g),exact(v*k*down,g)
assert un>K and b%un==0 and a%vn==0 and exact(a*un,vn)==aa
assert (un.bit_length(),K.bit_length())==(2486,305)
print("verified",U%2**32,tuple(rows))

def mul(a,b):
    x,y=a
    u,v=b
    return 2*(x*u-y*v),2*(x*v+y*u)
q0,q1,q2,q3=(x,y),(x+3*aa,y-2*aa),(x+2*d,y+3*d),(x+3*aa+2*d,y-2*aa+3*d)
n=25+U*U
assert n==25+3**184756+sum(z*z for z in mul(q0,q3))
assert n==25+3**45220+sum(z*z for z in mul(q1,q2))
print("independently reconstructed both literal representations")
