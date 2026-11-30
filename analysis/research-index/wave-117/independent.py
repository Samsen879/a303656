from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import loads
from math import ceil, factorial, lcm, prod
from pathlib import Path

ledger=loads(Path("sources/pr-1529/audited-slices.json").read_text())
assert [r["slice"] for r in ledger]==list(range(216))
m=3220063
assert all(r["addresses"]==m for r in ledger)
scores=[int(r["score"]) for r in ledger]
avg=F(sum(scores),216*m*10**15)
cap=F(max(scores),m*10**15)
assert sum(scores)==155940044968311763172 and max(scores)==730590323972772871
assert [r for r,s in enumerate(scores) if s==max(scores)]==[71,179]
assert ceil(avg*10**18)==224202027299178
assert ceil(cap*10**18)==226886965867679
g=F(1,10**9)
assert avg+3*g<F(22421,10**8) and cap+2*g<F(22689,10**8)
K7=F(5599846886281208898725427468173385767431556053,
     5417061162504744415522843213079608981933593750)
m_min=F(1095,1575)*F(m,2268000)
J=K7*(1+F(926977884,10**12))/m_min
assert F(1)<J<F(11,10)
B=217*(F(11,10)*216)**2
assert B*F(45360*406,2**150)<g**3/54
assert B*144*F(1,2**150)<g**3/54
assert F(30240*518,2**512)<F(1,2**403)

# Symbolic exponent bounds. Q and X0 are never constructed.
w=2**400
b=2*w*w # log2 Q
assert 640000+2*(w+w*(w+1)//2)<b
assert b>2**514 and b>431
q_lower=2**431
assert F(2*(18480+6768+138),q_lower**2)<F(1,2**403)
assert F(2*59904,q_lower**2)<F(1,2**403)
assert F(120,q_lower**2)<F(1,2**403)
assert F(33,q_lower**5)<F(1,2**403)
assert q_lower**4//32>403+100+10*2**257
assert F(q_lower,4*(q_lower**8-216))<g
assert F(54,q_lower**8-1)<g
def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(16))
assert exp_lower(F(3,4))>2 and exp_lower(F(11,10))>3
assert F(11,10)+1/w<F(9,4)
assert F(30240*518,2**512)<F(1,2**403)
print("BUDGET",224202027299178,226886965867679,"strict rational and tower gates pass")

def floor(x):
    return x.numerator//x.denominator if isinstance(x,F) else int(x)

X=F(10585,2)
N=floor(2*X)-floor(X)
nr=[floor((2*X-r)/216)-floor((X-r)/216) for r in range(216)]
assert sum(nr)==N and nr[0]==25
actual_r0=[n//216%49 for n in range(floor(X)+1,floor(2*X)+1) if not n%216]
cnt=Counter(actual_r0)
assert len(cnt)==25
def TV(cnt,mod,L):
    return sum(abs(F(cnt[r],L)-F(1,mod)) for r in range(mod))/2
assert TV(cnt,49,25)==F(24,49)
assert TV(dict(enumerate(nr)),216,N)<=F(54,N)
print("REAL_WINDOW",X,N,nr[0],TV(cnt,49,25))

def order(a,p):
    if p==1:
        return 1
    v=a%p
    d=1
    while v!=1:
        v=v*a%p
        d+=1
    return d

def label_box(primes,phi):
    U=lcm(*(order(9,p) for p in primes))
    V=lcm(*(order(5**18,p) for p in primes))
    xp=[tuple(pow(3,phi[0]+2*u,p) for p in primes) for u in range(U)]
    yp=[tuple(pow(5,phi[1]+18*v,p) for p in primes) for v in range(V)]
    return Counter(tuple((a+b)%p for a,b,p in zip(x,y,primes)) for x,y in product(xp,yp))

# Non-prefix finite projection. Integrate a deleted target between retained primes.
phi=(0,5)
A=label_box((7,19),phi)
W=label_box((7,11,19),phi)
for t,u in product(range(7),range(19)):
    short=F(sum(v for (a,d),v in A.items() if a!=t and d!=u),sum(A.values()))
    counts=Counter()
    for (a,b,d),v in W.items():
        if a!=t and d!=u:
            counts[b]+=v
    total=sum(counts.values())
    assert F(total,sum(W.values()))==short
    for b in range(11):
        assert total-counts[b]>=0
    assert F(sum(total-counts[b] for b in range(11)),10*sum(W.values()))==short
print("NONPREFIX",7*19,"literal retained targets agree after removing 11")

def norm_kernel(q):
    c=Counter((a*a+b*b)%q for a,b in product(range(q),repeat=2))
    assert sum(c.values())==q*q
    return [c[i] for i in range(q)]

# One frozen phase's actual contribution, with large prime powers relative to
# the seed control. Enumerate both shared exponents, retaining low-depth digits.
for low3,high in [(27,(7,11)),(81,(49,11)),(81,(7,121))]:
    moduli=(64,low3,*high)
    nu=[norm_kernel(q) for q in moduli]
    U=lcm(*(order(9,q) for j,q in enumerate(moduli) if j!=1))
    V=lcm(*(order(5**18,q) for q in moduli))
    lhs=[tuple(0 if j==1 else pow(3,phi[0]+2*u,q) for j,q in enumerate(moduli))
         for u in range(U)]
    rhs=[tuple(pow(5,phi[1]+18*v,q) for q in moduli) for v in range(V)]
    yt=[2,218,434]
    mass=[0]*len(yt)
    use=[0]*len(yt)
    for a,b in product(lhs,rhs):
        l=[x+y for x,y in zip(a,b)]
        for i,n in enumerate(yt):
            use[i]+=int((n-l[2])%7!=0 and (n-l[3])%11!=0)
            mass[i]+=prod(tab[(n-x)%q] for x,q,tab in zip(l,moduli,nu))
    d=F(6,7)*F(10,11)
    for points,acc in zip(use,mass):
        survival=F(points,U*V)/d
        literal=F(acc,36*U*V*prod(moduli))
        assert literal>=F(1,108)*F(48,49)*F(120,121)*survival
        assert literal>=survival/216
    for p,q,tab in zip((7,11),high,nu[2:]):
        assert all(F(tab[r],q)==1+F(1,p) for r in range(q) if r%p)
    print("POWERS",moduli,"three literal mixed target controls")

# Split targets integrate to one for each translated label, including nonunit
# base cases. This arithmetic control is separate from conditional Jensen.
split=norm_kernel(25)
assert all(F(sum(split[(t-s)%25] for t in range(25)),25**2)==1 for s in range(25))
print("SPLIT",25,"all shifts have unit normalized target mean")

from math import isqrt
end=35801
sieve=bytearray(b"\1")*(end+1)
sieve[:2]=b"\0\0"
for p in range(2,isqrt(end)+1):
    if sieve[p]:
        sieve[p*p:end+1:p]=b"\0"*(((end-p*p)//p)+1)
inert=[p for p in range(7,end+1) if p%4==3 and sieve[p]]
support=F(2268000,3220063)*F(prod(inert),prod(p-1 for p in inert))
assert len(inert)==1913 and support<F(7,4)
assert F(7,4)*K7>1
print("SUPPORT",len(inert),"cutoff multiplier strictly below 7/4")
