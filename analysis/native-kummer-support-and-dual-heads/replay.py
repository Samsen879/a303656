from itertools import combinations
from math import isqrt, prod

P = (103,127,131,151)
R = (prod(P)+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
r = 2349199168378848088
labels = ((R-1,R),(R,R-1))

def coeff(m):
    d = [(pow(3,C,m)-pow(3,C-U*x,m))%m for x,y in labels]
    e = [(pow(5,C,m)-pow(5,C-V*y,m))%m for x,y in labels]
    a = [(e[i]+(1+r*r)*d[i])%m for i in (0,1)]
    b = [d[i]*e[i]%m for i in (0,1)]
    c = [(4*r*r*b[i]-a[i]**2)%m for i in (0,1)]
    j,k = (sum(c)+(a[0]-a[1])**2)%m,prod(c)%m
    H = (j*j-4*k)%m
    assert H == 16*r*r*(r*r*(b[0]-b[1])**2 +
                         (a[0]-a[1])*(a[0]*b[1]-a[1]*b[0]))%m
    return d,e,a,b,j,k,H

def vu(n,p):
    assert n
    v = 0
    while n%p==0:
        v,n = v+1,n//p
    return v,n

def char(n,p):
    return pow(n%p,(p-1)//2,p)

def sq(n,p):
    v,u = vu(n,p)
    return v%2==0 and (u%8==1 if p==2 else char(u,p)==1)

def q(i,F,a,b,m):
    return (r*r*F*F+a[i]*F+b[i])%m

def roots2(n,k):
    rr = [1]
    for j in range(1,k):
        rr = [x+t for x in rr for t in (0,2**j)
              if ((x+t)**2-n)%2**(j+1)==0]
    return sorted({x%2**(k-1) for x in rr})

m = 2**42
d,e,a,b,j,k,H = coeff(m)
assert vu(r,2)[0]==3 and vu(H,2)[0]==24 and (H//2**24)%8==1
assert [(v,u%8) for v,u in (vu(z,2) for z in d+a+b)] == [
    (4,1),(3,5),(5,1),(3,1),(8,1),(8,5)]
assert [vu(q(i,2,a,b,m),2)[0] for i in (0,1)] == [6,4]
assert all(sq(q(i,F,a,b,m),2) and vu((F+d[i])%m,2)[1]%4==1
           for F in (2,128) for i in (0,1))
passes = []
for t in range(-3,9):
    for u in (1,5):
        z = u*2**(t+3)
        if all(sq(r*r*z*z+8*a[i]*z+64*b[i],2) for i in (0,1)):
            passes.append((t,u))
assert passes == [(1,1),(7,1),(7,5)]
s = [roots2(q(i,128,a,b,m)//256,18) for i in (0,1)]
rows = set()
for s1 in s[0]:
    for s2 in s[1]:
        x = prod(32*r*z-256*r*r-a[i] for i,z in enumerate((s1,s2)))%m
        assert x%2048==256 and (2*x+j)%2**13==2**12
        tau = ((2*x+j)%m)//2**12
        v,u = vu((tau*tau-H//2**24)%2**16,2)
        assert u%8==1
        rows.add((s1%32,s2%32,v,(tau+(4 if v==4 else 0))%8))
assert rows == {(9,1,4,5),(9,31,8,1),(23,1,8,7),(23,31,4,3)}

m = 3**21
d,e,a,b,j,k,H = coeff(m)
assert r%3==1
assert [(v,u%3) for v,u in (vu(z,3) for z in e+a+[j,k])] == [
    (5,1),(4,2),(5,1),(4,2),(9,2),(18,1)]
b1,b2 = (C-U*x for x,y in labels)
assert b1==b2+U and b2>20 and b1%2==b2%2==0
assert b2+13==20186395021793935607413
assert all(sq(q(i,F,a,b,m),3) for F in (9,27,81) for i in (0,1))

def can_enter(p):
    *_,j,k,H = coeff(p**20)
    if k%p:
        return False
    b,_ = vu(k,p)
    a,ju = vu(j,p) if j else (20,0)
    if b%2:
        return True
    h = b//2
    if a<h:
        return a%2==1 or char(ju,p)==1
    return h%2==1 and char((j//p**h)**2-4*(k//p**b),p)!=p-1

primes = [p for p in range(5,1302) if p not in P and
          all(p%i for i in range(2,isqrt(p)+1))]
S = [p for p in primes if can_enter(p)]
assert S == [13,29,53,251,1301]
ds = [prod(T) for n in range(6) for T in combinations(S,n)]
assert [d for d in ds if d%4==d%3==1 and
        [char(d,p) for p in (103,131,151)]==[1,130,150]] == [896389]
d = 896389
assert d==13*53*1301 and d%8==5 and char(d,11)==10
for p,h,u in ((13,5,1),(53,1,95),(1301,1,1187)):
    m = p**20
    *_,j,k,H = coeff(m)
    x = p**h*u
    assert k%p==0 and char(u*(d//p),p)==1
    assert sq((x*(x*x+j*x+k))%m,p)
*_,j,k,H = coeff(11**8)
assert [vu(z,11)[0] for z in (j,k,H)] == [2,4,5]

for p,F,off,roots,read in zip(
    P,(2,2,1,3),(0,127**2,0,0),((20,1),(44,20),(38,53),(13,6)),
    ((85,40),(1,122),(15,70),(30,36))
):
    m = p**3
    dd,ee,a,b,*_ = coeff(m)
    assert vu(r,p)[0]==(1 if p==127 else 2)
    assert all(vu(z,p)[0]==1 for z in dd+ee)
    assert tuple((off+dd[i]+ee[i])%m//p**2 for i in (0,1))==read
    assert F*r*r%m==off and all((F+t)%p for t in dd)
    assert all(q(i,F,a,b,m)==p*p*(s*s%p) and s%p
               for i,s in enumerate(roots))
    units = [prod((2*r*p*z-2*r*r*F-a[i])//p**2
                  for i,z in enumerate((roots[0],sgn*roots[1])))%p
             for sgn in (1,-1)]
    assert char(d,p) in [char(x,p) for x in units]
print("PASS: six marked places and three support primes; rejected at 11")
print("PASS: every marked class has a prime factor > 1301")
