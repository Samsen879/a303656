from fractions import Fraction as F
from math import ceil, gcd, isqrt, prod

def series(x):
    y = 1-1/x
    s = sum(y**j/j for j in range(1,81))
    return s, s+y**81/(81*(1-y))

l2,u2 = series(F(2))
grid = 10**26
def ln(x):
    x = F(x)
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**k: k -= 1
    a,b = series(x/F(2)**k)
    a += k*(l2 if k >= 0 else u2)
    b += k*(u2 if k >= 0 else l2)
    return F(-ceil(-a*grid),grid), F(ceil(b*grid),grid)

def atan(x):
    s = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(44))
    return s,s+x**89/89
p,q = atan(F(1,2)),atan(F(1,3))
pi0,pi1 = (4*(p[i]+q[i]) for i in range(2))
def rt(x): return F(isqrt(int(x*grid**2))+1,grid)
def rt4(x): return F(isqrt(isqrt(int(x*grid**4)))+1,grid)

Z,S,R = 19*2**61,2**80,2**168
L,Lup = ln(Z)
scale = 148619*10**18
a,b,alpha = F(297,250),F(86,125),F(3,2)
B,Y = 10**6,8*10**9
ok = bytearray(b'\1')*(B+1)
for p in range(2,isqrt(B)+1):
    if ok[p]: ok[p*p::p] = bytes((B-p*p)//p+1)
primes = [p for p in range(7,B+1,2) if ok[p] and p!=17
          and (p%4==1 or p>35801)]
ly,_ = ln(Y)
lr,ur = ln(R)

def cofactor(j,base,eta):
    mod,phi = 30*2**j,2**(j+3)
    wheel = [p for p in (5,7,11,13,17,19,23,29,31) if gcd(p,mod)==1]
    density = F(12,mod)*prod(1-F(1,p) for p in wheel)
    marks = [p for p in primes
             if pow(base,((p-1)//((p-1)&-(p-1)))*2**(j-1),p)!=1]
    sigma = (F(sum(ceil(F(10**9,p)) for p in marks),10**9)
             +density*ln(F(Y,B))[1]+F(12*2**len(wheel),B)
             +F(12,phi)*ln(ur/ly)[1]+F(12,840)*(1/ly+F(3,2)/ly**2)
             +F(9,25)*F(S*S,R)/lr)
    p0 = marks[0]
    assert sigma*F(p0,p0-1) < ln(1/(1-eta))[0]

def axis(j,base,n,c):
    H = n*n
    A = F(275 if base==3 else 403,1000*2**j)
    lb = ln(base)[1]
    assert lb/(4*2**j)+(lb/4+F(base,2**j*(base-1)**2))/H < A
    density,err = F(10,2**(j+3)),F(10,36000)
    assert F(10,840)/L < err
    D = A/((density-err)*Z)
    B0 = alpha**2*a
    ql,qh = b-a*ln(c)[1],b-a*ln(c)[0]
    h0,h1 = ln(H)
    lo,hi = B0*h0+alpha*(ql-a),B0*h1+alpha*(qh-a)
    v = D*H**2
    assert lo>4*B0 and v<1
    below = F(0)
    for i in range(1,33):
        r = 2*i-alpha
        t = v**i/i*((lo if i%2 else hi)/r-B0/r**2)
        below += t if i%2 else -t
    full = c*pi1*rt(F(2))*rt4(D**3)*(3*a*ln(1/D)[1]/4+qh-3*a*pi0/4)
    return ceil(scale*F(15,37)*F(Z,Z-1)*(density+err)/L*
                (full-c*below/n**3))

U,deep,extra,U44 = 714049643,184506506,18,424274816
caps = []
for j,eta in ((2,F(167,200)),(3,F(559,1000))):
    for base in (3,5): cofactor(j,base,eta)
    charge = axis(j,3,57500,F(28,9))+axis(j,5,52200,F(16,7))
    caps.append(ceil(eta*U+(1-eta)*(deep+charge+extra)))
assert caps == [657277149,521475580]

cc = [F(x,10**12) for x in
      (396850262993,731004434554,870727470986,936480372935,10**12)]
theta = F(502294012804831,768000000000000)
def gamma(u,v):
    t = F(2**min(u,2),16)
    ans = cc[0]*(1+t)
    for j in range(2,6):
        e0 = max(0,j-2-min(u,v)) if u else j-1 if not v else max(1,j-2)
        e1 = max(0,j-2-min(max(u,2),v))
        ans += (cc[j-1]-cc[j-2])*(F(1,2**e0)+t/2**e1)
    return ans-theta

c0,c2,beta = gamma(4,1),gamma(2,2),F(5,4)-theta
for u in range(5):
    for v in range(5):
        idx = int(u>=2 and v>=2)+int(u>=3 and v>=3)
        assert gamma(u,v) <= (c0,c2,beta)[idx]

sel = F(167,500)*57500**4+F(49,100)*52200**4+F(34,10)*10**14
infl = sel/((Z-1)*L)
assert F(891,500)*(Lup+1/(2*L))/(1-infl)<200
assert 17**15<=Z<17**16
assert pow(3,8,17)==16 and pow(3,16,17**2)!=1
assert scale*beta*200*F(17,16)*F(1,17**32)/F(288,289)<1

k = beta/32
M = (beta*U-k*U44-1)/(beta+k)
assert U44<M<U
cap = ceil(c0*M+(c2-c0)*min(M,caps[0])+(beta-c2)*min(M,caps[1])
           +beta*(U-M))
assert (cap,cap-49076240,ceil(beta*U)-cap)==(417919676,368843436,7633445)
