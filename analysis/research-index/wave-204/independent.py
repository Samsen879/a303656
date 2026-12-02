"""Independent native coordinates, local support and cyclotomic carry controls."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations
from math import gcd, isqrt, prod
from pathlib import Path
import runpy
import sys

def digest(x):
    return sha256(x.to_bytes((x.bit_length()+8)//8,"big",signed=True)).hexdigest()

def valuation(n,p):
    assert n
    e=0
    while n%p==0:
        e,n=e+1,n//p
    return e,n

# Load the pinned stock alone. Decode and evaluate without the source's
# witness, row, logarithmic filter, or join functions.
dct={}
exec(Path("sources/1971/check.py").read_text().split("def decode")[0],dct)
F,I,E,B,A,S,V=(dct[k] for k in ("F","I","E","B","A","S","V"))

def decode(stock,address):
    blocks,fixed,_=stock
    weights=[22611]
    for _,e in blocks:
        weights.append(weights[-1]*(e+1))
    assert 0<=address<weights[-1]
    return fixed*3**(address%22611)*prod(
        q**(address//weights[i]%(e+1)) for i,(q,e) in enumerate(blocks))

a=decode(dct["left"],163183587)
s,rem=divmod(A,a)
assert not rem and a%2==s%2==0
for address,reciprocal,tag,wanted in (
    (4463031434,4427975541,2839633499,(29,956353)),
    (4606292282,4284714693,2841152091,(956353,)),
    (4498303778,4392703197,3613405787,(956353,))):
    d=decode(dct["right"],address)
    t=decode(dct["right"],reciprocal)
    assert d*t==S and d%2==t%2==1
    x,y=(s-a)//2,(t-d)//2
    u=B+2*(x*x+y*y)
    assert (u%2**32,u%64,u%3)==(tag,27,2)
    assert B<u and u*u<=2*B*B+25
    assert 2*u==a*a+s*s+d*d+t*t
    pairs=(((x,y),(x+a,y+d),E[3]),((x+a,y),(x,y+d),E[1]))
    norms=[]
    for (j,k),(m,n),exponent in pairs:
        norm_left,norm_right=j*j+k*k,m*m+n*n
        norm_coords=(2*(j*m-k*n),2*(j*n+k*m))
        assert sum(v*v for v in norm_coords)==4*norm_left*norm_right==u*u-3**exponent
        norms.extend(norm_coords)
    assert all(u*u%p!=pow(3,e,p) for p in I for e in E)
    rows=[]
    for j,p in enumerate(F,1):
        reads=tuple((u*u-pow(3,e,p*p))%(p*p) for e in E)
        if all((r%p==0)==(sum((i>>k&1)*(j>>k&1) for k in range(3))%2==1)
               and r for i,r in enumerate(reads,1)):
            rows.append(p)
    assert tuple(rows)==wanted
    intervals=[]
    for plus,other in ((d,t),(t,d)):
        L,Q=a*a+plus*plus,s*s+other*other
        radius=isqrt(V*V-L*Q)
        lo,hi=-((radius-V)//L),(V+radius)//L
        assert lo==1
        intervals.append(hi)
    print("upper direction norms",tag,intervals)
    assert intervals==[2,1]
    # At D=2 the opposite corner is even/odd. Its squared norm
    # is 1 mod 4, so 2 D U = D^2 L + Q cannot yield integral U.
    assert (s*s+t*t)%4==1
    print("native",tag,address,rows,"bits",u.bit_length(),"Uxy/norm SHA256",
          *(digest(w) for w in (u,x,y,*norms)))
    if tag==2839633499:
        u_best,d_best=u,d

z=364928503208219691622832898977249159654726909121297135254190353
d=3**4421*z
assert valuation(d_best,3)[0]==4421 and S%d
D=128*prod(I)*prod(p*p for p in F)
assert gcd(d,D)==1
total=(a*a+s*s+d*d+(S*pow(d,-1,D))**2)%D
u=total//2
assert total%2==0 and u%64==27 and (a*a+s*s)%3==1
for j,p in enumerate(F,1):
    different=[i for i,e in enumerate(E,1) if (u*u-pow(3,e,p))%p==0]
    assert different==[i for i in range(1,8) if (i&j).bit_count()%2]
    assert all((u*u-pow(3,e,p*p))%(p*p) for e in E)
assert all((u*u-pow(3,e,p))%p for p in I for e in E)
for p in (29,956353):
    assert (u-u_best)%(p*p)==0 and (pow(d_best,4,p)-S*S)%p
print("formal seven rows, failed exact divisibility")

# Reuse the pinned norm coefficients, not the catalogue gcd or veto.
sys.path.insert(0,str(Path("sources/1970").resolve()))
b=runpy.run_path("sources/1970/rank7_theta_binomial_joint.py")
R,M,w=b["R"],b["M"],b["w"]
c,JX=b["c"],b["JX"]

def at(f,k,m):
    return sum((v%m)*pow(k,i,m) for i,v in enumerate(f))%m

common={13:[1,12],17:[2],43:[37],173:[142],2447:[1042],
        8761:[3864],39929:[8895]}
for p,expected in common.items():
    assert [k for k in range(p) if at(R,k,p)==0 and (w-k)*at(M,k,p)%p==0]==expected
for p,k,x in ((43,37,3),(39929,8895,873)):
    y=(c.t-x)*at(c.G,x,p)*at(JX,x,p)%p
    assert pow(x,7,p)==k and y not in {v*v%p for v in range(p)}
# The residue-field square character equals the character of the norm.
# Compute that norm by an explicit multiplication determinant.
def norm_character(poly,f,p):
    degree=len(f)-1
    columns=[]
    for j in range(degree):
        row=[0]*j+list(poly)
        row.extend([0]*max(0,degree-len(row)))
        for k in range(len(row)-1,degree-1,-1):
            for r in range(degree):
                row[k-degree+r]=(row[k-degree+r]-row[k]*f[r])%p
        columns.append(row[:degree])
    norm=0
    for pi in permutations(range(degree)):
        sign=(-1)**sum(pi[i]>pi[j] for i in range(degree) for j in range(i+1,degree))
        norm=(norm+sign*prod(columns[i][pi[i]] for i in range(degree)))%p
    return pow(norm,(p-1)//2,p)

panels=[
    (13,12,([1,3,1],[1,5,1],[1,6,1]),(12,1,1)),
    (17,9,([1]*7,),(16,)),
    (173,136,([1]*7,),(1,)),
    (2447,723,([2446,335,336,1],[2446,2111,2112,1]),(1,2446)),
    (8761,3064,([8760,1083,1084,1],[8760,7677,7678,1]),(8760,8760)),
]
Hpoly=c.mul([c.t,-1],c.mul(c.G,JX))
for p,x,fs,expected in panels:
    g=lambda f: [(v*pow(x,len(f)-1-i,p))%p for i,v in enumerate(f)]
    assert tuple(norm_character(Hpoly,g(f),p) for f in fs)==expected

f13=panels[0][2]
Cpoly=c.mul([c.t,-1],JX)
assert [norm_character(Cpoly,f,13) for f in f13]==[12,1,12]
assert [u for u in range(13) if all(
    norm_character(c.mul(Cpoly,[12]+[0]*5+[u]),f,13)==1 for f in f13)]==[3,9]
assert at(JX,1,169)==78 and all((12+u)%13 for u in (3,9))
p=173
m=p*p
G_lifts=[136+p*i for i in range(p) if at(c.G,136+p*i,m)==0]
J_lifts=[136+p*i for i in range(p) if at(JX,136+p*i,m)==0]
assert len(G_lifts)==len(J_lifts)==1 and G_lifts!=J_lifts
_,vg=valuation(at(c.G,136,m),p)
_,vj=valuation(at(JX,136,m),p)
assert ((c.t-136)*vg*vj)%p in {i*i%p for i in range(1,p)}
P=(2,3,5,173)
assert [prod(t) for i in range(len(P)+1) for t in combinations(P,i)
        if tuple(pow(prod(t),(p-1)//2,p) for p in (11,29,37,7))==(10,1,1,6)]==[173]
assert {at(M,k,8) for k in range(8)}=={1}
for depth,required in ((0,(7,1)),(2,(3,1)),(4,(2,7)),(6,(2,3))):
    # For depth >=6 the entire disk is already fixed modulo 32.
    mod=256 if depth==0 else 32
    vals=[valuation(at(R,k,mod),2) for k in range(mod)
          if (k-w+5*2**depth)%gcd(mod,2**(depth+3))==0]
    assert vals and all(v==required[0] and (depth<4 or z%8==required[1])
                        for v,z in vals)
print("seven naive common-root scans, 173 square ordinate, dyadic strata")

def frozen():
    out={}
    for line in Path("sources/1968/check.py").read_text().splitlines():
        if line.startswith(("E = ","S = ")):
            key,value=line.split(" = ")
            out[key]=int(value)
    return out["E"],out["S"]

def block(x,r,p):
    a=(1+5*x*x+7*x**4+5*x**6+x**8)%p
    b=r*x*(1+2*x*x+2*x**4+x**6)%p
    return tuple(s for s in (-1,1) if (a+s*b)%p==0)

E0,S0=frozen()
assert (10*E0)%760==(10*S0)%760==E0%24==S0%24==0
addresses=[]
a,b,h=56,325,43192
A,B,C=17600*b*b+2*a*b,a*(2*b-a),356*a*b
for p,root,exclusion,sign in ((3041,4528630,2682,1),(4561,217737,1980,-1)):
    m=p*p
    r=root%p
    roots=[r+j*p for j in range(p) if ((r+j*p)**2-10)%m==0]
    assert roots==[root]
    u=(19+6*root)%m
    assert next(k for k in range(1,761) if pow(u,k,p)==1)==760
    assert -E0*pow(S0,-1,p)%p==exclusion and E0%p
    assert (pow(u,10*E0,m)-1)%p==0 and pow(u,10*E0,m)!=1
    q=pow(u,10*E0,m)
    delta=q-pow(q,-1,m)
    signed=sign*(h*h+(A-B)*delta*pow(4,-1,m))
    assert gcd(signed,p)==1 and (signed*signed-h*h*(A*q+C+B*pow(q,-1,m)))%m==0
    addresses.append([block(pow(u,k*(760//gcd(k,760))//40,p),root,p)
                      if (760//gcd(k,760))%40==0 else ()
                      for k in range(760)])
assert addresses[0]==addresses[1] and addresses[0][1]==(1,)

# Compute Ramanujan sums by subtracting smaller exact-order sets,
# rather than using the pinned Mobius formula.
N=240
ds=[d for d in range(1,121) if 120%d==0]
def ramanujan(k):
    reduced={}
    for d in ds:
        reduced[d]=(d if k%d==0 else 0)-sum(v for e,v in reduced.items() if d%e==0)
    return reduced[120]

J=[N*(i==0)-2*ramanujan(i) for i in range(N)]
for p,order in ((4481,40),(63361,120),(264961,240)):
    m=p*p
    r=next(j for j in range(1,p) if (j*j-10)%p==0)
    r=next(r+p*j for j in range(p) if ((r+p*j)**2-10)%m==0)
    for root in (r,-r):
        u=pow(19+6*root,E0//24,m)
        assert next(j for j in range(1,N+1) if pow(u,j,p)==1)==order
        D=pow(u,N,m)-1
        j=sum(v*pow(u,k,m) for k,v in enumerate(J))
        dj=sum(k*v*pow(u,k,m) for k,v in enumerate(J))
        desired=(-1 if order==120 else 1)*N*N
        assert (N*j-desired)%m and (N*j-D*dj-desired)%m==0

gamma=(39480499,2496966)
assert [valuation(gamma[1],p)[0] for p in (2,3,5)]==[1,1,0]
disc=24640**2+4*17600
assert isqrt(disc)**2!=disc
# n/120 - 16 log2(n) increases above 2^20;
# bound 240 < 2^8, 36000 < 2^16, and absorb the leading 1.
assert Fraction(2**20,120)>181+12*8+8*16+16*20
print("760 common addresses, six derivative controls, strict Laurent budget")
