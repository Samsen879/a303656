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
for name in "A B C S d e F E I G L H V R packets phi exact row read products".split():
    globals()[name] = old[name]

P,Q = F[-2:]
f,g = 919,123343105382171675857
assert packets.count((f*g,1)) == 1
stock = [item for item in packets if item != (f*g,1)]
X,Y = products(stock[:16]),sorted(products(stock[16:]))
a = exact(G,Q)*P*73*f*X[2729]*Y[56484]
b = exact(A,a)

def sha(x):
    return sha256(format(x,"x").encode()).hexdigest()

assert sha(a) == "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"
m = 69768
fixed = 2*3*13*73*P*Q
assert 2*A==3**22610*(3**m-1)

def available(n):
    z = phi(n)
    while (g:=gcd(z,n*fixed))!=1:
        z//=g
    r = m//n
    return gcd(b,z*gcd(r,pow(z,m.bit_length(),r)))

K = available(612)
assert K == 40539299204929700829716413739437605208781223872263004253247958499013899438750485160700494721
q = 68477
assert all(q%p for p in range(2,isqrt(q)+1))
assert pow(3,1292,q)==1
assert all(pow(3,1292//p,q)!=1 for p in (2,17,19))
assert b%q==0 and b%(q*q) and a%q and available(1292)>K

roots = {P:(445424,510929,305889,650464),
         Q:(65227,5236306,2631673,2669860)}
ori = 8*e*pow(b,-1,13)%13
heads = [r for r in range(1,32,2)
         if (169*pow(a*pow(r,-1,128),2,128)+pow(b*r,2,128)+R)%128
             ==26*27%128]
assert (a&-a)==8 and (b&-b)==2
assert (169*a*a+b*b+R)%3==26*2%3
assert (ori,heads)==(8,[1,15,17,31])

menus = {}
for p in (P,Q):
    j = F.index(p)+1
    assert A%p==0 and A%(p*p) and len(set(roots[p]))==4
    assert all(h*h%p==(s-R)%p for h,s in zip(roots[p],(-26,-26,26,26)))
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    menus[p] = [h*pow(b,-1,p)%p if a%p==0 else 13*a*pow(h,-1,p)%p
                for h in roots[p]]
mods = {13:[ori],32:heads}|menus
M = prod(mods)
words = sorted({sum(x*(M//p)*pow(M//p,-1,p) for p,x in zip(mods,z))%M
                for z in product(*mods.values())})
assert M==2109176987485984 and len(words)==64
assert a*K//L==12223254288402483
assert a*K*(H-L)<4*L*H*M

def joint_denominators(u,g):
    assert g in (17,19) and 0<u<=K and b%u==0 and gcd(u,fixed)==1
    assert gcd(u,3**(m//g)-1)==1
    lo,hi = -(-a*u//H),a*u//L
    count = [0,0,0]
    physical = []
    for t in words:
        r = t*u%M
        ks = range(-(-(lo-r)//M),(hi-r)//M+1)
        assert len(ks)<=4
        if not ks:
            continue
        forbidden = {}
        raw = {}
        for p in (P,Q):
            mm = p*p
            iu = pow(u,-1,mm)
            i26 = pow(26,-1,mm)
            def Umod(v,p2=mm,iu=iu,i26=i26):
                z = v*iu%p2
                return (169*a*a*pow(z,-2,p2)+b*b*z*z+R)*i26%p2
            raw[p] = Umod
            base = Umod(r)**2%mm
            slope = exact((Umod(r+M)**2-base)%mm,p)
            rowid = F.index(p)+1
            forbidden[p] = {
                exact((pow(3,t,mm)-base)%mm,p)*pow(slope,-1,p)%p
                for i,t in enumerate(E,1) if (i&rowid).bit_count()%2
            }
            assert len(forbidden[p])==4
        for k in ks:
            v = r+k*M
            count[0]+=1
            good = True
            for p in (P,Q):
                passes = k%p not in forbidden[p]
                assert passes==row(raw[p](v),F.index(p)+1,p)
                good &= passes
            if good:
                count[1]+=1
                if gcd(v,u)==1 and a%v==0:
                    count[2]+=1
                    U,ok,bad = read(exact(a*u,v))
                    if not bad:
                        physical.append((v,U,ok))
    return count,physical

controls = (
 (17591952183003149931266752443874032075057400430379993903025475229606436654461640285512252457,
  2029761836802313,998199323,24421,(P,),(328989257413,15877760961959),
  (1,1837593),[98,98,0],
  "6f1f40c6e9ea96b084ca2527c653d63fed597be70b47398675548e1044aa3bd3"),
 (845435010245733771493024261866979298219504289305545700998396615559588647727489686779800543,
  159823905295313,4009021531,17329,(Q,),(506990119068,17319933360410),
  (549184,1),[4,4,0],
  "f1cc419db6a8a84b196dbc2168595bbd455a7c60baaaf84607035545fbdb00f3"),
)

for u,v,tag,tr,rows,reads,base,counts,digest in controls:
    assert u<K and b%u==0 and a%v==0 and gcd(u,v)==1
    assert u%q==0 and gcd(u*v,fixed)==1
    assert gcd(u,3**(m//19)-1)==1
    aa,bb = exact(a*u,v),exact(b*v,u)
    assert aa*bb==A and d*e==S and L<=aa<=H and bb%13==8*e%13
    x = exact(3*bb+2*e-13*(3*aa+2*d),26)
    y = exact(-2*bb+3*e-13*(-2*aa+3*d),26)
    U,ok,bad = read(aa)
    assert U==B+2*(x*x+y*y) and B<U<=V
    t,s = 2*x+3*aa+2*d,2*y-2*aa+3*d
    assert (3*t-2*s,2*t+3*s)==(bb,e)
    norms = (x*x+y*y,(x+3*aa)**2+(y-2*aa)**2,
             (x+2*d)**2+(y+3*d)**2,
             (x+3*aa+2*d)**2+(y-2*aa+3*d)**2)
    assert tuple(2*n for n in norms)==(U-B,U-C,U+C,U+B)
    assert (U%64,U%3,U%2**32,U%13**4,ok,bad)==(27,2,tag,tr,rows,())
    assert all((U*U-pow(3,k,p))%p for p in I for k in E)
    assert (U%P**2,U%Q**2)==reads and (U*U%P,U*U%Q)==base
    assert sha(U)==digest
    assert joint_denominators(u,19)==(counts,[])
    print(tag,rows,"joint denominator counts",counts)
