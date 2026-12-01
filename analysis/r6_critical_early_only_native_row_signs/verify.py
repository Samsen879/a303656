from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

k = 730750818665451459101842416358141509827966272201
rows = [
    (73,   1, 7307508186654514591018424163581415098279662728603),
    (73,  -1, 7307508725926229107918649085617748594880024218843),
    (181,  1, 7307508186654514591018424163581415098279662723473),
    (181, -1, 7307508891513574449423190216944416601108952238913),
]
v = 62432
ps = [p for p in range(5,v+1,4)
      if all(p%d for d in range(2,isqrt(p)+1))]

def uv(vals,r):
    E,D = [1]+[0]*r,1
    for x in vals:
        n,d = x.numerator,x.denominator
        E = [d*E[0]]+[d*E[i]+n*E[i-1] for i in range(1,r+1)]
        D *= d
    return F(sum((-1)**i*E[i] for i in range(r)),D),F(E[r],D)

def brun(vals):
    return prod(u for u,z in vals)*(1-sum(z/u for u,z in vals))

def overcube(n):
    lo,hi = 0,1<<((n.bit_length()+2)//3)
    while hi-lo>1:
        r = (hi+lo)//2
        if r**3>n:
            hi = r
        else:
            lo = r
    return hi

for phase,sign,u in rows:
    j,rem = divmod(u*k**4-3,5)
    a,c,b = u+j,10+2*k**4,2*k**4
    M = a*a+j*j
    m = M+c*c+b*b-12
    g = gcd(a,j)
    s,t,n = a//g,j//g,6//g
    assert rem==0 and a*b-j*c==6 and m%216==phase
    assert gcd(s,108*317)==1
    assert (a-b)**2+(j+c)**2==m and (a+b)**2+(j-c)**2==m+24
    assert v**100<=m<(v+1)**100 and min(a*a,j*j)*4>M
    H = overcube(m*m)
    R = F(c*c+b*b)-F(36,M)
    assert R>H and m**4<(R-H)**5 and R**5<32*m**4
    for Z in (m-H,m):
        assert (Z<m<=Z+H)==(Z==m-H)

    data = {}
    for p in ps:
        x,i = p,0
        while x*x<=v:
            x *= x
            i += 1
        y = F(p+1,2*p-1)
        chi = 2 if M%p==0 else int((M*M-36)%p==0)
        data.setdefault(i,[]).append(
            (p,y*(4-chi)/p,y*int(m*(m+24)%p==0),y,chi))
    means = {i:uv((t0 for p,t0,z,y,d in b0),13+2*i)
             for i,b0 in data.items()}
    for J in ((1,2) if sign<0 else (1,)):
        actual = {i:means[i] if i>=J else
                  uv((z for p,t0,z,y,d in b0),13+2*i)
                  for i,b0 in data.items()}
        assert (brun(actual.values())-brun(means.values()))*sign>0
        late = [r for i in data if i>=J for r in data[i]]
        terms = {1:F(1)}
        for p,t0,z,y,d in late:
            if d:
                terms.update({q*p:b0*y*d/(p-4*y)
                              for q,b0 in terms.copy().items()})
        assert sum(terms.values())*prod(1-4*y/p for p,t0,z,y,d in late) \
            == prod(1-t0 for p,t0,z,y,d in late)
        for Q in (1,5,13,65):
            tail = sum(b0 for q,b0 in terms.items() if q>Q)
            assert 0<=tail<=sum(q*b0 for q,b0 in terms.items())/Q
        print(phase,J,sign,sum(z>0 for p,t0,z,y,d in data[0]))

    p = 317
    i = next(i for i in range(p) if (i*i+1)%p==0)
    for T in range(p):
        roots = {D for D in range(p) if
                 ((g*g*(s*s+T*T)+D*D+((n+T*D)*pow(s,-1,p))**2)**2
                  -144)%p==0}
        graph = {(eta*i*g*s-eps*i*n*pow((s+eps*i*T)%p,-1,p))%p
                 for eps,eta in product((-1,1),repeat=2)
                 if (s+eps*i*T)%p}
        assert roots==graph
    r = 108*p
    assert (F(c,s*r)+F(n*pow(t,-1,s)*pow(r,-1,s),s)
            -F((c%r)*pow(s,-1,r),r)).denominator==1

assert F(3,20)-F(23,200)-F(3,200)-F(3,2*87)==F(2,725)
