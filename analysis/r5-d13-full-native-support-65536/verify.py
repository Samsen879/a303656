from bisect import bisect_left, bisect_right
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv

path = Path(argv[1])
prefix, marker, _ = path.read_text().partition("\nmods = (32,13,73,53)\n")
assert marker
old = {}
exec(compile(prefix,str(path),"exec"),old)
for name in "A B C S d e F E I G H L V R packets exact row read".split():
    globals()[name] = old[name]

P,Q = F[-2:]
f,g = 919,123343105382171675857
assert packets.count((f*g,1)) == 1
rest = [v for v in packets if v!=(f*g,1)]

def products(block,bound=None):
    out = [1]
    for p,n in block:
        out = [x*w for j in range(n+1) for w in (p**j,) for x in out
               if bound is None or x<=bound//w]
    return sorted(out)

# The left source list uses the predecessor's unsorted mixed-radix order.
def mixed(block):
    out = [1]
    for p,n in block:
        out = [x*p**j for j in range(n+1) for x in out]
    return out

a = exact(G,Q)*P*73*f*mixed(rest[:16])[2729]*products(rest[16:])[56484]
b = exact(A,a)

def hsh(v):
    return sha256(format(v,"x").encode()).hexdigest()

assert hsh(a) == "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"
assert 2*A == 3**22610*(3**69768-1)

end = 68477
pr = bytearray(b"\1")*(end+1)
pr[:2] = b"\0\0"
for p in range(2,isqrt(end)+1):
    if pr[p]:
        pr[p*p::p] = b"\0"*((end-p*p)//p+1)

def val(x,p):
    q = 0
    while x%p==0:
        x//=p
        q+=1
    return q

stock = []
for p in range(2,end+1):
    if pr[p] and p not in (2,3,13,73,P,Q) and pow(3,69768,p)==1:
        i,j = val(a,p),val(b,p)
        if i+j:
            stock.append((p,i,j))
assert [(p,i,j) for p,i,j in stock if p>65536] == [(68477,0,1)]
stock = [(p,i,j) for p,i,j in stock if p<=65536]
assert len(stock)==46
assert prod(i+j+1 for p,i,j in stock)==105553116266496

cap = prod(p**j for p,i,j in stock)
top,bc = a*cap,exact(b,cap)
atoms = [(p,i+j) for p,i,j in stock]
full = prod(p**n for p,n in atoms)
assert top%full==0 and gcd(full,2*3*13*73*P*Q)==1
assert (top&-top)==8 and (bc&-bc)==2
lo,hi = -(-top//H),top//L
assert (lo,hi)==(3773149429796914762913,9958607932471301618447)

X,Y = products(atoms[::2],hi),products(atoms[1::2],hi)
assert (len(X),len(Y))==(341718,211148)
for xs,want in zip((X,Y),(
    "d6a3fc0e74fbe91af2336ff55cae56850c0004c58c85408bbd2efa7727d4224a",
    "e8518809604578372665184cd8a03b903b6e656a28576d50841596f330b55a28",
)):
    assert sha256(b"".join(x.to_bytes(16,"little") for x in xs)).hexdigest()==want

bounds = [(x,bisect_left(Y,-(-lo//x)),bisect_right(Y,hi//x)) for x in X]
assert sum(max(0,h-l) for x,l,h in bounds)==12288625

def join(word):
    m = prod(word)
    terms = [[r*(m//q)*pow(m//q,-1,q)%m for r in rs] for q,rs in word.items()]
    zs = sorted({sum(v)%m for v in product(*terms)})
    by = {}
    for j,y in enumerate(Y):
        by.setdefault(y%m,[]).append(j)
    for x,l,h in bounds:
        if l>=h:
            continue
        u = pow(x,-1,m)
        for z in zs:
            inds = by.get(z*u%m,())
            for j in inds[bisect_left(inds,l):bisect_left(inds,h)]:
                yield x*Y[j]

ori = 8*e*pow(bc,-1,13)%13
heads = [r for r in range(1,32,2)
         if (169*pow(top*pow(r,-1,128),2,128)+pow(bc*r,2,128)+R)%128
             ==26*27%128]
assert (ori,heads)==(7,[1,15,17,31])
assert (169*top**2+bc**2+R)%3==26*2%3

roots = {P:(445424,510929,305889,650464),
         Q:(65227,5236306,2631673,2669860)}
menu = {}
for p in (P,Q):
    j = F.index(p)+1
    assert A%p==0 and A%(p*p) and len(set(roots[p]))==4
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    assert all(h*h%p==(s-R)%p for h,s in zip(roots[p],(-26,-26,26,26)))
    menu[p] = {h*pow(bc,-1,p)%p if top%p==0 else 13*top*pow(h,-1,p)%p
               for h in roots[p]}

for p,want in ((P,(52,4,0)),(Q,(13,1,0))):
    hits = list(join({p:sorted(menu[p])}))
    oriented = [D for D in hits if D%13==ori]
    assert (len(hits),len(oriented),sum(D%32 in heads for D in oriented))==want
    if p==P:
        assert all(D%Q not in menu[Q] for D in hits)

exps = dict(atoms)
def packet(p,k):
    m = p**k
    return (p,m,[exact(top,p**v)%m for v in range(exps.get(p,0)+1)],
            bc%m,pow(26,-1,m),R%m)

def modular_U(D,pk):
    p,m,nums,v,inv,r = pk
    j = 0
    w = D
    while w%p==0:
        j+=1
        w//=p
    aa = nums[j]*pow(w,-1,m)%m
    return (169*aa*aa+(v*D%m)**2+r)*inv%m

inert = [(packet(p,1),{pow(3,t,p) for t in E}) for p in I]
small = [(packet(p,2),[(pow(3,t,p*p),bool((i&j).bit_count()%2))
                      for i,t in enumerate(E,1)]) for j,p in enumerate(F[:5],1)]
hist = Counter()
n = 0
four = []
for D in join({13:(ori,),32:heads}):
    n+=1
    if any(modular_U(D,pk)**2%pk[0] in forbidden for pk,forbidden in inert):
        continue
    ok = []
    for pk,ts in small:
        p,m = pk[:2]
        z = modular_U(D,pk)**2
        if all(w and (w%p==0)==need for v,need in ts for w in [(z-v)%m]):
            ok.append(p)
    hist[len(ok)]+=1
    if len(ok)>=4:
        four.append((D,tuple(ok)))
assert n==255346
assert [hist[j] for j in range(6)]==[75276,32890,3042,74,1,0]
assert four==[(4477416169557186085055,(73,1181,29,53))]

D,ok = four[0]
assert D//gcd(D,cap)==355962773869465
U,got,bad = read(exact(top,D))
assert (U%2**32,U%13**4,got,bad)==(2954420571,8049,ok,())
assert (U*U%P,U*U%Q)==(348886,2609180)
assert hsh(U)=="ff62bef8413959fc65f0b95f27cf67cd7c6e65274b0031f894667ffc55f69e76"

D = 7608909520844158032487
assert full%D==0 and lo<=D<=hi and D%P in menu[P]
aa,bb = exact(top,D),bc*D
assert aa*bb==A and d*e==S and bb%13==8*e%13
x = exact(3*bb+2*e-13*(3*aa+2*d),26)
y = exact(-2*bb+3*e-13*(-2*aa+3*d),26)
U = B+2*(x*x+y*y)
t,v = 2*x+3*aa+2*d,2*y-2*aa+3*d
assert (3*t-2*v,2*t+3*v)==(bb,e)
norms = (x*x+y*y,(x+3*aa)**2+(y-2*aa)**2,
         (x+2*d)**2+(y+3*d)**2,
         (x+3*aa+2*d)**2+(y-2*aa+3*d)**2)
assert tuple(2*q for q in norms)==(U-B,U-C,U+C,U+B)
assert 26*U==169*aa*aa+bb*bb+R and B<U<=V
assert (U%64,U%3,U%2**32)==(59,2,4172498363)
assert tuple(p for j,p in enumerate(F,1) if row(U,j,p))==(P,)
assert all((U*U-pow(3,t,p))%p for p in I for t in E)
assert hsh(U)=="5ff24c295a288bb2bc5a196fbbd1aa56c767eee7aadc49040bf3ac70d49c11e8"
print("full support, exact rows, and literal controls verified")
