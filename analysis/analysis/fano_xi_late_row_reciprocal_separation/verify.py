from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt, prod

known = (353, 1093, 3557, 2956614893)
F = (73, 1181, 29, 5501, 53, 956353, 5301533)
I = (7, 11, 19, 23, 31, 101399)
labels = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
rows = ((23,35,38,50), (198,491,690,983), (2,14,15,27),
        (156,2286,3215,5345), (18,26,27,35),
        (56834,97603,858750,899519),
        (1469838,1904494,3397039,3831695))

b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
h,R = 185**2,(B//153)**2+(A//104)**2
N1 = (185*(T*T+1)+306*T)//(26**2*17)
N2 = (185*(T*T+1)-306*T)//(8**2*17)
P = prod(known)
C1,C2 = N1//known[3],N2//prod(known[:3])
C = C1*C2
assert C*P==N1*N2 and R==3**45216*C*P and gcd(C1,C2)==1
assert all(N1*N2%p==0 and N1*N2%(p*p) for p in known)
us = sorted(prod(p for p,e in zip(known,bits) if e)
            for bits in product((0,1),repeat=4))

def Um(d,m):
    return (h*d+R*pow(d,-1,m))*pow(2,-1,m)%m

def row(d,j,m):
    p=F[j-1]
    u=Um(d,m)
    return all((z%p==0)==bool((i&j).bit_count()%2) and (m==p or z)
               for i,e in enumerate(labels,1)
               for z in [(u*u-pow(3,e,m))%m])

def bit(n,p):
    if p==2:
        assert n%2
        return int(n%8 in (3,5))
    assert n%p
    return int(pow(n,(p-1)//2,p)==p-1)

for j,(p,ds) in enumerate(zip(F,rows),1):
    assert gcd(2*h*R*C*P,p)==1
    assert all(p%i for i in range(2,isqrt(p)+1))
    # A mandatory hit gives a degree-four equation in d.
    # Four distinct valid roots exhaust the equation.
    assert len(set(ds))==4 and all(row(d,j,p) for d in ds)

for p,ds in zip(F[-2:],rows[-2:]):
    ratios={x*pow(y,-1,p)%p for x in ds for y in ds}
    products={x*y%p for x in ds for y in ds}
    assert len(ratios)==len(products)==6
    assert not any(v*pow(u,-1,p)%p in ratios
                   for u,v in combinations(us,2))
    assert not any(u*v*C%p in products
                   for u,v in combinations_with_replacement(us,2))

def joint(n):
    sets=((73,29),(3,5301533),(3,29,5501),(3,53,956353))
    return tuple(sum(bit(n,p) for p in s)%2 for s in sets)

assert all(joint(u)==(0,0,0,0) for u in us)
assert joint(C1)==joint(C2)==(1,0,0,1)
assert joint(C)==(0,0,0,0)
expected=(0,0,1,0,1,0,0)
for p,ds,s in zip(F,rows,expected):
    if p!=1181:
        assert all(bit(d,p)==s for d in ds)
# The 3-head fixes bit(D,3)=0, so joint(D)=(1,0,1,1).

assert [d for d in range(1,128,4)
        if (h*d+R*pow(d,-1,128))%128==54]==[5,17,37,49,69,81,101,113]
assert tuple(tuple(bit(p,q) for p in known)
             for q in (2,3,73,956353))==(
             (0,1,1,1),(1,0,1,1),(0,0,1,0),(0,1,1,0))

def allocation(E,delta):
    e2,e3,e73,ep=(bit(E,q) for q in (2,3,73,956353))
    x3=1^e73
    x2=ep^x3
    x4=delta^e2^ep
    x1=1^e3^x3^x4
    return prod(p for p,x in zip(known,(x1,x2,x3,x4)) if x)

# Original-height formal cube. The final division by E still fails.
V=isqrt(2*b**4+25)
J=isqrt(V*V-h*R)
lo,hi=(V-J+h-1)//h,(V+J)//h
L=(C+hi-1)//hi
x=1<<((L.bit_length()+2)//3)
while True:
    y=(2*x+(L-1)//(x*x))//3
    if y>=x:
        break
    x=y
assert x**3<=L-1<(x+1)**3
a=114994634546402468287928558101007790393733057869377288906044949
M=138693046735692616127695819793516411284452489600600847729597536
x+=1
E=(x+(a-x)%M)**3
assert L<=E<=C//lo and C%E
assert joint(E)==(1,0,1,1)
D96=C*pow(E,-1,96)%96
assert D96 in (37,49)
delta=int(D96==37)
assert allocation(E,delta)==1
assert allocation(E,delta^1)==353*2956614893
assert all(row(C*pow(E,-1,p*p)%(p*p),j,p*p) for j,p in enumerate(F,1))
assert all((Um(C*pow(E,-1,p)%p,p)**2-pow(3,e,p))%p
           for p in I for e in labels)
assert (E.bit_length(),(C%E)%2**32)==(74688,1391272931)
print("late rows: no reallocation pair or reciprocal pair")
print("joint E: (1,0,1,1); joint C1=C2: (1,0,0,1)")
print("cube false control:",D96,allocation(E,delta),allocation(E,delta^1))
