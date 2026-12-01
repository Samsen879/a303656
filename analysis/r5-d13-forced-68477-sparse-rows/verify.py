from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv

src = Path(argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae")
prefix, mark, _ = src.decode().partition("\nmods = (32,13,73,53)\n")
assert mark
old = {}
exec(compile(prefix,argv[1],"exec"),old)
for name in "F E A B G L H R e packets exact read products".split():
    globals()[name] = old[name]

P,Q = F[-2:]
q = 68477
f,g = 919,123343105382171675857
assert packets.count((f*g,1)) == 1
rest = [x for x in packets if x != (f*g,1)]
X,Y = products(rest[:16]),sorted(products(rest[16:]))
a = exact(G,Q)*P*73*f*X[2729]*Y[56484]
b = exact(A,a)
assert sha256(format(a,"x").encode()).hexdigest() == (
    "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae")
assert all(q%p for p in range(2,isqrt(q)+1))
assert b%q==0 and b%(q*q) and a%q
assert pow(3,1292,q)==1
assert all(pow(3,1292//p,q)!=1 for p in (2,17,19))

pr = bytearray(b"\1")*65537
pr[:2] = b"\0\0"
for p in range(2,257):
    if pr[p]:
        pr[p*p::p] = b"\0"*((65536-p*p)//p+1)

def val(x,p):
    k = 0
    while x%p==0:
        x//=p
        k+=1
    return k

atoms = [(p,val(a,p),val(b,p)) for p in range(5,65537)
         if pr[p] and p not in (13,73,P,Q) and pow(3,69768,p)==1]
assert len(atoms)==46
S = [p for p,i,j in atoms for _ in range(i+j)]
assert len(S)==47
cap = q*prod(p**j for p,i,j in atoms)
T,J = a*cap,exact(b,cap)
full = prod(S)
assert T%full==0 and gcd(full,2*3*13*73*q*P*Q)==1
assert (T&-T)==8 and (J&-J)==2
lo,hi = -(-T//H),T//L
assert (lo,hi)==(258373953504203332219950229,681935595391837320926441720)
assert prod(S[:14])<=hi<prod(S[:15])

ori = 8*e*pow(J,-1,13)%13
assert ori==3
assert (169*T*T+J*J+R)%3==26*2%3
for r in range(1,32,2):
    z = 169*pow(T*pow(r,-1,128),2,128)+pow(J*r,2,128)+R
    assert (z%128==26*27%128)==(r*r%32==9)

def fq(x,p):
    return exact(pow(x,p-1,p*p)-1,p)%p

tables_expected = {
 P:{645741:[342722,493160,543374,744516],
    886987:[149384,163398,638426,658162]},
 Q:{1693419:[2634518,2680587,3862750,5247675],
    3295143:[1956846,2048384,2782292,3920401]},
}
menus = {}
for p in (P,Q):
    m = p*p
    j = F.index(p)+1
    assert A%p==0 and A%m
    def square(s):
        z = (J*J*s if T%p==0 else 169*T*T*pow(s,-1,m))+R
        return pow(z*pow(26,-1,m)%m,2,m)
    bases = []
    for sign in (-26,26):
        h = (sign-R)%p
        s = (h*pow(J*J,-1,p) if T%p==0
             else 169*T*T*pow(h,-1,p))%p
        assert s and square(s)%p==1
        bases.append(s)
    menus[p] = sorted(set(bases))
    bad = {}
    for s in menus[p]:
        z = square(s)
        slope = exact((square(s+p)-z)%m,p)
        sums = []
        for i,t in enumerate(E,1):
            v = pow(3,t,m)
            assert (v%p==1)==bool((i&j).bit_count()%2)
            if v%p==1:
                k = exact((v-z)%m,p)*pow(slope,-1,p)%p
                sums.append((fq(s,p)-k*pow(s,-1,p))*pow(2,-1,p)%p)
        assert len(set(sums))==4
        bad[s] = sorted(sums)
    assert bad==tables_expected[p]

M0 = 32*P*Q
M = 13*M0
inv13 = pow(M0,-1,13)
def key(x):
    z = x*x%M0
    return z+M0*((x-z)*inv13%13)

mods = (13,32,P,Q)
words = sorted(sum(r*(M//p)*pow(M//p,-1,p) for r,p in zip(rr,mods))%M
               for rr in product((ori,),(9,),menus[P],menus[Q]))
assert words==[152186456380169,695934922780841,1433621162545705,1977369628946377]

# A factor occurrence is indexed separately, including the two copies of 19.
# Splitting by index into sorted halves preserves every genuine product.
fw = [key(p) for p in S]
rv = [pow(v,-1,M) for v in fw]
tables = [{} for _ in range(7)]
cut = isqrt(hi)

def left(start,k,d,z):
    tables[k].setdefault(z,set()).add((d,start))
    if k<6:
        for i in range(start,len(S)):
            n = d*S[i]
            if n>cut:
                break
            left(i+1,k+1,n,z*fw[i]%M)

left(0,0,1,1)
assert [sum(map(len,v.values())) for v in tables]==[
    1,47,1038,15074,88990,149459,85052]

stream = Counter()
def right(start,k,d,w,first):
    if d*d>=lo:
        stream[k]+=1
        for z in words:
            r = z*w%M
            for j in (k-1,k):
                if j>=0:
                    for x,last in tables[j].get(r,()):
                        assert not (last<=first and lo<=d*x<=hi)
    if k<6:
        for i in range(start,len(S)):
            n = d*S[i]
            if n>hi:
                break
            right(i+1,k+1,n,w*rv[i]%M,i if k==0 else first)

right(0,0,1,1,len(S))
assert dict(stream)=={3:261,4:83502,5:1368628,6:10642012}

def tail(start,k,d,ps):
    if k==0:
        if lo<=d:
            yield d,ps
        return
    for i in range(start,len(S)-k+1):
        if d*prod(S[i:i+k])>hi:
            break
        if i>start and S[i]==S[i-1]:
            continue
        yield from tail(i+1,k-1,d*S[i],ps+(S[i],))

for k,want in ((13,78809),(14,85)):
    n = 0
    common = None
    for D,ps in tail(0,k,1,()):
        n+=1
        assert D<=hi and key(D) not in words
        if k==14:
            c = Counter(ps)
            common = c if common is None else common&c
    assert n==want
    if k==14:
        assert common==Counter((5,7,19,19,37,41,103,109,137))

D = 277326818185287563283038035
assert lo<=D<=hi and full%D==0 and D%q
aa,bb = exact(T,D),J*D
assert aa*bb==A and bb%13==8*e%13 and aa%q==0
U,ok,bad = read(aa)
assert (U%2**32,U%13**4,ok,bad)==(3127792411,17839,(29,53),())
assert (U*U%P,U*U%Q)==(431431,4002503)
assert sha256(format(U,"x").encode()).hexdigest()==(
    "3da575ead62f87d2194a6f0d6f92c835a5a4b3990d3f3467a39958aa1c144a49")
print("forced 68477 branch and physical control verified")
