from hashlib import sha256
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
from sys import argv

src = Path(argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae")
prefix, mark, _ = src.decode().partition("\nmods = (32,13,73,53)\n")
assert mark
old = {}
exec(compile(prefix,argv[1],"exec"),old)
for name in "A B d e F E G H L R packets phi divisors exact read products".split():
    globals()[name] = old[name]

P,Q = F[-2:]
f,g = 919,123343105382171675857
assert packets.count((f*g,1))==1
stock = [v for v in packets if v!=(f*g,1)]
X,Y = products(stock[:16]),sorted(products(stock[16:]))
a = exact(G,Q)*P*73*f*X[2729]*Y[56484]
b = exact(A,a)

def hsh(v):
    return sha256(format(v,"x").encode()).hexdigest()

assert hsh(a) == "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"
m = 69768
N = 3**m-1
assert 2*A==3**22610*N

def order_part(n):
    z = phi(n)
    forbidden = n*2*3*13*73*P*Q
    while (q:=gcd(z,forbidden))!=1:
        z//=q
    r = m//n
    return z*gcd(r,pow(z,m.bit_length(),r))

C = {n:gcd(b,order_part(n)) for n in divisors(m)}
K = C[612]

def cap(orders):
    return prod(C[n] for n in orders)

s17 = (17,34,102,323)
s19 = (19,38,114,323)
bigsmall = (19,38,114)
assert {n for n in C if n%17==0 and 1<C[n]<=K} == {
    17,34,102,306,323,408,612}
assert {n for n in C if n%19==0 and 1<C[n]<=K} == {
    19,38,114,152,323,342,456}

# Monotone cover of all numerator order sets below or at the cap.
assert C[306]*C[408]>K
assert a*C[306]*cap(s17)<L
assert a*C[152]*cap(s19)<L
assert C[456]*min(C[152],C[342])>K
assert C[152]*C[342]*min(C[n] for n in bigsmall)>K
assert C[456]*cap(bigsmall)>K

families = [(*s17,408),(*s19,342),(152,323,342)]
families += [(*pair,323,456) for pair in combinations(bigsmall,2)]
assert all(cap(v)<K for v in families)
families.append((612,))

roots = {P:(445424,510929,305889,650464),
         Q:(65227,5236306,2631673,2669860)}
for p in (P,Q):
    j = F.index(p)+1
    assert A%p==0 and A%(p*p)
    assert len(set(roots[p]))==4
    assert all(0<h<p and h*h%p==(s-R)%p
               for h,s in zip(roots[p],(-26,-26,26,26)))
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))

def chart(B0):
    T,J = a*B0,exact(b,B0)
    assert N%T==0 and (T&-T)==8 and (J&-J)==2
    lo,hi = -(-T//H),T//L
    ori = 8*e*pow(J,-1,13)%13
    heads = [r for r in range(1,32,2)
             if (169*pow(T*pow(r,-1,128),2,128)+pow(J*r,2,128)+R)%128
                 ==26*27%128]
    assert (169*T*T+J*J+R)%3==26*2%3 and len(heads)==4
    menus = {
        p: [h*pow(J,-1,p)%p if T%p==0 else 13*T*pow(h,-1,p)%p
            for h in roots[p]]
        for p in (P,Q)
    }
    return T,J,lo,hi,{13:[ori],32:heads},menus

def segments(word,lo,hi):
    mod = prod(word)
    terms = [[r*(mod//q)*pow(mod//q,-1,q)%mod for r in rs]
             for q,rs in word.items()]
    zs = {sum(v)%mod for v in product(*terms)}
    for z in zs:
        l,h = -(-(lo-z)//mod),(hi-z)//mod
        if l<=h:
            yield range(z+l*mod,z+(h+1)*mod,mod)

singles = ((9599883,1731741),(0,0),(20013,3609),
           (422768,76264),(241571,43576),(120786,21788))
joints = ((8,5),(0,0),(0,0),(0,0),(1,7),(0,0),(231,5256877))
for i,orders in enumerate(families):
    T,J,lo,hi,other,menus = chart(cap(orders))
    both = [D for r in segments(other|menus,lo,hi) for D in r]
    gs = [gcd(T,D) for D in both]
    assert (len(both),max(gs,default=0))==joints[i]
    assert all(g<D for g,D in zip(gs,both))
    if i<len(singles):
        for p,want in zip((P,Q),singles[i]):
            n = 0
            for r in segments(other|{p:menus[p]},lo,hi):
                n += len(r)
                for D in r:
                    assert pow(3,m,D)!=1%D
            assert n==want
    print(orders,"joint candidates",len(both),"supported",0,flush=True)

B0 = cap(families[0])
T,J,lo,hi,_,_ = chart(B0)
D = 186898450949035
assert lo<=D<=hi and T%D==0
aa,bb = exact(T,D),J*D
assert aa*bb==A and bb%13==8*e%13
v = exact(D,gcd(D,B0))
assert v==27265 and a%v==0 and v%5==0 and B0%5
U,ok,bad = read(aa)
assert (U%2**32,U%13**4,ok,bad)==(270373595,3831,(29,53),())
assert (U*U%P,U*U%Q)==(360561,3464866)
assert hsh(U)=="3ecc3d44c7ba361b51a7a746aef670aa3b1d338df627bebb1966ae85eb9f4415"
print("common-order obstruction and physical control verified")
