from functools import cache
from math import factorial, gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
assert gcd(A,S)==C

def ds(n):
    return sorted({d for j in range(1,isqrt(n)+1) if n%j==0
                   for d in (j,n//j)})

@cache
def phi(g,n):
    z = 3**(g*n)-1
    for d in ds(n)[:-1]:
        z,r = divmod(z,phi(g,d))
        assert not r
    return z

def block(g,indices):
    return prod(z//(z&-z) for i in indices for z in [phi(g,i)])

def row(u,j,p):
    return all(r and (r%p==0)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1)
               for r in [(u*u-pow(3,e,p*p))%(p*p)])

def val3(z,e):
    assert z%3**e==0 and z%3**(e+1)

def trace(m,n):
    assert gcd(m,n)==1 and S%m==A%n==0
    s,t = S//m,A//n
    v,w = n*s,m*t
    M = (m*m+n*n)*(s*s+t*t)
    assert M==B*B+(v-w)**2==C*C+(v+w)**2
    return M,v-w,v+w

def witness(x,y,chart):
    M,p,q = chart
    assert x*y==M and x%2==y%2==1
    u,z = (x+y)//2,(x-y)//2
    assert z*z+p*p==u*u-3**E[3]
    assert z*z+q*q==u*u-3**E[1]
    return u

def root(z,e):
    l,h = 0,1<<((z.bit_length()+e-1)//e)
    while l+1<h:
        t = (l+h)//2
        if t**e<=z:
            l=t
        else:
            h=t
    assert l**e<=z<(l+1)**e
    return l

def smooth_part(N,cap):
    g = gcd(N,factorial(cap))
    while True:
        nxt = gcd(N,g*g)
        if nxt==g:
            return g
        g=nxt

def interval(M):
    j = isqrt(V*V-M)
    return V-j,V+j

def pair(x,y,a,b,chart):
    assert gcd(a,b)==1 and x%b==y%a==0
    g,h = x//b,y//a
    u,v = witness(x,y,chart),witness(a*g,b*h,chart)
    assert 4*(v*v-u*u)==(a*a-b*b)*(g*g-h*h)
    assert 4*max(u,v)==(a+b)*(g+h)+abs((a-b)*(g-h))
    assert B<u<=V and B<v<=V
    return v,g,h

a0 = 2*block(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*3**951*block(1,(432,816,912,2448,5168,139536))
assert A%a0==S%d0==0
s,t = A//a0,S//d0
xx,yy = 3*s+2*t-13*(3*a0+2*d0),-2*s+3*t-13*(-2*a0+3*d0)
assert xx%26==yy%26==0
u = B+2*((xx//26)**2+(yy//26)**2)
accepted = trace(d0,a0)
M = accepted[0]
z = isqrt(u*u-M)
X,Y = u-z,u+z
assert witness(X,Y,accepted)==u and B<u<=V
assert (u%64,u%3,u%2**32)==(27,2,174009051)
assert tuple(p for j,p in enumerate(F,1) if row(u,j,p))==F[:5]
assert all((u*u-pow(3,e,p))%p for e in E for p in I)
val3(M,43318)
assert (X%3,Y%3)==(1,0)
lo,hi = interval(M)
assert 5*lo>X and hi<5*X
N = Y//3**43318
R = root(N,4096)
assert R==518577 and smooth_part(N,R)==1
print("accepted smooth-part certificate",R,1)

for a,b,j,expected in (
    (81,41,3,(406,8,0)),
    (81,65,1,(4161,0,71)),
):
    v,g,h = pair(X,Y,a,b,accepted)
    p = F[j-1]
    assert row(u,j,p) and row(v,j,p) and v%3==0
    assert ((v*v-u*u)%(p*p),(a*a-b*b)%p,(g*g-h*h)%p)==expected

def minimal_bad(p,roots):
    orders = [next(k for k in ds(p-1) if pow(r,k,p)==1) for r in roots]
    bad = [d for d in ds(p-1) if all((p-1)%(d*k) for k in orders)]
    return [d for d in bad if not any(d%c==0 for c in bad if c<d)]

for j,p,roots,bad in (
    (6,956353,[228788,449901,506452,727565],[32,293]),
    (7,5301533,[553871,661532,4640001,4747662],[19,79,883]),
):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert gcd(M,p)==1 and len(set(roots))==4
    for i,e in enumerate(E,1):
        assert (pow(3,e,p)==1)==bool((i&j).bit_count()%2)
    for r in roots:
        assert (X*r+Y*pow(r,-1,p))%p in (2,p-2)
        r2 = pow(r,p,p*p)
        u2 = (X*r2+Y*pow(r2,-1,p*p))*pow(2,-1,p*p)%(p*p)
        assert row(u2,j,p)
    assert minimal_bad(p,roots)==bad
    print("blocked exponent divisibility",p,bad)

fixed = trace(153,104)
M = fixed[0]
val3(M,45216)
lo,hi = interval(M)
assert hi<5*lo
R = root(hi//3**45216,4096)
D = smooth_part(M//3**45216,R)
assert R==311702 and D==46970176196425==5**2*37**2*353*1093*3557
assert D<5**4096
print("fixed Xi smooth-part certificate",R,D)

T = 3**34884
N2,r = divmod(185*(T*T+1)-306*T,8**2*17)
assert not r and N2%353==0
X = 25*3**22614*(N2//353)
assert M%X==0 and M!=accepted[0]
Y = M//X
v,_,_ = pair(X,Y,37**2,27**2,fixed)
u = witness(X,Y,fixed)
assert u!=v and (u%64,v%64,u%3,v%3)==(27,27,0,0)
assert not any(row(w,j,p) for w in (u,v) for j,p in enumerate(F,1))
print("fixed Xi square control",(u%64,v%64,u%3,v%3))