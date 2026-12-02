"""Wave 138 independent unramified square tests, dyadic roots, and local moments."""
from ast import Assign, Name, literal_eval, parse
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path

def get_J(pr):
    return next(literal_eval(node.value)
                for node in parse(Path(f'sources/{pr}/check.py').read_text()).body
                if isinstance(node,Assign)
                if any(isinstance(k,Name) and k.id=='J' for k in node.targets))
J=get_J(1666)
assert J==get_J(1658)
t=5**10
g=[comb(27,k)*t**(27-k)-(comb(20,k)*t**(20-k) if k<=20 else 0) for k in range(28)]
g[0]+=3**540-3**113+7986363
F0=J[0]*g[0]
assert F0%32==20 and J[-1]%128==16 and J[-2]%8==1 and g[-2]%2
def poly(f,x):
    z=0
    for c in reversed(f):
        z=x*z+c
    return z
def v2(x):
    return (x&-x).bit_length()-1 if x else 10**6
def lift(f,start,bits,target=25):
    k=start
    assert poly(f,k)%2**bits==0
    assert poly([i*v for i,v in enumerate(f) if i],k)%2
    for e in range(bits,target):
        if poly(f,k)%2**(e+1):
            k+=2**e
        assert poly(f,k)%2**(e+1)==0
    return k
