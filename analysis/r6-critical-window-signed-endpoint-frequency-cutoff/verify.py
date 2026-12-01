from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt, prod

def flat(x, scale=F(3, 2), k=4):
    n, R = 2*k, 2*k*scale
    def plus(a):
        return sum((-1)**j*comb(n,j)*max(0,a+(k-j)*scale)**(n+1)
                   for j in range(n+1))/(factorial(n+1)*scale**n)
    def triangle(r):
        return (plus(x+r)-2*plus(x)+plus(x-r))/r
    return 2*triangle(2*R)-triangle(R)

for j in range(-80,81):
    x = F(j,2)
    a = flat(x)
    assert 0 <= a <= 1 and a == flat(-x)
    if abs(x) <= 6:
        assert a == 1
    if abs(x) >= 30:
        assert a == 0
assert 0 < flat(F(20)) < 1

for s0,t0,c,b,phase in ((3,2,6,6,73),(11,8,2,2,181)):
    s,t = s0+216*4096,t0+216*4096
    A = s*s+t*t
    m = A+c*c+b*b-12
    center = A-12+F(36,A)
    x = F(s*c+t*b,A)
    B = 2*isqrt(m)
    assert gcd(s,t)==1 and s*b-t*c==6 and m%216==phase
    assert (s-b)**2+(t+c)**2 == m
    assert (s+b)**2+(t-c)**2 == m+24
    assert A*x*x == m-center and 0 < m-center < B
    for Y,inside in ((center,False),(m-1,False),(m,True),(m+1,True)):
        assert (x*x <= (Y-center)/A) == inside

s,t,d = 65,4,65
q = 108*d
cc = (-6*pow(t,-1,s))%s
def gate(k):
    c = cc+s*k
    b = (6+t*c)//s
    assert s*b-t*c == 6
    m = s*s+t*t+c*c+b*b-12
    return m%216 if c%2==0 and m*(m+24)%d==0 else None

hits = 0
for k in range(q//2):
    a,b = gate(k),gate(k+q//2)
    if a in (73,181) or b in (73,181):
        assert {a,b} == {73,181}
        hits += 1
assert hits > 0

def point(j,phase):
    if phase == 73:
        u,v,x,y = 35+324*j,60+540*j,40+324*j,57+540*j
    else:
        u,v,x,y = 10+540*j,315+5076*j,57+540*j,310+5076*j
    m = u*u+v*v
    assert m%216 == phase and x*x+y*y == m+24
    return m

ps = [p for p in range(5,401,4)
      if all(p%d for d in range(2,isqrt(p)+1))]
chosen = set([p for p in ps if p>20][:14])
for phase in (73,181):
    j,Q = 0,1
    for p in ps:
        a = next(a for a in range(p)
                 if (point(a,phase)*(point(a,phase)+24)%p==0)==(p in chosen))
        j += Q*((a-j)*pow(Q,-1,p)%p)
        Q *= p
    m = point(j,phase)
    assert {p for p in ps if m*(m+24)%p==0} == chosen
    ys = [F(p+1,2*p-1) for p in chosen]
    coeff = [F(1)]+[F(0)]*14
    for y in ys:
        for i in range(14,0,-1):
            coeff[i] += y*coeff[i-1]
    U = sum((-1)**i*coeff[i] for i in range(13))
    P,V = prod(1-y for y in ys),coeff[13]
    L = U-V
    assert L == P-prod(ys) < 0
    assert abs(L) <= P+2*V <= P+2*prod(1+2*y for y in ys)/2**13
    print(phase,m.bit_length())