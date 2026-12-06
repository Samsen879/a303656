from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

M = 432*343
def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))
def crt(a,m,b,d):
    return a if d==1 else a+m*((b-a)*pow(m,-1,d)%d)
def local(z):
    return z%7!=0 or z%49==0 and z%343!=0
def cnt(X,r,m):
    return (2*X-r)//m-(X-r)//m

X,Z = 2**90,2**54
q,w,x,y = 332251,340447,1071418771,1100346127
Q,R = q*w,x*y
K = Q*R
s,t = 3**5+5**3,3**55+5**29
n = 2453011349118651345397095796
a,p,l = n%M,11,43
assert all(prime(v) and v%4==3 for v in (q,w,x,y,p,l))
assert X<n<=2*X and a%432==4 and local(n-s) and local(n-t)
assert (n-s)%R==(n-t)%Q==0 and (n-t)%l==0 and (n-s)%p!=0
assert gcd(K*p*l,(t-s)*M)==1 and K>2*X
assert x*q*p<=Z and y*w*l<=Z
gate = 2*Q
assert Q<gate<Q*l<R*p and gate**2<X
phi = (q-1)*(w-1)

def activated(c,d,extra=1,raw=False):
    left = R*c*extra
    right = Q*d if raw else d
    r = crt(crt(a,M,s,left),M*left,t,right)
    return cnt(X,r,M*left*right)

rows=[]
rest=ground=F(0)
for c,d in product((1,p),(1,l)):
    raw = activated(c,d,raw=True)
    pp = F(sum(sign*activated(c,d,v)
               for v,sign in ((1,1),(q,-1),(w,-1),(Q,1))),phi)
    main = F(X,M*K*c*d)
    assert abs(pp-main)<=F(4,phi)
    scale = (F(1) if c==p else F(-1,p))*(F(1) if d==l else F(-1,l))
    rest += scale*(raw-pp)
    ground += scale*main
    rows.append(raw)
    companion = w*d
    big = [v for v in (q,w,l) if q*companion%v==0 and v**5>X]
    assert big==[q,w] and q*companion//prod(big)==d
wrong = sum((F(1) if d==l else F(-1,l))*F(X,M*K*d)
            for d in (1,l) if min(R,Q*d)<=gate)
assert ground==0 and rest!=0 and wrong==-F(X,M*K*l)
print("audit",rows,rest,(w,w*l))

X,Z = 2**120,2**72
q,w,x,y = 4304109499,4322983723,4315119463,4326129427
Q,R = q*w,x*y
K = Q*R
s,t = 3**33+5**41,3**41+5**33
n = 1428056216230616132961699010649753788
assert all(prime(v) and v%4==3 for v in (q,w,x,y))
assert X<n<=2*X and n%432==220 and local(n-s) and local(n-t)
assert (n-s)%R==(n-t)%Q==0 and gcd(Q,t-s)==gcd(M,Q)==1
Y1,Y2 = sorted((Z//R,Z//Q))
ps = [v for v in range(163,240,4) if prime(v) and (t-s)%v]
assert all(min(Y1,Y2//v)==1 for v in ps)
js = (M,2*M)
assert 2*max(js)*y<Q and max(js)<min(q,w,y)
assert all(gcd(j,p)==1 and 32*j*X<=M*K*p for j in js for p in ps)
addresses = [j*pow(y,-1,Q)%Q for j in js]
assert len(set(addresses))==2 and all(gcd(a,Q)==1 for a in addresses)
ms = [x*p for p in ps]
assert max(ms)<Q and all(gcd(m,Q)==1 for m in ms)

def ram(d):
    return prod(v-1 if d%v==0 else -1 for v in (q,w))

wts = [F(1,p-2) for p in ps]
inv = [pow(m,-1,Q) for m in ms]
unit = sum(a*b*ram(i-j) for a,i in zip(wts,inv) for b,j in zip(wts,inv))
ratio = unit/(Q*sum(v*v for v in wts))
assert F(999999,1000000)<ratio<1
native = sum(F(2,p-2)*(1-F(p,2)*((n-s)*(n-t)%p==0)) for p in ps)
print("units",Y1,Y2,ps,addresses,ratio*10**9//1)
print("raw C_p first pieces",native)
