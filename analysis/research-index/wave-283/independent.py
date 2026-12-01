"""Exact split-five controls and two outward scalar paths for Wave 283."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import isqrt, lcm, prod
from pathlib import Path

HERE=Path(__file__).resolve().parent
Z=37*2**59
TICKS=10**18


def kernel(q):
    squares=Counter(x*x%q for x in range(q))
    out=[0]*q
    for x,n in squares.items():
        for y,m in squares.items():
            out[(x+y)%q]+=n*m
    return [F(a,q) for a in out]


def ordmod(a,q):
    if q==1:
        return 1
    v,k=a%q,1
    while v!=1:
        v=v*a%q
        k+=1
    return k


nu8=kernel(8)
assert nu8==[1,2,2,0,1,2,0,0]
for e in (4,5,6,7,8):
    q=2**e
    nu=kernel(q)
    period=q//16
    assert {pow(81,k,q) for k in range(period)}==set(range(1,q,16))
    for c0,d0,parity in product(range(2),range(18),range(2)):
        averaging=Counter((pow(3,c0+2*(parity+2*u),q)+pow(5,d0+18*v,q))%q
                          for u in range(period) for v in range(2))
        assert all(sum(m*nu[(t-s)%q] for s,m in averaging.items())
                   ==2*period*nu8[(t-3**c0-5**d0)%8] for t in range(q))
op=lcm(*(ordmod(9,p) for p in (7,19,43)))
vp=lcm(*(ordmod(5**18,p) for p in (7,19,43)))
assert op%2==vp%2==1
for a,b in product((0,1,op-1),(0,1,vp-1)):
    r1={((a+op*k)%16,pow(9,a+op*k,5)) for k in range(16)}
    r2={(b+vp*k)%2 for k in range(2)}
    assert r1=={(k,(-1)**k%5) for k in range(16)} and r2=={0,1}
print("all 36 phases at dyadic 16..256, both u parities, and shared inert period controls passed")


def geom(p,k):
    return sum((F(1,p**j) for j in range(k+1)),F())


def local_pair(p,e,k):
    if k<e:
        return (1-F(1,p*p))*geom(p,k)
    return 1+(1-F(1,p))*(geom(p,e)-1)


for n in (1,2,3,4,5):
    q=5**n
    assert ordmod(3,q)==4*5**(n-1)
    if n>3:
        continue
    nu=kernel(q)
    assert all(nu[t]>=F(4,5)*(1+(t%5==0)) for t in range(q))
    for s,t in ((0,1),(1,6),(0,5),(0,25),(1,1),(3,q-1)):
        gap=(s-t)%q
        k=0
        while k<n and gap%5**(k+1)==0:
            k+=1
        for c0 in (0,1):
            ws=[F(4,9) if b%5 in (3**c0%5,-3**c0%5) else F(1)
                for b in range(q)]
            # Direct counts of both shifted kernels with the actual target factor.
            u=sum(nu[(b-s)%q]*nu[(b-t)%q] for b in range(q))/q
            v=sum(ws[b]*nu[(b-s)%q]*nu[(b-t)%q] for b in range(q))/q
            assert u==local_pair(5,n,k) and u<=F(6,5)
            assert v<=F(119,135)*u
assert F(24,25)*geom(5,1)-local_pair(5,1,1)==-F(1,125)
counter=0
for e5,e13,k5,k13 in product((1,2,3),(1,2,3),range(7),range(7)):
    S5,S13=geom(5,k5),geom(13,k13)
    P5,P13=geom(5,min(e5,k5)),geom(13,min(e13,k13))
    T5,T13=S5-P5,S13-P13
    i5,i13=F(24,25)*S5,F(168,169)*S13
    j5,j13=local_pair(5,e5,k5),local_pair(13,e13,k13)
    D5=i5-j5
    # Weighted difference is one constant times D5 on the shared class.
    for w in (F(4,9),F(1)):
        for u5 in (F(0), F(119,135)*j5):
            result=w*D5*i13+u5*(i13-j13)
            bound=T5*S13+F(119,135)*P5*T13
            assert result<=bound
            counter+=1
print("retained split-five contraction, signed endpoint of local telescope, and",counter,"mixed controls passed")


def h(v):
    return max(min(v/4,F(171573,10**6)),1-1/v)


u=F(171573,10**6)
a=F(9,10)*1000
b=F(3,5)*1000
assert u>F(1,6) and (b/(b-1))**6<F(21,20) and a/(a-3)<F(21,20)
assert ((4+F(21,20)*F(3,2))/5)/(1+F(3,2))<F(9,20)
for m in range(1,2001):
    v=F(m,1000)
    assert h(2*v)<=4*h(v) and h(F(600,599)*v)<=F(600,599)**5*h(v)
mo=F(13,15)
assert (2*F(2,3)+3)/5==mo
assert (2*(F(2,3)-mo)**2+3*(1-mo)**2)/5==F(2,75)
assert F(2,75)*F(9,20)==F(27,10)/15**2
# Whole conductors. In particular do not multiply an order by 4 independently of its even part.
for v2,v3,p in product(range(4),range(4),(1,7,11,19,43,7*19)):
    d=2**v2*3**v3*p
    m=2**v2*p
    k3=ordmod(3,m)
    k5=ordmod(5,d)
    bound=2*prod((u-1)//2 for u in (7,11,19,43) if p%u==0)
    assert k3<=bound and ordmod(3,5*m)==lcm(k3,4)<=2*bound
    if k3%2:
        assert v2 in (0,1) and ordmod(3,5*m)==4*k3
    assert all(pow(5,1+i,d)==pow(5,1+i+k5,d) for i in range(3))
    assert all(pow(5,1+i,5*d)==pow(5,1+i+k5,5*d) for i in range(3))
print("signed 5-conductor scaling, exceptional odd 3-periods, and exact 2/75 variance controls passed")


def isprime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


m0=216*prod(p for p in range(7,35802,4) if isprime(p))
bits=(10*m0).bit_length()
assert bits<60004 and 2**53>4*60004+400
for m in (2**512,2**512+1):
    for z in (-1,0,1):
        X=F(2*m+1,2)+F(z,2**260)
        N=(2*X)//1-X//1
        assert abs(N-X)<=F(1,2) and X/N<1+F(1,TICKS)
        t=m//64
        assert 2*X-t-(X-t)==X and X-t>X/2 and 2*X-t<=2*X
print("enlarged AP modulus bit length",bits,"and real endpoint controls passed")


def load(name,digest):
    raw=(HERE/"sources"/name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return raw.decode()


src=load("root_s66_window_replay.py","f9b484cc86007f5f7274e666ea140799613d942a228035e0e8a9a06805234533")
a=src.split("assert gate(66",1)[0]
assert a.count("    payment =")==1
a=a.replace("    payment =","""    j=1
    while 5**j<=Z:
        j+=1
    b5=F(5,4*Z)
    BH5=b5*b5*F(15,37)*(F(297,250)*ln(1/b5)[1]+F(86,125))
    EH5=F(50,9)*Gs/Z*(1/c+(j*j+F(j,2)+F(3,8))/c**2)
    RH5=26*(1+2*u)/(Z*c)
    costs[1]=f*V*(F(119,135)*high+F(16,135)*((root(BH5)+root(EH5))**2+RH5))
    tr=2*f*root(F(6))/15*root(Dtest)*root(F(2,5)*WI)/(F(3,5)*c)
    assert tr*TICKS<1
    costs[5]=(13+root(F(27,10)))/15*costs[5]+tr
    assert 2**(s-13)>4*60004+400
    payment =""")
ns={}
exec(a,ns)
assert ns["gate"](66,Z,59000,1000)==695459221
assert ns["BASE"]+695459221+2==224202280465631
print("first path passed",flush=True)

src=load("independent_s66_gate.py","6c57305fe707e543cea1889a93330dbd6b223502f02667ed2fb213239bfa81a7")
assert src.count("    ticks=")==1
b=src.replace("    ticks=", """    j=0
    while 5**j<=Z:
        j+=1
    t5=Q(5,4*Z)
    eventual5=Q(15,37)*t5*t5*(Q(297,250)*logq(1/t5)[1]+Q(86,125))
    smooth5=Q(50,9)*G*(c+j*j+Q(j,2)+Q(3,8))/(Z*c*c)
    rough5=26*(1+2*uc)/(Z*c)
    payment5=(sqrtq(eventual5)+sqrtq(smooth5))**2+rough5
    ledger[1]=f*V*(high-Q(16,135)*(high-payment5))
    transient5=2*f*sqrtq(Q(2,75)*test)*sqrtq(2*WI/5)/(Q(3,5)*c)
    assert transient5*TICKS<1
    ledger[5]=ledger[5]*(Q(13,15)+sqrtq(Q(2,75)*Q(9,20)))+transient5
    ticks=""")
ns={}
exec(b.split("if __name__",1)[0],ns)
r=ns["run"](assert_default=False)
assert (r["payment"],r["cap"])==(695459221,224202280465631)
assert 755123149-r["payment"]==59663928
print("independent adjacent-pool path passed",flush=True)

