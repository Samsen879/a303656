from hashlib import sha256
from math import gcd, isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell,W = (f[k] for k in ("E","S","BASE","pell","W"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")

def raw(t,m):
    return W(pell(E+S*t,m)[1])%m

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def crt(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n),m*n

def roots(z,normalized=True):
    T = 50*z*z+9
    out = []
    for D in range(T//11+1,T//2+1):
        v = 11*D*D-T*D-1
        J = isqrt(v)
        if J*J==v and (not normalized or (D%5==2 and J%5==0)):
            assert 198*D-9*T>60*J
            out.append((D,J))
    return out

def direct(z):
    n = W(z)
    return [(a,isqrt(n-a*a)) for a in range(1,isqrt(n)+1,2)
            if isqrt(n-a*a)**2==n-a*a]

assert roots(4,False)==[(89,123),(122,255),(194,507)]
assert roots(4)==[(122,255)] and direct(4)==[(159,30)]
assert roots(22)==[(2522,2985),(5777,15075)]
assert direct(22)==[(2025,4398),(4377,2070)]
assert roots(8)==direct(8)==[]
assert 199*122-60*255-9*(50*4*4+9)==1697

p,T = 6829,683
assert prime(T) and pell(S,p)!=(1,0) and pell(S*T,p)==(1,0)
assert pell(S*T,p*p)==(1,5504*p)
assert (raw(648+T,p*p)-raw(648,p*p))//p%p==5508

a,m = 0,1
for q,T,b,e,u in (
    (6829,683,23306531460,3,772),
    (7793,433,197,1,6585),
    (9421,673,22,1,8742),
):
    assert prime(q) and q%4==1
    mod = q**(e+1)
    assert raw(b,mod)==u*q**e and 0<u<q
    assert pell(S*T*q**e,mod)==(1,0)
    a,m = crt(a,m,b,T*q**e)
assert (a,m)==(3296195876931712757232533829,
                4653681776289980415107051899)
for q,e,u in ((6829,3,772),(7793,1,6585),(9421,1,8742)):
    assert raw(a,q**(e+1))==u*q**e
    assert pell(S*m,q**(e+1))==(1,0)

p,T = 1439,719
assert prime(p) and p%4==3
for b,e,u in ((205,1,276),(1010400,2,757)):
    t,_ = crt(a,m,b,T*p**e)
    assert raw(t,p**(e+1))==u*p**e
    assert pell(S*T*p**e,p**(e+1))==(1,0)
    print("native graft",t,"v1439",e)
print("native class",a,m,"split valuations",(3,1,1))