small=lift(J,12,5)
ji=[x*2**(20-4*i) if i<6 else x//16 for i,x in enumerate(J)]
assert [x%8 for x in ji]==[0,0,0,0,0,1,1]
far=lift(ji,7,3)
q=[0]*6
q[-1]=ji[-1]%8
for i in range(4,-1,-1):
    q[i]=(ji[i+1]+far*q[i+1])%8
assert q==[0,0,0,0,0,1]
print('1666 roots mod 2^25',small,far,'scaled far quotient mod 8',q)

def bits(f):
    return sum((x&1)<<i for i,x in enumerate(f))
def brem(x,f):
    while x.bit_length()>=f.bit_length():
        x^=f<<(x.bit_length()-f.bit_length())
    return x
def bdiv(x,f):
    q=0
    while x.bit_length()>=f.bit_length():
        k=x.bit_length()-f.bit_length()
        q^=1<<k
        x^=f<<k
    assert not x
    return q
def bmul(a,b,f):
    ans=0
    while b:
        if b&1:
            ans^=a
        a<<=1
        b>>=1
    return brem(ans,f)
def bpow(a,n,f):
    q=1
    while n:
        if n&1:
            q=bmul(q,a,f)
        a=bmul(a,a,f)
        n>>=1
    return q
def bgcd(a,b):
    while b:
        a,b=b,brem(a,b)
    return a
def irred(f):
    d=f.bit_length()-1
    assert bpow(2,1<<d,f)==2
    for p in range(2,d+1):
        if d%p==0 and all(p%q for q in range(2,p)):
            assert bgcd(f,bpow(2,1<<(d//p),f)^2)==1

g2=bits(g)
f8=next(d for d in range(1<<8,1<<9) if not brem(g2,d))
f19=bdiv(g2,f8)
assert (f8.bit_length()-1,f19.bit_length()-1)==(8,19)
irred(f8)
irred(f19)

def reduce_mod(f,m):
    f=[c%m for c in f]+[0]*max(0,27-len(f))
    for k in range(len(f)-1,26,-1):
        if f[k]:
            f[k-27:k]=[(a-f[k]*b)%m for a,b in zip(f[k-27:k],g)]
    return f[:27]
def sq(f):
    return [sum(f[i]*f[k-i] for i in range(max(0,k-len(f)+1),min(k+1,len(f))))
            for k in range(2*len(f)-1)]
def trace(x,f):
    result=0
    for _ in range(f.bit_length()-1):
        result^=x
        x=bmul(x,x,f)
    assert result in (0,1)
    return result

roots={}
def square_units(f):
    f=reduce_mod(f,8)
    mod2=bits(f)
    assert all(brem(mod2,p) for p in (f8,f19))
    if mod2 not in roots:
        # Frobenius order divides lcm(8,19); invert squaring in the product.
        modroot=bpow(mod2,1<<(lcm(8,19)-1),g2)
        root=[(modroot>>j)&1 for j in range(27)]
        roots[mod2]=reduce_mod(sq(root),8)
    diff=[x-y for x,y in zip(f,roots[mod2])]
    if any(x%4 for x in diff):
        return False
    b=bits([x//4 for x in diff])
    for p in (f8,f19):
        m=p.bit_length()-1
        w2=brem(mod2,p)
        # Solve t^2+w*t=b by dividing by w^2. Artin-Schreier image
        # is precisely the trace-zero subspace in each residue field.
        if trace(bmul(brem(b,p),bpow(w2,(1<<m)-2,p),p),p):
            return False
    return True

assert not square_units([0,-F0//4])  # identity class, degree zero
for r in (1,2,3):
    for c in (0,2,4):
        observed=set()
        expected=set()
        for z in (1,3,5,7):
            E=(2**c*z)%8
            for terms in product(range(8),repeat=r):
                if not any(x%2 for x in (E,*terms)):
                    continue
                coeff=(-F0//4 if r==2 else -1)*pow(z,-1,8)
                f=[coeff*x for x in (E,*terms)]
                if square_units(([0] if r==2 else [])+f):
                    observed.add((z,terms))
            if r==2 and c:
                expected.add((z,(3*z%8,4 if c==2 else 0)))
            if r==3 and c:
                for a in (0,4):
                    expected.add((z,(4-a if c==2 else a,(-z)%8,a)))
        assert observed==expected
        print('1666 Artin-Schreier check',r,c,len(observed))

# Audit finite unit normalizations in the remote root proof independently.
for r in (1,3,5,7):
    for s in (2,3,*range(7,11)):
        # J/d^5 for s=2,3; J/(K^2 d^6) otherwise.
        if s<=3:
            j=(sum(J[i]*pow(2**s*pow(r,-1,8),5-i,8) for i in range(6))
                +(J[6]//2**s)*r)%8
        else:
            j=(1+sum(J[i]*(2**(s*(6-i)-4))*pow(r,-(6-i),8) for i in range(6)))%8
        gv=sum(g[i]*pow(2**s*pow(r,-1,8),27-i,8) for i in range(28))%8
        if s==2:
            assert j==gv==5
            assert (-r*j*gv)%8==(-r)%8
        elif s==3:
            assert j%2 and gv==1
        else:
            assert j==gv==1
for z in (1,3,5,7):
    assert (-5*3*z*pow(z,-1,8))%8==1
    assert (z*pow(z,-1,8))%8==1
    for h in (1,3,5,7):
        assert (5*h*pow(z,-1,8))%8==1 if h%8==5*z%8 else (5*h*pow(z,-1,8))%8!=1
print('1666 normalized deep leading units and degree-zero negative checked')

# Alternate convolution of complete joint index cycles at 7*23.
m=161
def cycle(g,m):
    seq=[1]
    while seq[-1]*g %m!=1:
        seq.append(seq[-1]*g%m)
    return seq
aa,bb=cycle(9,m),cycle(5,m)
period=lcm(len(bb),18)
unweighted=Counter(bb[d%len(bb)] for d in range(period))
weighted=Counter()
for d in range(period):
    res=(17-pow(5,d,27))%27
    weighted[bb[d%len(bb)]]+=1 if not res else 4 if res%3 or res%9==0 else 0
def collision(hist,m0):
    out=Counter()
    for x,z in hist.items():
        for y in aa:
            out[(x+y)%m0]+=z
    return Fraction(sum(x*x for x in out.values()),sum(out.values())**2)
assert collision(unweighted,m)==Fraction(235,35937)<=Fraction(1,len(aa))
assert [collision(weighted,q) for q in (7,23,m)]==[Fraction(113,675),Fraction(1477,33275),Fraction(6749,898425)]
print('1664 independent joint collision',len(aa),period,collision(weighted,m))
for p in (7,11,23):
    for k in range(1,4):
        pk=p**k
        u=[]
        for x in range(pk):
            if not x:
                u.append(Fraction(1,p)-1 if k%2 else Fraction(0))
            else:
                j=0
                while x%p==0:
                    x//=p
                    j+=1
                u.append(Fraction(1,p) if j%2==0 else Fraction(-1))
        assert sum(u)==0
        assert sum(x*x for x in u)/pk==Fraction(1,p)-Fraction(1,p**(k+1))
        assert sum(a*b for a,b in zip(u,u[1:]+u[:1]))/pk==-Fraction(1,p*p)
        assert sum(a*b for a,b in zip(u,u[p:]+u[:p]))/pk<=Fraction(1,p)
    coeffs=[]
    for d in range(9*(p-1)):
        res=(17-pow(5,d,27))%27
        coeffs.append(1 if not res else 4 if res%3 or not res%9 else 0)
    assert sum(coeffs)*(p-1)//2==45*(p-1)**2//4
    assert (45*(p-1)**2//4)%p
print('1664 three primes, three depths, and integer mass nonuniformity controls')
