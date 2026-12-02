"""Independent exact arithmetic for the Wave 133 proofs."""
from ast import Assign, Name, literal_eval, parse
from collections import Counter
from hashlib import sha256
from math import comb, gcd, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def literals(pr, file, names):
    tree = parse((ROOT / 'sources' / str(pr) / file).read_text())
    return {target.id: literal_eval(node.value)
            for node in tree.body if isinstance(node, Assign)
            for target in node.targets if isinstance(target, Name) and target.id in names}

def convolution(a, b):
    return [sum(a[i] * b[n-i] for i in range(max(0, n-len(b)+1), min(len(a), n+1)))
            for n in range(len(a)+len(b)-1)]

def homogeneous(f, a, b, mod):
    n = len(f)-1
    return sum(c*pow(a,i,mod)*pow(b,n-i,mod) for i,c in enumerate(f)) % mod

def remainder(a, b, p):
    a = [v % p for v in a]
    while a and len(a) >= len(b):
        scale = a[-1] * pow(b[-1], -1, p) % p
        i = len(a)-len(b)
        a[i:] = [(x-scale*y) % p for x,y in zip(a[i:], b)]
        while a and not a[-1]:
            a.pop()
    return a

def order_at_p(a, p):
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v

fixture = literals(1638, 'verify.py', set('UV WZ PQD'.replace(' ', '')))
assert {k:fixture[k] for k in 'UVWZ'} == literals(1642, 'verify.py', set('UVWZ'))
U,V,W,Z,P,Q,D = (fixture[k] for k in 'UVWZPQD')
J = [0]*7
for f,shift in ((U,0),(V,0),(W,1),(Z,1)):
    for i,a in enumerate(convolution(f,f)):
        J[i+shift] += a
assert sha256(','.join(map(str,J)).encode()).hexdigest() == '49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a'
t = 5**10
g = [comb(27,i)*t**(27-i) - (comb(20,i)*t**(20-i) if i <= 20 else 0)
     for i in range(28)]
g[0] += 3**540-3**113+7986363
F = convolution(J,g)
branch = [0] + [-c for c in F]
assert len(branch) == 35 and branch[-1] % 11
a,b = branch, [(i*c)%11 for i,c in enumerate(branch) if i]
euclid = [len(a)-1,len(b)-1]
while b:
    a,b = b,remainder(a,b,11)
    if b:
        euclid.append(len(b)-1)
assert len(a) == 1
N,der = g[:2]
C,rem = divmod(N,441*39929)
assert rem == 0 and C.bit_length() == 832 and gcd(N,der)==1
assert gcd(C,2*3*7*39929)==1 and gcd(C,J[0])==1
assert 100**2+173**2==39929 and 21**2==441
assert gcd(U[0],V[0])==2*21**8
k = isqrt(J[-1])
assert k*k==J[-1] and gcd(U[-1],V[-1])==4*863
print('same J; branch-polynomial Euclid degrees mod 11:', *euclid)

# Direct projective Hensel, including nonintegral rational scalars at 2.
gx = [3**540-3**113+7986363]+[0]*26+[1]
gx[20] = -1
mod = 2048
Jx = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7)) for i in range(7)]
hist = Counter()
for a,b in [(a,1) for a in range(mod)] + [(1,b) for b in range(0,mod,2)]:
    dh = (a-t*b)%mod
    Ph,Qh,Dh = [homogeneous(f,a,b,mod) for f in (P,Q,D)]
    Fh = homogeneous(Jx,a,b,mod)*homogeneous(gx,a,b,mod)
    assert (b*(Ph**2+Qh**2)+dh*Dh**2-Fh)%mod==0
    votes = [(z & -z).bit_length()-1 for z in (b*Ph,b*Qh,dh*Dh) if z%mod]
    hist[min(votes)] += 1
assert hist == {0:1024,1:1536,2:512}
print('2-adic projective derivative valuations 1,2,3:', *[hist[v] for v in range(3)])

for p,derivative,constant in ((3,1,1),(7,5,2)):
    assert order_at_p(N,p)==2 and (N//p**2)%p==constant and der%p==derivative
    square = {x*x%p for x in range(1,p)}
    assert k%p and constant in square
    assert all(f[0]%p**8==f[1]%p**5==0 for f in (U,V))
    assert ((U[0]//p**8)**2+(V[0]//p**8)**2)%p in square
    assert derivative*(U[2]**2+V[2]**2)%p in square
    assert all(v%p**4==0 for f in (W,Z) for v in f)
    assert ((W[0]//p**4)**2+(Z[0]//p**4)**2)%p in square

p=863
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert N%p and order_at_p(k,p)==1
assert (W[-1]**2+Z[-1]**2)%p
for depth,expected in ((1,1),(3,2),(5,2)):
    for u in range(1,p):
        assert order_at_p(homogeneous(J,u,p**depth,p**3),p)==expected
        assert homogeneous(g,u,p**depth,p) == pow(u,27,p)
print('863: 862 units each at depths -1,-3,-5; total valuations -32,-97,-163')

# Verify the positive norm identity by coefficient arithmetic. Confirm the
# negative fixture gives a nonsquare unit after removing one factor of 7.
control = [1,1]
Fplus = [49,1,2,1]
assert [49] + convolution(control,control) == Fplus
y_square = [0]+[-c for c in Fplus]
imaginary_square = [0,0]+convolution(control,control)
assert [y_square[i]+imaginary_square[i] for i in range(5)]==[0,-49,0,0,0]
assert (49+5*7+7**3)//7%7==5 and pow(5,3,7)==6
print('degree-4 positive norm identity and negative d=7 verified')

# Optional #1641. Enumerate through the original complementary factor.
pars=literals(1641,'frozen_orbit.py',{'R','M','K','T'})
mod=131
def pell_mod(exponent, modulus):
    def multiply(a,b):
        x,y=a
        z,w=b
        return ((x*z+250*y*w)%modulus,(x*w+y*z)%modulus)
    base=(39480499,2496966)
    result=(1,0)
    for bit in bin(exponent)[2:]:
        result=multiply(result,result)
        if bit=='1':
            result=multiply(result,base)
    return result
R,M,K,T=(pars[key] for key in ('R','M','K','T'))
step=6513005139480
assert pell_mod(2*(R+M*K),mod)==pell_mod(2*M*T*step,mod)==(1,0)
w=2552059
scale=1276000*w
assert pell_mod(2*M*T*step,scale)==(1,0)
assert gcd(5*pell_mod(2*(R+M*K),w)[1],w)==1
classes={}
for j in range(13):
    wj=pow(w,1+448000*j,mod)
    for r in range(mod):
        if (18+11*((5*scale*r)**2+wj**2))%mod==0:
            classes.setdefault(j,[]).append(r)
assert classes=={0:[1,130],1:[18,113],4:[55,76],5:[5,126],8:[61,70]}
assert pow(w,448000,mod)==39 and pow(39,13,mod)==1
z=pell_mod(12,10**150)[1]
assert z>0
for r, target in ((1,115),(4,84)):
    x=5*(z+scale*r)
    norm=x*x+w*w
    E=100*z*z+18+11*norm
    value=4*(norm*E-4)
    assert gcd(x,w)==1 and 54*(2+scale*r)*w*w<z
    assert value%mod==target and isqrt(value)**2!=value
print('1641 terminal classes:', classes, '; both literal controls nonsquare')
