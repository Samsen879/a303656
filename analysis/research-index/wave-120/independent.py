from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,lcm,prod

h=181
eta=F(1,10000)

def chart(base,m,n):
    a0,b0,w0=base
    assert gcd(m,n)==1
    Q=m*m-11*n*n
    J=11*a0*n-w0*m
    raw=(a0*Q+2*n*J,b0*Q,w0*Q+2*m*J)
    g=gcd(*raw)
    assert b0*gcd(Q,2*J)%g==0 and 2200*h*b0**3%g==0
    a,b,w=(abs(v//g) for v in raw)
    assert w*w-11*a*a==100*h*b*b
    return a,b,w

base=(20,1,150)
base2=chart(base,2,1)
assert base2[1]>1
for aux in (base,base2):
    for m in range(-25,26):
        for n in range(1,26):
            if gcd(m,n)==1:
                chart(aux,m,n)
print("CONIC general gcd controls",base,base2)

def identity(a,b,w,Z,r):
    x=h*b*r
    j=x-a*Z
    f=F(2,h*b*b)
    R=w*Z+F(11*a*j,w)
    N=h*b*b*(F(550*j*j,w**3)+F(9,w))
    S=f*(x*R+a*N)
    delta=F(100*h*b*b,w)
    assert w*x-a*R==delta*j
    F0=2*h*r*r*(200*Z*Z+36+22*h*r*r)-16
    assert F0+16==f*f*x*x*(R*R+2*w*N)
    E=F0-S*S
    assert E==f*f*(2*N*x*delta*j-a*a*N*N)-16
    assert (w**3*S).denominator==1
    return j,S,E,F0

# Coarse rational constants for the compact interval [19,21].
omega_hi=200
omega_lo=100
assert 100*h+11*19**2>omega_lo**2 and 100*h+11*21**2<omega_hi**2
M=F(9,omega_lo)
assert M>=F(550,omega_lo**3)
A=800*M*22/omega_lo
B=4*21**2*M*M+16
s=F(100*19,omega_hi)
c=F(800*19,omega_hi)*min(F(550,omega_hi**3),F(9,omega_hi))
assert omega_hi**3*(2*A+4*B)*eta**3<s
for wanted in (181,-699):
    r=41**320
    Z,rem=divmod(181*r-wanted,20)
    assert rem==0 and Z%44==0
    j,S,E,F0=identity(*base,Z,r)
    assert j==wanted and abs(j)**3<=eta**3*Z and abs(j)<=eta**3*Z
    assert Z>max(1,(1+2*B*eta/c)**3) and S>=1
    assert E*j>0 and abs(E)<S/150**3 and isqrt(F0)**2!=F0
    tick=F(1,150**3)
    assert ((S-tick)**2<F0<S*S if j<0 else S*S<F0<(S+tick)**2)
    print("SIGNED",j,(E>0)-(E<0))

Z=h*44*10**6
j,S,E,F0=identity(*base,Z,20*44*10**6)
assert j==0 and (S*150).denominator==1 and (S-F(1,150))**2<F0<S*S
a,b,w=chart(base,10**9,1)
Z=1000000000006546940732797592469420
r,rem=divmod(a*Z+9,h*b)
assert rem==0 and (2*h*r*r)%40==2 and Z%44==0
assert r%3==0  # The fixture has the congruence, but an inert divisor.
j,S,E,F0=identity(a,b,w,Z,r)
assert b**3<=eta**3*Z**2 and abs(j)**3<=eta**3*Z
assert b*b*abs(j)>eta**3*Z and E>2*S/w**3
print("OLD_BOX",b,j)

# Compute H_q directly by a product of prime-power norm kernels and retain the
# single full exponent-cycle law. Obtain each candidate by projecting H_Q.
q=9240
b=24
small=(8,3,5,7,11)
assert prod(small)==q
kern=[]
for p in small:
    tab=Counter((a*a+b*b)%p for a,b in product(range(p),repeat=2))
    kern.append([tab[t] for t in range(p)])
N=[prod(tab[t%p] for p,tab in zip(small,kern)) for t in range(q)]
assert sum(N)==q*q
def period(base,p):
    d=1
    t=base%p
    while t!=1:
        d+=1
        t=t*base%p
    return d
def axis(a):
    length=lcm(*(period(a,p) for p in small if gcd(a,p)==1))
    vals=tuple(pow(a,t,q) for t in range(6,6+length))
    assert len(set(vals))==len(vals)
    return vals
pair=Counter((x+y)%q for x,y in product(axis(3),axis(5)))
G=[F(sum(c*N[(t-s)%q] for s,c in pair.items()),q*sum(pair.values())) for t in range(q)]
assert sum(G)==q
def project(d):
    return [sum(G[t::d])/(q//d) for t in range(d)]
H0,H1,H2=(project(d) for d in (b,840,1320))
def energy(a,H):
    return sum((x-H0[a])**2 for x in H[a::b])/len(H[a::b])
ef=[[energy(a,H) for a in range(b)] for H in (H1,H2)]
winner=[a for a in range(b) if ef[1][a]>ef[0][a]]
assert winner==[3,9,12,15,18,21]
assert (sum(max(x,y) for x,y in zip(*ef))-max(map(sum,ef)))/b==F(4909939,27014006250)
def compare(a,H):
    cost=refund=F(0)
    for t in range(a,q,b):
        f=H[t%len(H)]
        w=0 if f<=F(1,2) else 1/f**2
        cost+=int(f<=F(1,2))+w*(G[t]-f)**2
        refund+=(4-w)*(G[t]-f)**2
    return cost/(q//b),refund/(q//b)
v1,v2=([compare(a,H) for a in range(b)] for H in (H1,H2))
e=[v2[a] if a in winner else v1[a] for a in range(b)]
def tick(x):
    return x*10**12//1
cost=[tick(sum(x[0] for x in tab)/b) for tab in (v1,v2,e)]
cost.append(tick(sum(min(x[0],y[0]) for x,y in zip(v1,v2))/b))
assert cost==[36861865407,32162731251,36763307341,30648521541]
assert tick(sum(x[1] for x in e)/b)==3538261849
print("REFUND",cost,3538261849)
