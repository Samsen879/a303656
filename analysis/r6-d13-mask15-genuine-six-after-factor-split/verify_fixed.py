from hashlib import sha256
from math import gcd, prod
from pathlib import Path

path = Path(__file__).with_name("stock13.py")
src = path.read_bytes()
assert sha256(src).hexdigest() == (
    "55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae"
)
prefix, marker, _ = src.decode().partition("\nmods = (32,13,73,53)\n")
assert marker
old = {}
exec(compile(prefix, str(path), "exec"), old)
for name in "A B C S d e F E I G H L R V packets phi exact read products".split():
    globals()[name] = old[name]

def digest(n):
    return sha256(format(n, "x").encode()).hexdigest()

P, Q = F[-2:]
m = 69768
fixed = 2*3*13*73*P*Q
assert A == 3**22610*(3**m - 1)//2

def support(n):
    z = phi(n)
    while (c := gcd(z, n*fixed)) != 1:
        z //= c
    return z*gcd(m//n, pow(z, m.bit_length(), m//n))

def move(a, u, v):
    assert gcd(u, v) == 1 and gcd(u*v, fixed) == 1
    assert exact(A, a) % u == a % v == 0
    return exact(a*u, v)

stock = [t for t in packets if t != (919*123343105382171675857, 1)]
X, Y = products(stock[:16]), sorted(products(stock[16:]))
a = exact(G, Q)*P*73*919*X[2729]*Y[56484]
b = exact(A, a)
assert digest(a) == "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"

u = prod((28729,87211,1116289,15121,101917,17443,13339,757,2440513,
          12283273,10512289,27361,19441,2851,53923,68477,307,1871,363889))
v = prod((7,41,109,137,2281,3673))
a2 = move(a, u, v)
assert read(a2)[0] % 2**32 == 3790546779
h = 1579601892375203479100800587327457011634184416448079573551032360515287765282051048875291
k = 1702255099960982737276515926148499627302896695098959598091363257206883167462141398654709
a4 = move(a2, h, k)
b4 = exact(A, a4)
assert read(a4)[0] % 2**32 == 2613388187

pool = list(map(int, """
5 7 19 37 41 103 109 137 229 307 409 433 457 613 647 757 761
919 1021 1597 1871 2053 2161 2281 2851 3079 3673 3877 6481 7753 8209
12853 13339 15121 17443 19441 19927 25309 27361 28729 30091 31769
34511 53923 54163 61561 68477 78031 87211 101917 119701 133723 139537
248749 279073 302329 363889 379849 436357 530713 595081 738721 796177
1116289 1261639 1600789 2440513 2697697 3302353 6790753 10512289 11240401
12283273 16569793 26423713 39039719 49637281 122985481 129159847
""".split()))

def block(x, n):
    z = gcd(x, support(n))
    for p in pool:
        while z % p == 0:
            z //= p
    return z

u5 = prod((761,129159847,595081,16569793,49637281,2440513,530713,409,1597,
           15121,7,738721,10512289,229,3877,19**2,6481,1600789,53923))
v5 = prod((1871,1116289,3079,433,7753,248749,5,2281,2851,2697697,13339,
           25309,919,12853,1021,34511,1261639,68477,19927,6790753,436357,
           757,103,28729))
for j, n in ((51,72),(3672,2584),(153,342)):
    u5 *= block(b4, n)
    v5 *= block(a4, j)
a0 = move(a4, u5, v5)
b0 = exact(A, a0)
U0, rows0, bad0 = read(a0)
assert (U0 % 2**32, rows0, bad0) == (2725315867, (73,29,53,P,Q), ())
assert digest(U0) == "87b3e1e5124b5c9d96c67614c0e8258a73e5eab67c8d27956537396773173ed0"

u6 = prod((30091,103,2851,12853,27361,137,68477,34511,919,1871,1021,
           2281,436357,5,39039719,1116289,433,2697697))
v6 = prod((109,139537,10512289,761,738721,379849,19441,17443,530713,2440513,
           8209,53923,19,129159847,2053,122985481,1600789,6481,61561,363889))
for j, n in ((342,153),(459,1026),(171,408),(3876,3672)):
    cu, cv = block(b0, n), block(a0, j)
    assert min(cu, cv) > 1
    u6 *= cu
    v6 *= cv

a6 = move(a0, u6, v6)
b6 = exact(A, a6)
assert a6*b6 == A and d*e == S and L <= a6 <= H
assert b6 % 13 == 8*e % 13 == 3
x = exact(3*b6 + 2*e - 13*(3*a6 + 2*d), 26)
y = exact(-2*b6 + 3*e - 13*(-2*a6 + 3*d), 26)
t, w = 2*x + 3*a6 + 2*d, 2*y - 2*a6 + 3*d
assert (3*t - 2*w, 2*t + 3*w) == (b6, e)

U = B + 2*(x*x + y*y)
z = ((x,y), (x+3*a6,y-2*a6), (x+2*d,y+3*d),
     (x+3*a6+2*d,y-2*a6+3*d))
assert [2*(r*r+s*s) for r,s in z] == [U-B,U-C,U+C,U+B]

def gaussian_product(i, j):
    r, s = z[i]
    t, w = z[j]
    return 2*(r*t-s*w), 2*(r*w+s*t)

pairs = [gaussian_product(0,3), gaussian_product(1,2)]
assert [r*r+s*s for r,s in pairs] == [U*U-B*B, U*U-C*C]
assert 26*U == 169*a6*a6+b6*b6+R and B < U <= V
assert 10000*(25+U*U)//(25+B*B) == 15478
assert (U%64,U%3,U%13**4,U%2**32) == (27,2,20243,1903393371)

residues = [U%(p*p) for p in F]
assert residues == [3870,1041643,30,30031238,1326,258291818239,9353409847373]
rows = []
for j, p in enumerate(F, 1):
    ds = [(U*U-pow(3, k0, p*p)) % (p*p) for k0 in E]
    vals = tuple(int(r%p == 0) + int(r == 0) for r in ds)
    if vals == tuple((i&j).bit_count()%2 for i in range(1, 8)):
        rows.append(p)
    if p == 5501:
        assert vals == (0,)*7
assert tuple(rows) == (73,1181,29,53,P,Q)
assert all((U*U-pow(3,k0,p)) % p for p in I for k0 in E)
assert read(a6) == (U,tuple(rows),())

nu, de = u*h*u5*u6, v*k*v5*v6
g = gcd(nu, de)
nu, de = nu//g, de//g
cap = gcd(b, support(612))
assert b%nu == a%de == 0 and exact(a*nu,de) == a6
assert nu > cap and (nu.bit_length(),cap.bit_length()) == (2904,305)
assert digest(U) == "57e1dc1f866d2a451973812164f9598c68039918127c76c7d09f9aeb04d6013b"
print(U % 2**32, tuple(rows), residues)
