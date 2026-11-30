"""Alternate cyclotomic-complement, CRT, height, and exact norm replay."""
from ast import Assign,Name,literal_eval,parse
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,lcm,prod,isqrt
from pathlib import Path

def constants(path,wanted):
    values={}
    for node in parse(Path(path).read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            key=node.targets[0].id
            if key in wanted:
                values[key]=literal_eval(node.value)
    return values

record=constants("sources/1633/verify.py",{"d","q","r","J","C"})
d,q,r,J,C=(record[k] for k in ("d","q","r","J","C"))
predecessor=constants("sources/1549/verify.py",{"P","C","LABELS","PRIMES","c","ps"})
P=(73,1181,29,5501,53,956353,5301533)
assert C==(20748,45220,13260,184756,15708,20020,12540)
if "c" in predecessor:
    assert tuple(predecessor["c"])==C
if "ps" in predecessor:
    assert tuple(predecessor["ps"])==P
inert=(7,11,19,23,31)
def val(n,p):
    assert n
    t=0
    while n%p==0:
        n//=p;t+=1
    return t

assert all(n>1 and all(n%k for k in range(2,isqrt(n)+1)) for n in P+inert+(101,))
for n in (d,q,r):
    assert 101**40<n<101**80 and val(n-1,101)>=40
    assert pow(2,n-1,n)==1 and gcd(pow(2,(n-1)//101,n)-1,n)==1
assert len({d,q,r})==3 and min(d,q,r)>139536
E=lcm(*(4*p*j for p,j in zip(P,(3,5,7,11,13,17,19))),*(p-1 for p in inert))
T=lcm(*((n-1)//2**val(n-1,2) for n in (d,q,r)))
assert gcd(T,E)==1
# Solve via the progression 1+E*k instead of starting with a multiple of T.
s=1+E*((-pow(E,-1,T))%T)
assert s%E==1 and s%T==0 and (s.bit_length(),s%2**32)==(1072,2758276697)
assert pow(3,s,q)==1
assert pow(3,2*s,d)==d-1 and pow(3,8*s,r)==r-1
assert s%4==1 and s>100*46189 and 4717*s>320

@lru_cache(None)
def divisors(n):
    return tuple(sorted({v for k in range(1,isqrt(n)+1) if n%k==0 for v in (k,n//k)}))
@lru_cache(None)
def phi(n):
    return n-sum(phi(k) for k in divisors(n) if k<n)
@lru_cache(None)
def cy3(n):
    # Exact recursion from Z^n-1, independent of the frozen Mobius product.
    a,rem=divmod(3**n-1,prod(cy3(k) for k in divisors(n) if k<n))
    assert rem==0
    return a

M,N,L=46189,11305,34884
minus=set(divisors(2*L))
plus=set(divisors(4*L))-minus
assert set(J)<=minus and 1 not in J and {2,4}<=set(J)
assert 4*L in plus and 16 in plus-{4*L}
assert sum(phi(j) for j in J)==M and 4717+phi(4*L)==M
u0=prod(cy3(j) for j in J)
v0=3**4717*cy3(4*L)
# Independently evaluate quotient polynomials from complementary factor sets.
A0=3**(2*N)*prod(cy3(j) for j in minus-set(J))//2
B0=3**(2*N-4717)*prod(cy3(j) for j in plus-{4*L})//2
b,a=3**M,3**(2*N)
assert 2*A0*u0==b*b-a and 2*B0*v0==b*b+a

# Parity certificates valid for every exponent in the CRT class.
assert val(3-1,2)+val(3+1,2)+val(2*L,2)-1-1==4
assert s%2==1 and val(u0,2)==3
assert pow(3,s,16)==3 and (pow(3,2*M,16)+pow(3,2*N,16))%16==2
assert val(v0,2)==0 and 2*N*s-(4717*s-320)>0
assert all(n%3 for n in (d,q,r,u0))
assert F(3,4)<F(q,d)<F(4,5) and F(3,4)<F(r,3**320)<F(4,5)
assert F(7,10)<F(3,4)*F(99,100) and F(4,5)*F(100,99)<F(9,10)
assert (F(9,10)-F(49,100)/F(9,10))/2<F(1,5)
assert (F(51,100)/F(7,10)-F(7,10))/2<F(1,5)
assert F(29,25)**2<2

def scaled_read(mod):
    assert pow(3,s,mod)==3%mod
    c=F(q,d)
    e=F(r,3**320)
    rr=lambda a:a.numerator*pow(a.denominator,-1,mod)%mod
    x=rr((F(A0,1)/c-u0*c)/2)
    y=rr((F(B0,1)/e-v0*e)/2)
    return (b*b+2*(x*x+y*y))%mod
for i,p in enumerate(P,1):
    U=scaled_read(p*p)
    assert U==1
    row=[(U*U-pow(3,c,p*p))%(p*p) for c in C]
    vals=[val(x,p) for x in row]
    assert vals==[(i&j).bit_count()%2 for j in range(1,8)]
    print("scaled row",p,"valuations","".join(map(str,vals)),"residues",*row)
    if p==53:
        assert (U-a)*pow(2,-1,p)%p==8 and pow(8,26,p)==52
for p in inert:
    assert all((scaled_read(p)**2-pow(3,c,p))%p for c in C)
assert all((1-pow(3,c,3))%3 for c in C)
print("scaled exact CRT index bits and low32",s.bit_length(),s%2**32)

# Check polynomial rectangle identities separately from any specialization.
# Squared real/imaginary coordinates are rebuilt as a signed convolution.
def gaussian_product(z,w):
    x,y=z
    u,v=w
    return (2*(x*u-y*v),2*(x*v+y*u))
def norm(z):
    return sum(x*x for x in z)
for x,y,u,v in ((1,2,3,5),(-11,-7,9,2),(0,1,2,7)):
    first=2*x*u+u*u
    second=2*y*v+v*v
    B=first+second
    label=second-first
    U=B+2*(x*x+y*y)
    for z,w,a0 in (((x,y),(x+u,y+v),B),((x+u,y),(x,y+v),label)):
        assert 2*norm(z)==U-a0 and 2*norm(w)==U+a0
        assert norm(gaussian_product(z,w))==U*U-a0*a0

# Literal s=1: rebuild the chosen factor from the odd cyclic parts.
assert {48,304,432,816,139536}<=plus
w=3**4157*prod(cy3(j)//2**val(cy3(j),2) for j in (48,304,432,816,139536))
wv,rem=divmod((b*b+a)//2,w)
assert rem==0 and (wv-w)%2==0 and (A0-u0)%2==0
x,y=(A0-u0)//2,(wv-w)//2
U=b*b+2*(x*x+y*y)
H,n=25+b**4,25+U*U
assert H<n<2*H and U%53**2==1 and U%3==2 and U%16==11
for z1,z2,m0 in (((x,y),(x+u0,y+w),b*b),((x+u0,y),(x,y+w),a)):
    assert norm(gaussian_product(z1,z2))==n-(25+m0*m0)
row=[(U*U-pow(3,c,53**2))%(53**2) for c in C]
assert [val(j,53) for j in row]==[1,0,1,1,0,1,0]
assert ((U-a)//2)%53==8 and U%2**32==660373851
print("literal p53 residues",*row,"strict ordinary height and two exact coordinate norms")

# Optional Gauss-depth control: compute G's Taylor coefficients directly,
# rather than using the frozen depth table.
from math import comb
t=5**10
A=3**540-3**113+7986363
def G_coeff(i):
    return comb(27,i)*t**(27-i)-(comb(20,i)*t**(20-i) if i<=20 else 0)+(A if i==0 else 0)
g=[G_coeff(i) for i in range(28)]
def profile(f,k):
    m=min(val(x,7)+k*j for j,x in enumerate(f) if x)
    out=[int(bool(x) and val(x,7)+k*j==m)*(x//7**val(x,7) if x else 0)%7 for j,x in enumerate(f)]
    return m,{j:x for j,x in enumerate(out) if x}
assert profile(g,0)[0]==0 and min(profile(g,0)[1])==1 and profile(g,0)[1][1]==5
assert profile(g,1)==(1,{1:5})
assert profile(g,2)==(2,{0:2,1:5})
assert all(profile(g,k)==(2,{0:2}) for k in (3,4,100))
def polyprod(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out
def pairpol(extra):
    j=polyprod([0,0,1,1],[0,0,1,1])
    j[4]+=4
    j[1]+=7**8*(1+extra*extra)
    return polyprod(j,g)
qrs={1,2,4}
def gate(f,k):
    m,res=profile(f,k)
    lo,hi=min(res),max(res)
    if k%2==0:
        return (lo%2==0 or res[lo] in qrs) and (hi%2==0 or res[hi] in qrs)
    if m%2==0:
        # These fixed controls are in the representable norm branch.
        return True
    f={j-1:x for j,x in res.items()}
    assert len(f)==1
    j,c=next(iter(f.items()))
    return j%2==0 and c in qrs
bad,good=pairpol(2),pairpol(0)
assert [gate(bad,k) for k in range(10)]==[True]*3+[False]*7
assert all(gate(good,k) for k in range(10))
print("1634 direct Taylor-depth controls and both cross-depth fixture signs")
