from hashlib import sha256
from math import gcd, isqrt, prod

def norm(z):
    return z[0]**2 + z[1]**2

def mul(z,w,m):
    a,b = z
    c,d = w
    return (a*c-b*d)%m, (a*d+b*c)%m

def power(z,e,m):
    w = (1,0)
    while e:
        if e&1:
            w = mul(w,z,m)
        z = mul(z,z,m)
        e //= 2
    return w

def label(z,p):
    m = p*p
    rho = mul(mul(z,z,m),(pow(norm(z),-1,m),0),m)
    a,b = power(rho,p+(1 if p%4==3 else -1),m)
    assert a==1 and b%p==0
    return b//p

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not r and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
c = 2370
N = C-c*c
x,y = N,pow(2,(N-1)//4,N)
assert y*y%N==N-1
while y*y>N:
    x,y = y,x%y
z = y,isqrt(N-y*y)
assert norm(z)==N
M = c*c//2
V = tuple(w%M for w in z)
assert V==(2311637,219980) and gcd(C,M)==1
assert [label(V,p) for p in (3,5,79)]==[1,4,27]
assert C%79==48 and pow(C,39,79)==78

R = 5**200+3**113-7986363
assert norm((3**270,5**135))-R==441*39929*C
assert gcd(C,R)==1

cert = {
    1229644324727718210206653169:(23281766748607,7336387),
    23281766748607:(62491657,),
    125446565594986610626469:(2275929906479,),
    2275929906479:(177493,719),
}
def prove_prime(n):
    if n<10**8:
        assert n>1 and all(n%d for d in range(2,isqrt(n)+1))
        return
    qs = cert[n]
    f = prod(qs)
    assert (n-1)%f==0 and f*f>n and pow(2,n-1,n)==1
    for q in qs:
        prove_prime(q)
        assert gcd(pow(2,(n-1)//q,n)-1,n)==1

for n,a,b,x,y,k,ls in [
    (1229644324727718210206653169,-35066284729213,132217130,
     -35066284729255,120564512,6,[0,4,37]),
    (125446565594986610626469,354184366487,11453780,
     354184366415,-13497838,18,[1,3,50]),
]:
    prove_prime(n)
    assert n==a*a+b*b+c*c==x*x+y*y
    assert (a%M,b%M)==V and n%M==C%M
    assert gcd(a-x,b-y)==k and k%6==0
    assert [label((x,y),p) for p in (3,5,79)]==ls
    print("matched prime",n,"unique normalized k",k,"labels",ls)

print("Literal targets (1,4,27); dominant Gaussian norm coprime to C.")
