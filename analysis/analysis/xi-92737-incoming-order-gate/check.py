from functools import cache
from itertools import product
from math import gcd, isqrt, prod, lcm
import sys

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2

def divisors(n):
    return sorted({d for j in range(1,isqrt(n)+1) if n%j==0
                   for d in (j,n//j)})

@cache
def phi(g,n):
    z = 3**(g*n)-1
    for d in divisors(n)[:-1]:
        z,r = divmod(z,phi(g,d))
        assert r==0
    return z

def block(g,indices):
    return prod(z//(z&-z) for d in indices for z in [phi(g,d)])

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def norm(z):
    return z[0]**2+z[1]**2

def div(z,w):
    a,b = mul(z,(w[0],-w[1]))
    n = norm(w)
    assert a%n==b%n==0
    return a//n,b//n

def row(U,j,p):
    return all(r!=0 and (r%p==0)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1)
               for r in [(U*U-pow(3,e,p*p))%(p*p)])

a0 = 2*block(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*3**951*block(1,(432,816,912,2448,5168,139536))
assert A%a0==S%d0==0 and gcd(a0,d0)==1 and gcd(A,S)==C
s,t = A//a0,S//d0
x,y = div((3*s+2*t-13*(3*a0+2*d0),
           -2*s+3*t-13*(-2*a0+3*d0)),(26,0))
U = B+2*(x*x+y*y)
V = isqrt(2*B*B+25)
assert B<U<=V and U%64==27 and U%3==2 and U%2**32==174009051
for j,pair in ((4,((x,y),(x+3*a0+2*d0,y-2*a0+3*d0))),
               (2,((x+3*a0,y-2*a0),(x+2*d0,y+3*d0)))):
    assert 4*norm(mul(*pair))==U*U-3**E[j-1]
assert tuple(p for j,p in enumerate(F,1) if row(U,j,p))==F[:5]
assert all((U*U-pow(3,e,p))%p for e in E for p in I)
for j,p in enumerate(F,1):
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

m,n = d0,a0
W = (S//m,A//n)
M = (m*m+n*n)*norm(W)
z = isqrt(U*U-M)
assert z*z==U*U-M and M>B*B
X,Y = U-z,U+z
assert X*Y==M and (X%3,Y%3)==(1,0) and X%2==Y%2==1
J = isqrt(V*V-M)
lo,hi = V-J,V+J
assert lo<=X<=Y<=hi and 2*lo>X and hi<5*X

q = 92737
assert all(q%d for d in range(2,isqrt(q)+1))
assert (X%(q*q),Y%q)==(3527530006,83729) and gcd(X,q*q)==q
assert norm((-289,96))==norm((289,96))==q
div((-m,n),(-289,96))
div((m,n),(289,96))
assert gcd(norm(W),q)==1
assert next(d for d in divisors(q-1) if pow(3,d,q)==1)==1656
assert gcd(X,phi(1,1656))==q and gcd(Y,phi(1,1656))==1

T = 3**34884
R1,r = divmod(185*(T*T+1)+306*T,26**2*17*2956614893)
R2,s = divmod(185*(T*T+1)-306*T,8**2*17*353*1093*3557)
assert r==s==0 and (R1%q,R2%q)==(88842,88473)
D = lcm(139536,1656,1002)
assert D==535957776
assert gcd(X,pow(3,D,X)-1)==1981354289785
assert gcd(Y,pow(3,D,Y)-1)==1
print("factor",q,"orientations",(-289,96),(289,96),"order",1656)

def cf(r,N):
    a,b = r,N
    j,k = 0,1
    s,t = 1,0
    while b:
        d,h = divmod(a,b)
        a,b = b,h
        j,k = k,d*k+j
        s,t = t,d*t+s
        c = r*t-N*k
        if c>0 and 2*c*t<N and gcd(c*t,N)==1:
            yield c,t

N = 384*prod(F[:6])
r,a,b = 22206515082113635201,530820533305921,q
assert (a,b) in set(cf(r,N)) and (r*b-a)%N==0
assert (X*r+Y*pow(r,-1,128)-54)%128==0 and r%6==1
assert all((X*r+Y*pow(r,-1,p))%p in (2,p-2) for p in F[:6])
assert gcd(X,b)==b and X*a>hi*b

def merge(addresses,n,local,p):
    inv = pow(n,-1,p)
    return [r+n*((a-r)*inv%p) for r in addresses for a in local]

@cache
def menu(extra):
    rs = [r for r in range(1,384,6)
          if (X*r+Y*pow(r,-1,128)-54)%128==0]
    N = 384
    for p in F[:5]+(extra,):
        v = (1-M)%p
        w = next(r for r in range(1,(p+1)//2) if r*r%p==v)
        loc = {(a+b*w)*pow(X,-1,p)%p for a,b in product((-1,1),repeat=2)}
        assert len(loc)==4 and 0 not in loc
        rs = merge(rs,N,loc,p)
        N *= p
    return rs,N

def batch(Z,items):
    ar = sorted(items-{1})
    found = set()
    def split(values,possible):
        h = gcd(possible,prod(values))
        if h==1:
            return
        if len(values)==1:
            found.add(h)
            return
        k = len(values)//2
        split(values[:k],h)
        split(values[k:],h)
    for i in range(0,len(ar),2048):
        split(ar[i:i+2048],Z)
    return sorted(found)

def run(extra,anchor):
    rs,N = menu(extra)
    reads = [(F.index(p)+1,p,p*p,X%(p*p),Y%(p*p),pow(2,-1,p*p))
             for p in F[:5]+(extra,)]
    harvest = anchor==1 and "--harvest" in sys.argv
    den,num = set(),set()
    k = 1<<64
    L,H = lo*k//X,-(-hi*k//X)
    out = [0]*4
    for r in rs:
        for a,b0 in cf(anchor*r%N,N):
            b = anchor*b0
            if gcd(a,b)!=1:
                continue
            out[0] += 1
            if harvest:
                den.add(b)
                num.add(a)
            if not L*b<=k*a<=H*b or not lo*b<=X*a<=hi*b:
                continue
            out[1] += 1
            if not all(row((x*a*pow(b,-1,m)+y*b*pow(a,-1,m))*v%m,j,p)
                       for j,p,m,x,y,v in reads):
                continue
            out[2] += 1
            out[3] += int(X%b==Y%a==0)
    if harvest:
        actual = batch(X,den)
        expected = [5,13,41,65,205,533,2665,8017,40085,92737]
        if extra==5301533:
            expected.append(104221)  # 13*8017
        assert actual==expected and batch(Y,num)==[]
        print("harvest",extra,actual,[])
    return tuple(out)

for p,h,expected in [
    (956353,1,(232274,4041,3050,0)),
    (956353,q,(232229,4050,3008,0)),
    (956353,8017*q,(232832,4049,3012,0)),
    (5301533,1,(239870,3893,2936,0)),
    (5301533,q,(240160,4082,3085,0)),
    (5301533,8017*q,(240594,4148,3098,0)),
]:
    actual = run(p,h)
    assert actual==expected
    print(p,h,actual)
