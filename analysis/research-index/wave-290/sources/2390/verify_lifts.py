from fractions import Fraction as F
from itertools import product
from math import gcd, prod

k0 = 730750818665451459101842416358141509827966272201
k1 = 730750818665451459101842416358141509827966287341
f, r = 317*337, 108*317*337
rows = [
    (73,5,k0,7307508725926229107918649085617748594880024218843,0,32),
    (181,5,k0,7307508891513574449423190216944416601108952238913,0,32),
    (73,17,k1,24845527834625349609462642156176811356058370397667,2,48),
    (181,17,k1,24845527834625349609462642156176861222292451772601,3,48),
]

def vp(n,p):
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e

for index,(alpha,h,k,u,e0,count) in enumerate(rows+[rows[0],rows[1]]):
    j,rem = divmod(u*k**4-3,h)
    a,c,b = u+j,2*h+2*k**4,2*k**4
    if index>=4:
        a,j,b,c = j,a,-c,-b
    g = gcd(a,j)
    s,t,n = a//g,j//g,6//g
    M = a*a+j*j
    m = M+c*c+b*b-12
    assert not rem and a*b-j*c==6 and gcd(s,t)==1
    if index<4:
        assert vp(s,3)==vp(s,317)==e0 and s%337
    else:
        assert vp(s,2)>0
    assert m%216==alpha and m*(m+24)%f==0
    assert (a-b)**2+(j+c)**2==m and (a+b)**2+(j-c)**2==m+24

    blocks,rest = [],s
    for p,m0 in ((2,2),(3,3),(317,1),(337,1)):
        e = vp(s,p)
        N = p**(e+m0)
        rest //= p**e
        choices = []
        for x in range(p**m0):
            if e:
                C,B = (s*x-n)*pow(t,-1,N)%N,x
            else:
                C,B = x,(n+t*x)*pow(s,-1,N)%N
            y = M+C*C+B*B-12
            ok = (C%2==B%2==0 and y%8==alpha%8) if p==2 else (
                y%27==alpha%27 if p==3 else y*(y+24)%p==0)
            if ok:
                choices.append(C)
        blocks.append((N,choices))
    if rest>1:
        blocks.append((rest,[-n*pow(t,-1,rest)%rest]))

    P = s*r
    assert prod(N for N,_ in blocks)==P
    lifts = set()
    for xs in product(*(ys for _,ys in blocks)):
        phase = sum(F(x*pow(P//N,-1,N),N)
                    for x,(N,_) in zip(xs,blocks))
        C = int(P*(phase%1))
        B,rem = divmod(n+t*C,s)
        y = M+C*C+B*B-12
        assert not rem and C%2==B%2==0
        assert y%216==alpha and y*(y+24)%f==0
        assert (F(C,P)-phase).denominator==1
        lifts.add(C)
    assert c%P in lifts and len(lifts)==count
    assert len(lifts)==prod(len(ys) for _,ys in blocks)
    print(alpha,vp(s,2),vp(s,3),vp(s,317),count)
