from fractions import Fraction as F
from math import gcd, isqrt

def root(n, k):
    lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
    while hi-lo > 1:
        x = (lo+hi)//2
        if x**k <= n:
            lo = x
        else:
            hi = x
    return lo

# Check incomplete and multiple-period blocks by exact periodization.
M = 257
for N in (13, 551):
    blocks = [(s,min(s+M,N)) for s in range(0,N,M)]
    for r in range(M):
        direct = sum(j*j for j in range(r,N,M))
        grouped = sum(j*j for x,y in blocks for j in range(x,y) if j%M==r)
        assert direct == grouped

# The tent f/B is an autocorrelation. Its normalized DFT is nonnegative.
B = 13
f = [max(0,B-min(j,M-j)) for j in range(M)]
corr = [0]*M
for x in range(B):
    for y in range(B):
        corr[(x-y)%M] += 1
assert f == corr and sum((f[j]-f[j-1])**2 for j in range(M)) == 2*B
total = [0]*M
for k in range(M):
    for j,z in enumerate(f):
        total[(k*j)%M] += z
assert len(set(total[1:])) == 1 and total[0]-total[1] == M*B
print("zero-padded norm 1")

def num(a,b,c,e):
    return 36*(a*a+b*b)+c*c+e*e-48

for p in (5,13,17,29,37):
    poles = [i for i in range(p) if (i*i+1)%p==0]
    for a in range(1,p):
        for b in range(p):
            literal = set()
            for c in range(p):
                N = num(a,b,c,(4+b*c)*pow(a,-1,p)%p)
                if N*(N+96)%p == 0:
                    literal.add(c)
            branches = {
                (sig*6*i*a-4*i*pow(a+i*b,-1,p))%p
                for i in poles if (a+i*b)%p for sig in (-1,1)
            }
            assert literal == branches and 2<=len(literal)<=4

for m,expected in ((32,{(64,64)}),(27,{(54,36),(36,18),(81,63)})):
    for alpha in (73,181):
        result = set()
        for a in range(1,m):
            if gcd(a,m)!=1:
                continue
            good = []
            for b in range(m):
                for c in range(m):
                    e = (4+b*c)*pow(a,-1,m)%m
                    if (num(a,b,c,e)-4*alpha)%m==0 and (m!=32 or c%2==e%2==0):
                        good.append(b)
                        if m==32:
                            assert b%2==0
            result.add((len(good),sum(gcd(2*b-a,m)==1 for b in good)))
        assert result == expected
print("split gates and unit-filter counts pass")

L, p = 864*65, 4253
assert all(p%i for i in range(2,isqrt(p)+1))
a = (1<<p)-1
z = 4
for _ in range(p-2):
    z = (z*z-2)%a
assert z==0 and gcd(a,L)==1

P = root(25*a*a,3)
X,H = P**3,P*P
S,J = root(X**9,20),root(X**19,20)
scale = 1<<(4*X.bit_length())
h = L*(3*root(X,5)//4)+864
assert h%4==0 and h%5!=0 and h%L!=0
assert L**5*X<(2*h)**5<(2*L)**5*X
assert 65**250<X and 17**2000<=X<29**2000

for n,m,b0,rows in (
    (2,1,28114,((73,30180,36724),(181,9120,22684))),
    (3,2,4,((73,6240,44284),(181,27300,16204))),
):
    t = S//4+(n*b0-m*a-S//4)%(n*L)
    if n==3:
        while t%125!=25:
            t += n*L
    b = (m*a+t)//n
    q = a*a+b*b
    assert n*b-m*a==t and b%L==b0 and gcd(a,n*L*t)==1
    assert S//L+2<t<S//3 and X<32*q<=2*X

    mo = t
    while gcd(mo,L)>1:
        mo //= gcd(mo,L)
    ms = t//mo
    assert ms==(1 if n==2 else 50) and mo>1
    if n==3:
        shifted = a+5*n*L
        assert a%25==shifted%25
        assert 4*n*h*(pow(a,-1,125)-pow(shifted,-1,125))%125

    U,V = L*ms,mo
    split = (F(4*n*h*pow(V,-1,U)*pow(a,-1,U),U)
             + F(4*n*h*pow(U,-1,V)*pow(a,-1,V),V))
    reciprocal = F(4*n*h*pow(a,-1,L*t),L*t)
    assert (split-reciprocal).denominator==1
    for alpha,cL,eL in rows:
        c = cL+L*((-4*pow(b,-1,a)-cL)*pow(L,-1,a)%a)
        e = (4+b*c)//a
        N = num(a,b,c,e)
        assert a*e-b*c==4 and c%2==e%2==0 and e%L==eL
        assert N%4==0 and N//4%216==alpha and N*(N+96)%65==0
        value = F(h*pow(a,-1,L)*cL,L)+split-F(4*n*h,a*L*t)
        assert (F(h*c,a*L)-value).denominator==1
        print("angle",m,n,"phase",alpha,"shared",ms)

    Z,db = 9*q-12+9*J//200,S//1000
    assert X<=3*Z and Z+H<=X
    assert all(abs(n*y-m*a)<=S for y in (b-db,b+db))

    def slope(b,Y):
        q = a*a+b*b
        D = Y-9*q+12-F(4,q)
        assert X<32*q<=2*X and 4**20*X**19<(100*D)**20<5**20*X**19
        v = 4*D/q
        j = isqrt(v.numerator*scale**2//v.denominator)
        lo,hi = F(j,scale),F(j+1,scale)
        c = 4*a*b*((9-F(4,q*q))/q+D/q**2)
        g = F(4,q)-F(8*b*b,q*q)
        return h*(g-c/lo),h*(g-c/hi)

    lo,hi = slope(b,Z)
    ell = L*((lo+hi)/(2*L)+F(1,2)).__floor__()
    assert 0<abs(ell)<a and gcd(a,ell)==1
    guard = L*root(X,6)
    for Y in (Z,Z+H):
        assert slope(b-db,Y)[0]>ell+guard
        assert slope(b+db,Y)[1]<ell-guard
print("both long-period angles and both literal depths pass")
