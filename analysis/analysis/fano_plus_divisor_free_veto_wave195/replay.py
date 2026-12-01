from functools import cache
from math import gcd, isqrt, prod
import subprocess
import sys

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)

def ds(n):
    return sorted({x for d in range(1,isqrt(n)+1) if n%d==0
                   for x in (d,n//d)})

@cache
def phi(g,n):
    w = 3**(g*n)-1
    for d in ds(n)[:-1]:
        w,r = divmod(w,phi(g,d))
        assert not r
    return w

def block(g,indices):
    return prod(z//(z&-z) for d in indices for z in [phi(g,d)])

a0 = 2*block(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*3**951*block(1,(432,816,912,2448,5168,139536))
assert A%a0==S%d0==0 and S%13 and A%13==0 and A%169
s,t = A//a0,S//d0
x,y = 3*s+2*t-13*(3*a0+2*d0),-2*s+3*t-13*(-2*a0+3*d0)
assert x%26==y%26==0
x,y = x//26,y//26
U = B+2*(x*x+y*y)
assert 26*U==169*(a0*a0+d0*d0)+s*s+t*t
assert B<U<=V and U%3==2 and U%64==27 and U%2**32==174009051

def row(u,j,p):
    return all(r!=0 and (r%p==0)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1)
               for r in [(u*u-pow(3,e,p*p))%(p*p)])

for j,p in enumerate(F,1):
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))
assert tuple(p for j,p in enumerate(F,1) if row(U,j,p))==F[:5]
assert all((U*U-pow(3,e,p))%p for e in E for p in I)
for j,v,w in ((4,(x,y),(x+3*a0+2*d0,y-2*a0+3*d0)),
              (2,(x+3*a0,y-2*a0),(x+2*d0,y+3*d0))):
    r,h = v
    z,k = w
    assert 4*((r*z-h*k)**2+(r*k+h*z)**2)==U*U-3**E[j-1]

def chi(x,p):
    z = pow(x%p,(p-1)//2,p)
    return -1 if z==p-1 else z

def allow(ell,p):
    return sum(1<<i for i,e in enumerate((1,-1))
               if all(chi(26*e-ell+h*26*S,p)>=0 for h in (1,-1)))

def ell(a,m):
    return (169*pow(a,2,m)+pow(A//a,2,m))%m

lo,hi = -(-A//isqrt(26*V)),isqrt(2*V//13)
assert lo<=a0<3*a0<=hi<9*a0
assert [ell(a0,p) for p in F[5:]]==[646370,1008922]
assert [allow(ell(a0,p),p) for p in F[5:]]==[0,0]
assert [allow(ell(3*a0,p),p) for p in F]==[0,0,2,0,0,0,2]

p = F[6]
Q = p*p
d = 2465790
u = ((ell(3*a0,Q)+169*d*d+pow(S*pow(d,-1,Q)%Q,2,Q))
     *pow(26,-1,Q))%Q
assert u==4375037092919 and row(u,7,p) and S%d
assert chi(52,F[5])==-1 and chi(52,p)==1 and chi(104,p)==-1
for sig,dcrit,bad in [
    (-1,4810714,[3120805,4072594,4641806,4918688]),
    (1,3817753,[382844,659726,1228938,2180727]),
]:
    g = (52*sig)%p
    found = set()
    for i,e in enumerate(E,1):
        if (i&7).bit_count()%2:
            w = pow(3,e//2,Q)
            if w%p!=sig%p:
                w = (-w)%Q
            assert w%p==sig%p
            r = (26*w-26*sig*S)%Q
            assert r%p==g
            found.add((r-g)//p)
    assert sorted(found)==bad and 13*dcrit*dcrit%p==sig*S%p
    for k in (0,1,100):
        d = dcrit+k*p
        term = (169*d*d+pow(S*pow(d,-1,Q)%Q,2,Q))%Q
        assert term==26*sig*S%Q
        for j in [0,*bad]:
            w = (g+j*p+term)*pow(26,-1,Q)%Q
            assert row(w,7,p)==(j not in bad)

def refine(words):
    words = set(words)-{1}
    while True:
        v = sorted(words)
        hit = next(((x,y,gcd(x,y)) for i,x in enumerate(v)
                    for y in v[:i] if gcd(x,y)>1),None)
        if hit is None:
            return v
        x,y,g = hit
        words.difference_update((x,y))
        words.update({g,x//g,y//g}-{1})

indices = ds(69768)
words = [phi(1,d) for d in indices]
for d in indices:
    if d%12==6:
        j = d//6
        words.extend(gcd(phi(1,d),3**j+1+e*3**((j+1)//2))
                     for e in (-1,1))
basis = refine(words+[a0,A//C//a0,2,13,73,*F[5:]])
assert len(basis)==76

def valuation(n,p):
    v = 0
    while n%p==0:
        n //= p
        v += 1
    return v

expected = {
    956353: [
        (400710115049292157987162858,400120599031932390775434551,
         400120599031932395295997803,400710115049326274844608628,0),
        (400710115049755329099592252,400120599031567001564149791,
         400120599031567003408302537,400710115049593884831159260,0),
    ],
    5301533: [
        (400601760724934153104011895,400228953355731938905314474,
         400228953355732442042072319,400601760726084684851805152,
         1208451767634626487807),
        (400601760725537052456658627,400228953355458719620192665,
         400228953355459508414797102,400601760726027938411555446,
         1208451766651256144211),
    ],
}

for p in F[5:]:
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert p%4==1 and S%p==p-1 and valuation(A,p)==1
    squares = bytearray(p)
    for x in range(1,(p+1)//2):
        squares[x*x%p] = 1
    bins = [0]*4
    for x in range(1,p):
        if squares[x]:
            pp,nn = (52-x)%p,(-52-x)%p
            bins[int(pp==0 or squares[pp])+2*int(nn==0 or squares[nn])] += 1
    assert bins==({956353:[119632,119456,119456,119632],
                   5301533:[663000,662383,662383,663000]}[p])
    primes = [d for d in ds(p-1) if d>1 and
              all(d%j for j in range(2,isqrt(d)+1))]
    g = next(x for x in range(2,p)
             if all(pow(x,(p-1)//d,p)!=1 for d in primes))**2%p
    h0,b0 = 169*13**2%p,pow(A//(13*p),2,p)
    h=b=-1
    y=1
    for j in range((p-1)//2):
        if y==h0:
            h=j
        if y==b0:
            b=j
        y=y*g%p
    assert h>=0 and b>=0
    pp = [(d,valuation(A,d)) for d in basis if d not in (13,p)]
    assert C*13*p*prod(d**v for d,v in pp)==A
    data = [f"{p} {g} {h} {b} {len(pp)}"]+[f"{d%p} {v}" for d,v in pp]
    proc = subprocess.run([sys.argv[1]],input="\n".join(data)+"\n",
                          text=True,capture_output=True,check=True)
    out = [tuple(map(int,v.split())) for v in proc.stdout.splitlines()]
    assert out==expected[p]
    total = 22611*prod(v+1 for d,v in pp)
    assert total==1601661428162483218903203840
    assert all(sum(v[:4])==total for v in out)
    print(p,bins,out)

counts = [0]*4
for k in range(22611):
    off = [allow(169*pow(a0,2,p)*pow(9,k,p)%p,p)==0 for p in F[5:]]
    counts[int(off[0])+2*int(off[1])] += 1
assert counts==[9100,2800,8190,2521]
print("coupled 3-power profile",counts)