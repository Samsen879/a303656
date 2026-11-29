from itertools import product
from math import gcd, isqrt
from random import Random
Z=(0,0)
def mul(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def conj(x): return x[0],-x[1]
def norm(x): return sum(t*t for t in x)
def div(x,y):
    d=norm(y)
    z=mul(x,conj(y))
    assert all(t%d==0 for t in z)
    return tuple(t//d for t in z)
def gg(x,y):
    while y!=Z:
        n=norm(y)
        z=mul(x,conj(y))
        t=tuple((2*j+n)//(2*n) for j in z)
        v=mul(y,t)
        x,y=y,tuple(a-b for a,b in zip(x,v))
    return x
def orient_gcd(a,b):
    d=gg(a,b)
    return mul(d,gg(div(a,d),conj(div(b,d))))
def tau(m,x):
    assert x!=Z and norm(x)%m==0
    return gcd(m,*x,norm(x)//m)
def compose(m,rows):
    assert m>0 and rows and all(x!=Z and norm(x)%m==0 for x in rows)
    h=(m,0)
    for x in rows: h=gg(h,x)
    D=norm(h);g=gcd(m,D);q=m//g;mu=D//g
    assert norm(gg((q,0),div((m,0),h)))==q*q
    B=(1,0)
    for x in rows:
        w=div(x,h)
        beta=div((q,0),gg((q,0),w))
        assert norm(beta)==q//tau(q,w)
        d=orient_gcd(B,beta)
        assert norm(d)==gcd(norm(B),norm(beta))
        B=mul(div(B,d),beta)
    assert norm(B)==q
    delta=mul(h,B)
    assert norm(delta)==m*mu and tau(m,delta)==mu
    y=div((m,0),delta)
    assert norm(y)==m//mu
    return h,delta,y,mu
def brute_is_norm(n):
    return any(isqrt(n-a*a)**2==n-a*a for a in range(isqrt(n)+1))

for m,R,want in [(125,[(15,20),(15,-20)],1),(1875,[(30,165),(30,-165)],3)]:
    h,d,y,mu=compose(m,R)
    assert norm(h)%m!=0 and mu==want
    print(m,norm(h),mu,d,y)
try:
    compose(33,[(1,4),(4,0)])
except AssertionError:
    pass
else:
    raise AssertionError("invalid norm inputs accepted")
rng=Random(303656)
for _ in range(160):
    m=rng.randint(2,90)
    pts=[x for x in product(range(-10,11),repeat=2) if x!=Z and norm(x)%m==0]+[(m,0)]
    R=rng.choices(pts,k=rng.randint(1,5))
    h,d,y,mu=compose(m,R)
    assert brute_is_norm(m)==brute_is_norm(mu)
    # Literal Gaussian multiples of the joint raw gcd, including one attaining the minimum.
    rr=isqrt(m*mu//norm(h))+1
    b=set(tau(m,z) for j in product(range(-rr,rr+1),repeat=2)
          if j!=Z for z in (mul(h,j),) if norm(z)%m==0)
    assert min(b)==mu
    assert all(u%mu==0 and (m//mu)%(u//mu)==0 and brute_is_norm(u//mu) for u in b)
print("160 independent small blocks and literal ideal minima replayed")

