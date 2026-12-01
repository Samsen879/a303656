"""Re-enumerate the Pell cover and use rational, directed log intervals."""
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from sympy import sqrt_mod

code=Path("sources/1981/check.py").read_text()
pin={}
exec(code.split("def roots_mod")[0],pin)
D,N,E,S,fac=(pin[k] for k in ("D","N","E","S","factors"))
r=isqrt(D)

def convergents(z,m):
    # Maintain the numerator as well as the denominator. The sign of the
    # irrational tail selects the exact floor for negative denominators.
    p,q=-z,m
    h0,h1,k0,k1=0,1,1,0
    sign=1
    while True:
        digit=(p+r)//q
        if q<0 and (p+r)%q==0:
            digit-=1
        new=digit*q-p
        q=(D-new*new)//q
        p=new
        h0,h1=h1,digit*h1+h0
        k0,k1=k1,digit*k1+k0
        sign=-sign
        yield h1,k1,sign*q

u,v=next((x,y) for x,y,error in convergents(0,1) if error==1)
assert u*u-D*v*v==1 and u.bit_length()==41079

@cache
def prime_roots(power):
    return tuple(int(x) for x in sqrt_mod(D,power,all_roots=True))

count=0
reps=set()
for powers in product(*(range(e//2+1) for _,e in fac)):
    g=prod(p**i for (p,_),i in zip(fac,powers))
    m=N//(g*g)
    prime_powers=[p**(e-2*i) for (p,e),i in zip(fac,powers) if e>2*i]
    weights=[m//q*pow(m//q,-1,q) for q in prime_powers]
    limit=isqrt(m*(2*u+1))
    for residues in product(*(prime_roots(q) for q in prime_powers)):
        z=sum(w*a for w,a in zip(weights,residues))%m
        assert (z*z-D)%m==0
        count+=1
        for h,y,error in convergents(z,m):
            if y>limit:
                break
            if error==1:
                x=m*h+z*y
                assert x*x-D*y*y==m and gcd(x,y)==1
                if x>0:
                    reps.add((g,x,y))
assert (count,len(reps))==(432,216)
signature=sha256("".join(f"{g:x}:{x:x}:{y:x}\n" for g,x,y in sorted(reps)).encode()).hexdigest()
assert signature=="a5973bf2e8ee833c8e17d41fe1e87232e6ce2770220319590d283317e719f79c"

# Intervals carry scaled integers throughout. For 0 <= t <= 1/3,
# ln((1+t)/(1-t)) is twice the positive atanh series.
W=10**535
def ceil(n,d):
    return -(-n//d)

def atanh2(num,den):
    lo,hi=W*num//den,ceil(W*num,den)
    if not hi:
        return 0,0
    tl,th=lo*lo//W,ceil(hi*hi,W)
    assert th<W//8
    a,b,i=0,0,1
    while hi>2:
        a+=2*lo//i
        b+=ceil(2*hi,i)
        lo,hi=lo*tl//W,ceil(hi*th,W)
        i+=2
    return a,b+5

ln2=atanh2(1,3)
def log_rat(n,d):
    bit=n.bit_length()-d.bit_length()
    assert bit>=0
    if n<d<<bit:
        bit-=1
    d<<=bit
    a,b=atanh2(n-d,n+d)
    return a+bit*ln2[0],b+bit*ln2[1]

def ln(n):
    return log_rat(n,1)

def surd_log(x,y,d):
    root=isqrt(d*W*W)
    lo=log_rat(x*W+y*root,W)[0]
    hi=log_rat(x*W+y*(root+1),W)[1]
    return lo,hi

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def sub(a,b):
    return a[0]-b[1],a[1]-b[0]

def times(n,a):
    return n*a[0],n*a[1]

l0,l1=1,0
for _ in range(10):
    l0,l1=19*l0+60*l1,6*l0+19*l1
assert l0>2**50 and N<2**96 and E>40
ll=surd_log(l0,l1,10)
le=surd_log(u,v,D)
base=add(add(times(E,ll),ln(16*D)),(-10**135,10**135))
q=10**240
def project(a):
    assert a[0]>0 and le[0]>0
    return q*a[0]//le[1],ceil(q*a[1],le[0])

def staircase(n,m,a,b):
    qa,a=divmod(a,m)
    qb,b=divmod(b,m)
    base=qa*n*(n-1)//2+qb*n
    if not a or not n:
        return base
    h=(a*(n-1)+b)//m
    if not h:
        return base
    return base+n*h-staircase(h,a,m,m-b+a-1)

for n,m,a,b in product((0,1,7,13),range(1,9),range(-4,5),range(-5,6)):
    assert staircase(n,m,a,b)==sum((a*i+b)//m for i in range(n))
s0,s1=project(times(S,ll))
total=0
n=10**100+1
for g,x,y in sorted(reps):
    beta=surd_log(x,y,D)
    for shift in (beta,sub(ln(N//(g*g)),beta)):
        b0,b1=project(sub(base,add(ln(g),shift)))
        crossings=staircase(n,q,s1,b1)-staircase(n,q,s0,b0-1)
        assert crossings==0,(g,x,y,crossings)
        total+=1
assert total==432
print("independent Pell reps",len(reps),signature,"modular roots",count)
print("directed integer logs and staircase counts",total,"orientations, zero through 10^100")
