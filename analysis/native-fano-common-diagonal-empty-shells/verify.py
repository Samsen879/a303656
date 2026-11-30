from math import isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
T = 2*prod(p*p for p in P)
k = 8732953510580026147810689787569370037240378698023
for p in range(3,101400,4):
    if any(p%d==0 for d in range(3,isqrt(p)+1,2)):
        continue
    a = [pow(3,c//2,p) for c in C]
    roots = {x for v in a for x in (v,-v%p)}
    s = next(s for s in range(15) if (a[3]+2*s*s)%p not in roots)
    k += T*((s-k)*pow(T,-1,p)%p)
    T *= p
assert (T.bit_length(),k.bit_length(),k>>(73200-64),k%2**64) == (
    73201,73200,11018518487015651349,17396238690116892453)

b = 3**46189
H = 25+b**4
K = isqrt((isqrt(2*b**4+25)-b*b)//2)
assert 0<k<T and (K-k)//T==88
lo,hi = 3**12540,3**45220
assert all(pow(3,c,16)==1 and lo<=3**c<=hi
           for j,c in enumerate(C,1) if j!=4)

stats = []
for t in range(89):
    z = k+t*T
    U = b*b+2*z*z
    Q = U*U
    assert H<25+Q<=2*H and U%16==11 and U%3==2
    L = 4*(isqrt(2*Q)//4)
    G = 2*Q-L*L
    r = isqrt(G-2*lo)
    assert r*r<G-2*hi
    S = L-4
    W = 2*(Q-hi)-S*S
    assert 10*W>113*U and U>230400
    stats.append((10000*W//U,t))
assert min(stats)==(113154,73)

for t in (0,88):
    z = k+t*T
    U = b*b+2*z*z
    assert U*U-b**4==(2*z*b)**2+(2*z*z)**2
    for i,p in enumerate(P,1):
        for j,c in enumerate(C,1):
            r=(U*U-pow(3,c,p*p))%(p*p)
            assert r and (r%p==0)==bool((i&j).bit_count()%2)

u,a,x,y = 9611,9,6798,6794
assert u%16==11 and u%3==2 and x*x+y*y==u*u-a*a
assert x+y==4*(isqrt(2*u*u)//4)
print("PASS: 89 common diagonal shells", min(stats))
