from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from struct import pack
from sys import argv

src = Path(argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
 "55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae")
prefix, mark, _ = src.decode().partition("\nmods = (32,13,73,53)\n")
assert mark
old = {}
exec(compile(prefix,argv[1],"exec"),old)
for name in "A B d e F E G H L R packets phi exact read products".split():
    globals()[name] = old[name]

P,Q = F[-2:]
f,g = 919,123343105382171675857
assert packets.count((f*g,1))==1
stock = [z for z in packets if z!=(f*g,1)]
X,Y = products(stock[:16]),sorted(products(stock[16:]))
a = exact(G,Q)*P*73*f*X[2729]*Y[56484]
b = exact(A,a)
def sha(x):
    return sha256(format(x,"x").encode()).hexdigest()
assert sha(a)=="1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"

m = 69768
fixed = 2*3*13*73*P*Q
assert (3**m-1)%a==0
z = phi(612)
while (g:=gcd(z,612*fixed))!=1:
    z//=g
K = gcd(b,z*gcd(m//612,pow(z,m.bit_length(),m//612)))
s19 = 3**(m//19)-1

uP = 17591952183003149931266752443874032075057400430379993903025475229606436654461640285512252457
uQ = 845435010245733771493024261866979298219504289305545700998396615559588647727489686779800543
vP,vQ = 2029761836802313,159823905295313
c = gcd(uP,uQ)
wmax = K//c
assert c==17311100994041379933593678112582449914552961480008701511094545420007
assert wmax==2341809409978236125576985

def physical(u,v):
    assert u<=K and b%u==0 and a%v==0 and gcd(u,v)==1
    assert gcd(u*v,fixed)==gcd(u,s19)==1
    aa,bb = exact(a*u,v),exact(b*v,u)
    assert aa*bb==A and L<=aa<=H and bb%13==8*e%13
    U,ok,bad = read(aa)
    assert (U%64,U%3)==(27,2) and not bad
    return U,ok

for u,v,p,tag,rp,rq,digest in (
 (uP,vP,P,998199323,328989257413,15877760961959,
  "6f1f40c6e9ea96b084ca2527c653d63fed597be70b47398675548e1044aa3bd3"),
 (uQ,vQ,Q,4009021531,506990119068,17319933360410,
  "f1cc419db6a8a84b196dbc2168595bbd455a7c60baaaf84607035545fbdb00f3"),
):
    U,ok = physical(u,v)
    assert (U%2**32,U%P**2,U%Q**2,ok)==(tag,rp,rq,(p,))
    assert sha(U)==digest

roots = {P:(445424,510929,305889,650464),
         Q:(65227,5236306,2631673,2669860)}
ori = 8*e*pow(b,-1,13)%13
heads = [r for r in range(1,32,2)
         if (169*pow(a*pow(r,-1,128),2,128)+pow(b*r,2,128)+R)%128
             ==26*27%128]
assert (a&-a)==8 and (b&-b)==2 and a%3
assert (169*a*a+b*b+R)%3==26*2%3
assert (ori,heads)==(8,[1,15,17,31])
menus = {}
for p in (P,Q):
    j = F.index(p)+1
    assert A%p==0 and A%(p*p)
    assert all(h*h%p==(s-R)%p for h,s in zip(roots[p],(-26,-26,26,26)))
    assert all((pow(3,k,p)==1)==bool((i&j).bit_count()%2)
               for i,k in enumerate(E,1))
    menus[p] = [h*pow(b,-1,p)%p if a%p==0
                else 13*a*pow(h,-1,p)%p for h in roots[p]]

def crt(word):
    mod = prod(word)
    terms = [[r*(mod//p)*pow(mod//p,-1,p) for r in rs]
             for p,rs in word.items()]
    return mod,sorted({sum(t)%mod for t in product(*terms)})

def progression(r,mod,lo,hi):
    return range(r+mod*(-(-(lo-r)//mod)),hi+1,mod)

def divisors_of_factors(factors,cap):
    out = [1]
    for p,e0 in factors:
        out = [v*t for i in range(e0+1) for t in (p**i,)
               for v in out if v<=cap//t]
    return sorted(out)

M,words = crt({13:[ori],32:heads}|menus)
assert M==2109176987485984 and len(words)==64
vmax = a*K//L

def clip_num(v,mod,addresses):
    lo,hi = -(-L*v//(a*c)),min(wmax,H*v//(a*c))
    for t in addresses:
        r = v*pow(c*t,-1,mod)%mod
        z = r+mod*((1-r)*pow(mod,-1,19)%19)
        yield from progression(z,19*mod,lo,hi)

# All denominator divisors through the strict one-slot width bound.
Vstar = -(-a*c*19*M//(H-L))-1
assert Vstar==127595110
pr = bytearray(b"\1")*(Vstar+1)
pr[:2] = b"\0\0"
for p in range(2,isqrt(Vstar)+1):
    if pr[p]:
        pr[p*p::p] = b"\0"*((Vstar-p*p)//p+1)
support = []
p = pr.find(b"\1",2)
while p!=-1:
    if fixed%p and c%p and pow(3,gcd(m,p-1),p)==1 and a%p==0:
        x,k = a,0
        while x%p==0:
            x//=p
            k+=1
        support.append((p,k))
    p = pr.find(b"\1",p+1)
del pr
denoms = divisors_of_factors(support,Vstar)
assert len(denoms)==1151
assert sha256(b"".join(pack("<Q",v) for v in denoms)).hexdigest()==(
 "4d07e358cdf484491586bd56ed891aff216d85ad4771b8e36ed6c9b7f89f3ba3")
hits = reduced = 0
for v in denoms:
    for w in clip_num(v,M,words):
        hits+=1
        u = c*w
        if gcd(u,v)!=1:
            continue
        reduced+=1
        assert b%u or gcd(u,s19)!=1
assert (hits,reduced)==(16139,13822)

# All disagreements on numerator support, with arbitrary denominators.
diff = [761,61561,87211,101917,2440513,139537,595081,738721,796177]
assert len(set(diff))==len(diff)
assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in diff)
assert prod(diff)==lcm(uP,uQ)//c
ws = divisors_of_factors([(p,1) for p in diff],wmax)
assert len(ws)==277
nu = hits = 0
for w in ws:
    u = c*w
    if a*u<L:
        continue
    nu+=1
    lo,hi = -(-a*u//H),a*u//L
    for t in words:
        for v in progression(t*u%M,M,lo,hi):
            hits+=1
            assert a%v or gcd(u,v)!=1
assert (nu,hits)==(263,2263)

# Literal P² from the first seed and literal Q² from the second.
p2,q2 = P*P,Q*Q
rP,rQ = vP*pow(uP,-1,p2)%p2,vQ*pow(uQ,-1,q2)%q2
Mlit,lit = crt({13:[ori],32:heads,p2:[rP,-rP],q2:[rQ,-rQ]})
assert len(lit)==16 and 19*Mlit>wmax
vf = [(229,1),(2281,1),(12853,1),(302329,1),(7,1),(19,2),
      (41,1),(457,1),(919,1),(3673,1)]
assert len({q for q,_ in vf})==len(vf)
assert all(all(q%d for d in range(2,isqrt(q)+1)) for q,_ in vf)
assert prod(p**e0 for p,e0 in vf)==lcm(vP,vQ)
denoms = divisors_of_factors(vf,vmax)
assert len(denoms)==921
assert all(not list(clip_num(v,Mlit,lit)) for v in denoms)

u,v = c*1105202519496833,5719049
assert v<=Vstar
U,ok = physical(u,v)
assert (U%2**32,U%13**4,ok)==(2626667867,19347,(29,53))
assert (U*U%P,U*U%Q)==(496703,1661023)
assert sha(U)=="1567aa2b9c456475924f4e859aa305d78f0f4802553fbfe0535758f29d3eb3b2"
print("three bounded exchange obstructions and three literal controls verified")
