from fractions import Fraction as F

p,q,L = 199,6367,42333984
B = (39480499,12484830)

def A(m):
    return tuple(z*pow(31,-1,m)%m for z in (7969,2520))

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def pw(a,n,m):
    out = (1,0)
    while n:
        if n&1: out = mul(out,a,m)
        a,n = mul(a,a,m),n//2
    return out

def Q(k,t,m):
    j,n = 3+L*(k+t),178+L*t
    y = mul(pw(A(m),j,m),pw(B,n,m),m)[1]
    z = (y*pow(5,-1,m))**2%m
    return (100*z*z+36*z+5)%m

def lift(k,s,t,step,e):
    m,d = s**e,s**(e-1)
    c = Q(k,t,m)
    change = (Q(k,t+step,m)-c)%m
    assert c%d==change%d==0 and change
    out = t+step*(-(c//d)*pow(change//d,-1,s)%s)
    assert Q(k,out,m)==0
    return out

def count(r,m,T):
    return (T-1-r)//m - (-1-r)//m

j,n = 3,178
R = {1,15,17,31}
assert (j-n)%6!=3 and (j+n)%12!=6
assert (38*j+n)%48 not in (7,17,31,41)
assert (123*j+n)%32 not in R and (j+n)%2 and (243*j+n)%4!=2
assert (45*j+n)%99 in (16,41,58,83) and (549*j+n)%32 in R

for k,tp,tq,p3,q2,want in ((0,140,143,13871,124717,50),
                            (26,36,36,12573,642806,0)):
    assert (150+81*k+70*tp)%p==(549*k+550*tq-45)%p==0
    assert Q(k,tp,p*p)==0 and Q(k,tq,q)==0
    assert (lift(k,p,tp,p,3),lift(k,q,tq,p,2))==(p3,q2)
    assert count(p3,p*p,10000)==0
    survivors = count(tp,p,10000) if tp!=tq else count(q2,p*q,10000)
    assert survivors==want

for s in (p,q):
    v = Q(26,642806,s**3)
    assert v and v%s**2==0

lam = F(q,(p+1)*(q+1))
assert lam/p==F(6367,253446400)
tail = F(1,47**2)+F(1,p**2)+max(F(1,223**2)+F(1,p*q**2),
                                 F(1,331**2)+F(1,367**2))
assert F(7,10000)+tail+lam/20 < F(1449,1000000)
print('Native finite survivals for intercept 0 and 26: 50, 0.')
print('Exact missing-digit bias:', lam/p)
print('Strict example discrepancy upper bound:', F(7,10000)+tail+lam/20)
