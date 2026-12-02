"""Independent literal polynomial, square census, and degree-16 sign check."""
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def add(*p):
    z=[0]*max(map(len,p))
    for a in p:
        for i,v in enumerate(a):
            z[i]+=v
    return z

def shift(a,t):
    return [sum(a[j]*comb(j,i)*t**(j-i) for j in range(i,len(a)))
            for i in range(len(a))]

def rem(p,f,n):
    assert f[-1]==1
    p=list(p)+[0]*max(0,len(f)-1-len(p))
    for j in range(len(p)-len(f),-1,-1):
        a=p[j+len(f)-1]%n
        for i,v in enumerate(f):
            p[j+i]-=a*v
    return tuple(x%n for x in p[:len(f)-1])

def bitrem(p,f):
    while p.bit_length()>=f.bit_length():
        p^=f<<(p.bit_length()-f.bit_length())
    return p

def bitmul(a,b):
    v=0
    for i in range(b.bit_length()):
        if b>>i&1:
            v^=a<<i
    return v

def gcd(a,b):
    while b:
        a,b=b,bitrem(a,b)
    return a

def irreducible(f,d):
    x=2
    for j in range(1,d+1):
        x=bitrem(bitmul(x,x),f)
        if j<=d//2 and gcd(x^2,f)!=1:
            return False
    return x==2

# Rebuild the exact sextic from the sum-of-squares identity in #1699.
U=[501228532251972,7584175557,22030,73357241204652567645542560]
V=[1005558538971546,1956284379,2214,-258332181548692548]
W=[6212112102,316809549,79153767]
Z=[6849037377,354927825,161030268]
J=add(mul(U,U),mul(V,V),[0]+add(mul(W,W),mul(Z,Z)))
assert sha256(",".join(map(str,J)).encode()).hexdigest()==(
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a")
assert J[-1]==73357241204652568100409148**2
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
t=5**10
F=mul(G,shift(J,-t))
H=mul([-t,1],F)
Hminus=[-x for x in H]
F0=shift(F,t)[0]
assert F0%32==20 and (-F0//4)%8==3
assert sha256(Path("sources/root/verify.py").read_bytes()).hexdigest()==(
    "32e9cb10cce1d252ee02530762361bf00895a1afef8e69cc5abf48837778ccec")

def evaluate(p,x):
    z=0
    for a in reversed(p):
        z=z*x+a
    return z

def hensel_even(p,prec):
    roots=[0]
    for i in range(1,prec):
        M=1<<i
        roots=[x for r in roots for x in (r,r+M) if evaluate(p,x)%(2*M)==0]
        assert len(roots)==1
    return roots[0]

rho=hensel_even(J,7)
far=hensel_even(J[::-1],7)
assert (rho,far)==(108,112)
assert ((-F0//4)*rho//4)%8==1 and ((-F0//4)*far//16)%8==5
print("literal J hash; near and reciprocal-far roots mod 128",rho,far)

# Same exact mod-16 ball as the proven Newton representative in #1699.
q=[1,246,250,69,164,168,192,243,56,94,62,59,192,76,208,153,205]
p=shift(q,-t)
assert tuple(x%4 for x in p)==(2,0,0,0,0,0,0,0,0,0,2,0,1,1,1,1,1)
B=[1]*5
assert irreducible(31,4) and not any(rem(p,B,4))
assert rem([0]*12+[1],B,2)!=(0,0,0,0)
pos=rem(H,B,4)
neg=rem(Hminus,B,4)
square={rem(mul(s,s),B,4):s for s in product(range(2),repeat=4)}
assert pos not in square and neg in square and any(x%2 for x in pos)
assert rem(H,B,2)==rem(Hminus,B,2)
print("S* unramified quartic positive and negative twist residues",pos,neg)
print("negative-twist square root modulo 2",square[neg])
print("literal positive-twist residue has no square root modulo 4")
print("the contradiction persists throughout the S* ball, already modulo 4")

# Independent count of square images with degrees <=17 in the unramified G ring.
g=(1<<27)|(1<<20)|1
d8=505
d19=0
v=g
while v.bit_length()>=d8.bit_length():
    j=v.bit_length()-d8.bit_length()
    d19|=1<<j
    v^=d8<<j
assert v==0 and irreducible(d8,8) and irreducible(d19,19)
basis={}
for j in range(27):
    v,word=bitrem(1<<(2*j),g),1<<j
    while v and v.bit_length()-1 in basis:
        a,b=basis[v.bit_length()-1]
        v^=a
        word^=b
    assert v
    basis[v.bit_length()-1]=v,word

def inverse(v):
    word=0
    while v:
        a,b=basis[v.bit_length()-1]
        v^=a
        word^=b
    return word

# Each square has at most 27 contributions at a coefficient; six-bit packing
# therefore permits ordinary squaring with no digit carries.
pack=[sum(1<<(6*i) for i in range(27) if inverse(1<<j)>>i&1) for j in range(18)]
rows=[0]*18
encoded=0
prev=0
for n in range(1,1<<18):
    gray=n^(n>>1)
    encoded^=pack[(gray^prev).bit_length()-1]
    prev=gray
    p=encoded**2
    a=[(p>>(6*i))&3 for i in range(53)]
    for i in range(52,26,-1):
        a[i-7]=(a[i-7]+a[i])%4
        a[i-27]=(a[i-27]-(G[0]%4)*a[i])%4
    if any(a[18:27]):
        continue
    assert sum((v&1)<<i for i,v in enumerate(a[:18]))==gray
    rows[max(i for i,x in enumerate(a[:18]) if x)]+=1
running=[sum(rows[:i+1]) for i in range(18)]
assert running==[1,1,3,3,7,7,15,16,32,34,66,72,136,150,291,345,716,1193]
print("independent square-image counts through degree 17",running)
