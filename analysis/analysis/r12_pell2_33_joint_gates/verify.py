from math import gcd, isqrt, lcm
from runpy import run_path

s = run_path("verify_nine.py")
D,d = 2396217167350200,2662463519278
K,H = 91826586756062007552,164752620771587045080
J,C = 1401055429831988967,3185410520614835199
mods = ((0,3),(43,27473),(106,108811),(8,35297),(24,10063))
assert all(J%m==a for a,m in mods)
assert C==lcm(*(m for _,m in mods))
n,T = K+H*J,H*C
for a,m in ((23,28441),(119,703891)):
    n += T*a
    T *= m

old = {(c,e):p for c,e,p,*_ in s["ROWS"]}
good = {(1,32):(2467,978),(2,9):(163,133),(2,73):(4259,4017),
        (2,13):(331,183),(2,41):(467,26),(2,53):(751,488),
        (2,81):(347,267)}
extra = {(1,34):(103,63),(1,37):(239,226),(2,37):(1187,649)}
assert all(old[row]==p for row,(p,_) in good.items())
bad = set(old)-set(good)
assert len(good)==7 and len(bad)==17 and set(extra)<=bad

N = 30*lcm(84,81,*(p*p for p in (3,7,11,19,23,31)),
           *old.values(),*(p*p for p,_ in (good|extra).values()))

def mul(x,y,D,q):
    a,b=x
    c,f=y
    return (a*c+D*b*f)%q,(a*f+b*c)%q

def pw(g,k,D,q):
    r=(1,0)
    while k:
        if k&1:
            r=mul(r,g,D,q)
        g=mul(g,g,D,q)
        k//=2
    return r

# Reconstruct the same integral Pell unit modulo N.
a0=isqrt(d)
m,q,a=0,1,a0
x0,x,y0,y=0,1,1,0
for j in range(150878):
    x0,x,y0,y=x,(a*x+x0)%N,y,(a*y+y0)%N
    m=q*a-m
    q,r=divmod(d-m*m,q)
    assert not r and q>0
    a=(a0+m)//q
    assert ((m,q)==(a0,1))==(j==150877)
x,y=pw((x,y),3,d,N)
assert y%30==0 and D==900*d
g=x,y//30

def raw(z,q,c,e):
    y,w=z
    Z=2*y*w%q
    return (c*(500*Z**4+180*Z*Z)+e)%q

def orbit(k,h,q):
    start,step=pw(g,k,D,q),pw(g,h,D,q)
    z=start
    while True:
        yield z
        z=mul(z,step,D,q)
        if z==start:
            return

def val(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

assert 500*8**4%64==180*8**2%64==0
assert pw(g,n,D,84)[1]==0 and pw(g,T,D,84)==(1,0)
for c,e in bad:
    p=old[c,e]
    assert all(raw(z,p,c,e)!=0 for z in orbit(K,H,p))

for (c,e),(p,r) in (good|extra).items():
    assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
    q=p*p
    assert gcd(4*D,p)==1 and pw(g,4*T,D,q)==(1,0)
    assert all(raw(pw(g,n+k*T,D,q),q,c,e)==p*r for k in range(4))

static=[(c,e) for c,e in s["forms"] if (c,e) not in old]
assert len(static)==23
for c,e in static:
    a=val(e,2)
    if a+2<=6 and e//2**a%4==3:
        continue
    p=next(p for p in (3,7,11,19,23,31)
           if val(e,p)%2 and val(e,p)<4)
    a=val(e,p)
    q=p**(a+1)
    assert all((v:=raw(z,q,c,e)) and v%p**a==0
               for z in orbit(n,T,q))

out=[0]*5
for f in ((1,748022920,151550056689912000),
          (1,-748022560,151550103999024000)):
    for i,x in enumerate(f):
        for j,y in enumerate(f):
            out[i+j]+=x*y
assert out==[2,720,8000+720*D,16000*D,8000*D*D]
print("original maximum",len(static)+len(good),
      "with replacements",len(static)+len(good)+len(extra))
