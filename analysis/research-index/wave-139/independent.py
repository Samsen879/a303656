"""Wave 139 independent quartic sieve, dyadic branch checks and posterior controls."""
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
J=get_J(1669)
assert J==get_J(1666)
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
print('1669 roots mod 2^25',small,far,'scaled far quotient mod 8',q)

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

from math import isqrt

for c in (0,2,4):
    E=2**c%8
    near=[]
    remote=[]
    for M,L,B,A in product(range(8),repeat=4):
        if not (E|M|L|B|A)&1:
            continue
        if not square_units([0]+[-(F0//4)*v for v in (E,M,L,B,A)]):
            continue
        if B%2:
            assert B in (3,7) and A%4==0 and L%2==0
            remote.append((M,L,B,A))
        else:
            assert M==3
            near.append((M,L,B,A))
    assert (len(near),len(remote))==((0,0) if c==0 else (4,8))
    print('1669 quartic types c=',c,'near',near,'remote',remote)
    if c==2:
        assert all(v2(poly([4,*a],small))==3 for a in near)

# Normalized curve leading coefficient at the shallow and deep remote roots.
for r in (1,3,5,7):
    for s in (2,3,6,7,8):
        inv=pow(r,-1,8)
        gu=sum(g[i]*pow(2**s*inv,27-i,8) for i in range(28))%8
        if s<=3:
            ju=(sum(J[i]*pow(2**s*inv,5-i,8) for i in range(6))+(J[-1]//2**s)*r)%8
            assert (ju,gu)==((5,5) if s==2 else ((1+2*r)%8,1))
        else:
            ju=(1+sum(J[i]*2**(s*(6-i)-4)*pow(inv,6-i,8) for i in range(6)))%8
            assert (ju,gu)==((5,1) if s==6 else (1,1))

assert g[0]%2 and (J[0]*g[1]+J[1]*g[0])%2
for c in (4,6,8):
    x=2**c*5
    assert (poly(J,x)*poly(g,x)//4)%8==(1 if c==4 else 5)
for B in (3,7):
    for h in (1,3,5,7):
        far_unit=(-B*pow(h,-1,8))%8
        rho_unit=far%8
        # The s=2 normalized unit includes the first relative correction.
        first=(4*B*pow(h*rho_unit,-1,8))%8
        assert (-5*h*rho_unit*(1+first))%8==h
        assert (far_unit==7)==(h==B)
    assert (-3*B)%8 in (3,7)
    for inc in (3,7):
        assert (-5*B*inc)%8!=1
print('1669 curve units and square-class comparisons checked')

# Independent enumeration using joint inverse moment tallies in integers.
ps=(7,19)
def period(b,p):
    return next(k for k in range(1,p) if pow(b,k,p)==1)
I=lcm(*(period(9,p) for p in ps))
D=lcm(*(period(25,p) for p in ps))
joint=Counter()
for i,j in product(range(I),range(D)):
    joint[tuple((pow(9,i,p)+pow(25,j,p))%p for p in ps)]+=1
assert len(joint)==63 and all(x and y for x,y in joint)
wanted=[(Fraction(13981,14364),Fraction(4834369,1439357931)),
        (Fraction(410,399),Fraction(49,15129)),
        (Fraction(1364,1197),Fraction(361,9418761)),
        (Fraction(160,133),Fraction(0))]
for z,want in zip(product(range(2),repeat=2),wanted):
    ranges=[(0,) if d else range(1,p) for d,p in zip(z,ps)]
    coeff=[]
    for x,y in product(*ranges):
        coeff.append(sum(m*(8-7*(x==s))*(20-19*(y==t)) for (s,t),m in joint.items()))
    mean=Fraction(sum(coeff),len(coeff)*I*D*7*19)
    relvar=Fraction(len(coeff)*sum(v*v for v in coeff),sum(coeff)**2)-1
    assert (mean,relvar)==want
    print('1671 independent zero cell',z,mean,relvar)

# Rebuild true Boolean values with inert-valuation parity rather than square pairs.
N=2**18+1
prime=bytearray(b'\x01')*(N+1)
prime[:2]=b'\x00\x00'
for p in range(2,isqrt(N)+1):
    if prime[p]:
        prime[p*p::p]=b'\x00'*((N-p*p)//p+1)
actual=bytearray(b'\x01')*(N+1)
for p in range(3,N+1,4):
    if prime[p]:
        for x in range(p,N+1,p):
            k=0
            m=x
            while m%p==0:
                m//=p
                k+=1
            if k%2:
                actual[x]=0
def powers(base):
    v=1
    while v<N:
        yield v
        v*=base
targets={71:[[493,1502615140],[27,90440025],[83,298583155],[4,14942265]],
         179:[[493,1509168765],[27,85983560],[82,295175270],[5,19923020]]}
labels=[a+b for a,b in product(powers(9),powers(25)) if a+b<N]
for r,want in targets.items():
    counts=[[0,0] for _ in range(4)]
    for n in range(N//2+1,N+1):
        if n%216!=r:
            continue
        report=counts[2*(n%7==0)+(n%19==0)]
        report[0]+=1
        report[1]+=sum(min(N,2*(N-s)) for s in labels if s<n and actual[n-s])
    assert counts==want
    print('1671 independently reconstructed native counts',r,counts)

# Optional #1670 checks using exact quartic matching in the literal parameter.
def conv(a,b):
    coeff=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            coeff[i+j]+=x*y
    return coeff
for scale_,z,a,b,a0,b0,top in (
    (119,0,600,320,642651922246840,95232996819,1734000),
    (901,782,5130,2736,1509241678565230807268500577701466910,
     1448714210346302573535916870300023073,123745176),
    (7,0,40,0,0,Fraction(40,7),6000),
):
    norm=[x+y for x,y in zip(conv([a0,a],[a0,a]),conv([b0,b],[b0,b]))]
    factor=[11*x+100*y for x,y in zip(norm,conv([z,scale_],[z,scale_]))]
    factor[0]+=18
    f=conv(norm,factor)
    f[0]-=4
    assert f[4]==top**2
    linear=Fraction(f[3],2*top)
    constant=(f[2]-linear**2)/(2*top)
    residual=[x-y for x,y in zip(f,conv([constant,linear,top],[constant,linear,top]))]
    assert residual[2:]==[0]*3
    if scale_==7:
        assert residual[:2]==[Fraction(-27796,225),0]
    else:
        r=-residual[0]/residual[1]
        assert r<0 and r.denominator!=1
    print('1670 original-parametric residual checked',scale_)
