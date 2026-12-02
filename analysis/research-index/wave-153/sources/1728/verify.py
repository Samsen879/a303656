from math import gcd, isqrt
from hashlib import sha256

c = 2370
ks = [6*3**i*5**j*79**l
      for i in range(2) for j in range(3) for l in range(3)]
assert len(set(ks)) == 18 and all(c*c%(2*k)==0 for k in ks)

def chart(a,b,k,u,v):
    return k//2*(u*u+v*v)-a*u-b*v-c*c//(2*k)

def count(a,b,k,p):
    n = 0
    for u in range(p):
        for v in range(p):
            if (u or v) and chart(a,b,k,u,v)%p==0:
                assert (k*u-a)%p or (k*v-b)%p
                n += 1
    return n

def expected(p,k):
    if p==2:
        return 2
    if k%p==0:
        return p if k%(p*p)==0 else p-1
    return p-(1 if p%4==1 else -1)-1

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not r and gcd(C,c)==1 and C%120==89
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
N = C-c*c
r = pow(2,(N-1)//4,N)
assert r*r%N==N-1
h,a = N,r
while a*a>N:
    h,a = a,h%a
b = isqrt(N-a*a)
assert a*a+b*b+c*c==C

P,A,B,X,Y = 53069182409,1030,230353,1072,230365
assert all(P%d for d in range(2,isqrt(P)+1))
assert P==A*A+B*B+c*c==X*X+Y*Y and P%120==89 and gcd(P,c)==1
assert gcd(A-X,B-Y)==6 and chart(A,B,6,-7,-2)==0

for k in ks:
    for p in (2,3,5,79):
        assert count(a,b,k,p)==count(A,B,k,p)==expected(p,k)

pairs = [(s*x,t*y) for x,y in ((X,Y),(Y,X))
         for s in (-1,1) for t in (-1,1)]
assert [gcd(A-x,B-y) for x,y in pairs
        if (A-x)%6==(B-y)%6==0]==[6]

N = 2**2+55**2+c*c
assert N==5619929 and N%49==21 and N%120==89 and gcd(N,c)==1
squares = {x*x%49 for x in range(49)}
assert all((N-r)%49 not in squares for r in squares)
assert all(gcd(k,7)==1 for k in ks)
print("18 common local baselines; only k=6 globally in the prime control")
