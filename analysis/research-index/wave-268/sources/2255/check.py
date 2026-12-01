from fractions import Fraction as F
from math import ceil, gcd, isqrt, prod

def log_unit(x):
    y = 1 - 1/x
    s = sum(y**j/j for j in range(1,81))
    return s, s+y**81/(81*(1-y))

l2,u2 = log_unit(F(2))
G = 10**26
def ln(x):
    x = F(x)
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**k: k -= 1
    a,b = log_unit(x/F(2)**k)
    a += k*(l2 if k >= 0 else u2)
    b += k*(u2 if k >= 0 else l2)
    return F(-ceil(-a*G),G), F(ceil(b*G),G)

def at(x):
    s = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(44))
    return s,s+x**89/89
p,q = at(F(1,2)),at(F(1,3))
pi0,pi1 = (4*(p[i]+q[i]) for i in range(2))
def root(x): return F(isqrt(int(x*G**2))+1,G)
def fourth(x): return F(isqrt(isqrt(int(x*G**4)))+1,G)

Z,S,T,R = 19*2**61,2**80,10**16,2**168
L,U = ln(Z)
scale = 148619*10**18
low,a,b,alpha = F(15,37),F(297,250),F(86,125),F(3,2)
eps,lam,eta = F(1,10000),F(Z,Z-1),F(2,5)
B,Y = 10**6,8*10**9
ok = bytearray(b'\1')*(B+1)
for p in range(2,isqrt(B)+1):
    if ok[p]: ok[p*p::p] = bytes((B-p*p)//p+1)

for base,count in [(3,6556),(5,6562)]:
    marks = [p for p in range(33,B+1,16) if ok[p] and
             pow(base,8*((p-1)//((p-1)&-(p-1))),p)!=1]
    assert len(marks)==count
    assert sum(ceil(F(10**9,p)) for p in marks)<103000000
assert ok[97] and all(pow(base,24,97)!=1 for base in (3,5))

def allowed(r,j):
    return r%32==1 or (r%32==17 and (j%3 or r%3==2)
                       and (j%5 or r%5 in (2,3)))
assert [sum(bool(allowed(r,j)) for r in range(480) if gcd(r,480)==1)
        for j in (3,5,15)] == [12,12,10]
wheel = [7,11,13,19,23,29,31]
d = F(12,480)*prod(1-F(1,p) for p in wheel)
ly,_ = ln(Y)
lr,ur = ln(R)
mass = (F(103,1000)+d*ln(F(Y,B))[1]+F(12*128,B)
        +F(3,32)*ln(ur/ly)[1]+F(12,840)*(1/ly+F(3,2)/ly**2)
        +F(9,25)*F(S*S,R)/lr)
assert mass < eta

both,extra = [],[]
for n,c,A,At,base in [(57500,F(28,9),F(167,500),F(43,2500),3),
                      (52200,F(16,7),F(49,100),F(63,2500),5)]:
    H = n*n
    logb = ln(base)[1]
    assert logb/64+(logb/4+F(base,16*(base-1)**2))/H < At
    delta,epsj = F(5,64),F(10,36000)
    assert F(10,840)/L < epsj
    D = At/((delta-epsj)*Z)
    B0 = alpha**2*a
    ql,qh = b-a*ln(c)[1],b-a*ln(c)[0]
    v = D*H**2
    dl,du = ln(H)
    lo,hi = B0*dl+alpha*(ql-a),B0*du+alpha*(qh-a)
    assert lo>4*B0 and v<1
    ds = F(0)
    for k in range(1,33):
        r = 2*k-alpha
        z = v**k/k*((lo if k%2 else hi)/r-B0/r**2)
        ds += z if k%2 else -z
    full = c*pi1*root(F(2))*fourth(D**3)*(3*a*ln(1/D)[1]/4+qh-3*a*pi0/4)
    both.append(ceil(scale*low*lam*(delta+epsj)/L*(full-c*ds/n**3)))
    D = A/((1-eps)*Z)
    LT = ln(1+D*T*T)[1]
    gg = alpha*a*ln(T)[1]+qh
    far = c/(T*isqrt(T))*(LT*gg+2*(gg+a)/alpha)
    extra.append(ceil(scale*low*lam*(1+eps)/L*(LT*(a*ln(S)[1]+b)/S+far)))

deep = (F(3,Z)+F(168,isqrt(isqrt(isqrt(Z**7))))+(6016+10*U)/Z
        +(F(12,isqrt(isqrt(Z**3)))+(3+37/L)/Z)/Z)
assert both==[23533348,23051726] and extra==[10,8]
assert ceil(scale*deep)==184506506
U44 = ceil(eta*714049643+(1-eta)*(ceil(scale*deep)+sum(both)+sum(extra)))
beta = F(5,4)-F(502294012804831,768000000000000)
assert U44==424274816
assert ceil(beta/32*(714049643+U44))==21200274
