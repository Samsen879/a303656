from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X,Z,J,B = 2067819897,203349,432,220
D,s = J//4,8
p,p0 = 67783,67759
small = (23,31,43)

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

def count(x,M,l,r):
    return (r-x)//M-(l-x)//M

def crt(x,M,b,e):
    return x+M*((b-x)*pow(M,-1,e)%e)

def sumq(xs):
    a=list(xs)
    while len(a)>1:
        a=[a[i]+a[i+1] for i in range(0,len(a)-1,2)]+(
           a[-1:] if len(a)%2 else [])
    return a[0] if a else F(0)

assert all(prime(j) and j%4==3 for j in small+(p,p0))
assert all(j%12==7 for j in (31,43,p,p0))
N=count(B,J,X,2*X)
isp=bytearray(b"\1")*(Z+1)
isp[:2]=b"\0\0"
for j in range(2,isqrt(Z)+1):
    if isp[j]:
        isp[j*j:Z+1:j]=b"\0"* ((Z-j*j)//j+1)

for A,B0,t in ((3,5,3**7+5**3),(7,13,7**5+13**4)):
    h=(t-s)//4
    assert h%23==1 and (B-s)%16==(B-t)%16==4
    good=[j for j in range(7,Z+1,4) if isp[j] and gcd(j,J*h)==1]
    assert set(small+(p,p0))<=set(good)

    def enum(i,d,w):
        yield d,w
        for k in range(i,len(good)):
            j=good[k]
            if j*d>Z:
                break
            yield from enum(k+1,j*d,w*F(2,j-2))
    G=list(enum(0,1,F(1)))
    V=sumq(w for _,w in G)

    for z,Q in ((p,23),(p0,23),(p,713)):
        f=prod(small)
        m,a=z*f,f//Q
        assert X<m and 100*m<=101*X and z*z>2*X
        v0=((B-s)//4)*pow(z*a,-1,D)%D
        vv=[v for v in range((X-s)//(4*z*a)+1,(2*X-s)//(4*z*a)+1)
            if v%D==v0 and gcd(v,Q)==1]
        hits=[s+4*z*a*v for v in vv if (z*a*v-h)%Q==0]
        root=crt(crt(B,J,s,z*a),J*z*a,t,Q)
        assert len(hits)==count(root,J*m,X,2*X)
        assert hits==([3975608524] if (z,Q)==(p,23) else [])
        if hits:
            n=hits[0]
            assert (n-s)%z==0 and (n-s)%(z*z)!=0
            assert count(root,J*m,n-1,n)==1
            assert count(root,J*m,n,2*X)==0

        ps=small+(z,)
        ds=[prod(j for j,b in zip(ps,row) if b)
            for row in product((0,1),repeat=4)]
        support=[(d,e) for d in ds for e in ds
                 if max(d,e)<=Z and lcm(d,e)==m]
        assert sorted(support)==[(f,z),(z,f)]
        def lam(d):
            return prod(F(-j,j-2) for j in ps if d%j==0)*sumq(
                w for e,w in G if e<=Z//d and gcd(e,d)==1)/V

        W=2*lam(z)*lam(f)
        assert W>0
        phi=prod(j-1 for j in small if Q%j==0)
        grid=F(len(vv),phi)-F(N,m)
        print(A,B0,z,Q,vv,hits,W*10**9//1,
              grid*10**9//1,(W*(len(hits)-F(N,m)))*10**9//1)

