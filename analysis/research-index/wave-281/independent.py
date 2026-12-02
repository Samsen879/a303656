"""Exact independent controls for the determinant-6 two-endpoint chamber."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def norm(g, s, t, c, e):
    return g*g*(s*s+t*t)+c*c+e*e


def bottom(s, t, n, p):
    if gcd(s,p)==1:
        return [(c,(n+t*c)*pow(s,-1,p)%p) for c in range(p)]
    return [(-n*pow(t,-1,p)%p,e) for e in range(p)]


for p in (5, 13, 17, 29, 37):
    i = next(i for i in range(p) if (i*i+1)%p==0)
    for g in (1,3):
        n=6//g
        total=0
        for s in range(p):
            deficits=[]
            for t in range(p):
                if s==t==0:
                    if not s:
                        deficits.append(4)
                    continue
                actual={(c,e) for c,e in bottom(s,t,n,p)
                        if (norm(g,s,t,c,e)**2-144)%p==0}
                chart=set()
                for eps,eta in product((-1,1),repeat=2):
                    if s:
                        den=(s+eps*i*t)%p
                        if not den:
                            continue
                        c=(eta*i*g*s-eps*i*n*pow(den,-1,p))%p
                        e=(n+t*c)*pow(s,-1,p)%p
                    else:
                        c=-n*pow(t,-1,p)%p
                        e=(eta*i*g*t+eps*i*c)%p
                    chart.add((c,e))
                assert chart==actual
                total+=len(actual)
                deficits.append(4-len(actual))
            assert sum(deficits)<=8
        assert total==(p-1)*(4*p-2)
print("split determinant graphs, poles/overlaps, and split zero-mode factors verified")

for g in (1,3):
    n=6//g
    m27=sum(norm(g,s,t,c,e)%27==4 for s,t in product(range(27),repeat=2)
            if s%3 or t%3 for c,e in bottom(s,t,n,27))
    assert m27==972
    for unit in (1,3):
        for h,k,sector in product(range(4),range(4),range(2)):
            # Even c,t reduce the fourth roots to real signs.
            char=sum((-1)**((h*unit*c-k*t+sector*(g*t+c))//2)
                     for c,t in product((0,2),repeat=2))
            assert char==(4 if h%2==k%2==sector else 0)
assert 72*sum(F(4*972,108**3*g) for g in (1,3))==F(8,27)
print("both Fourier parities and determinant-six zero-mode coefficient 8/27 verified")


def lift(s,t,n,d,bottom0):
    q=108*d
    q1=prod(k for p,k in ((3,27),(5,5),(13,13),(17,17))
            if s%p==0 and q%k==0)
    q2=q//q1
    M=s*q1
    assert gcd(M,q2)==gcd(t,M)==1
    c_base=-n*pow(t,-1,s)%s
    assert (n+t*c_base)%s==0
    # q1 adjacent bottom-right residues give disjoint high-depth lifts.
    rM=[(s*e-n)*pow(t,-1,M)%M for e in range(q1)]
    assert len(set(rM))==q1
    assert all((c-c_base)%s==0 for c in rM)
    for j in bottom0:
        c=c_base+s*j
        e=(n+t*c)//s
        assert c%M==rM[e%q1]
        for h in (1,3,5,9,13,65,135,-109,12285):
            phase=F(h*c,q*s)
            rhs=(F(h*(c%q2)*pow(M,-1,q2),q2)
                 +F(h*(e%q1)*pow(t,-1,q1)*pow(q2,-1,q1),q1)
                 +F(-h*n*pow(q2,-1,M)*pow(t,-1,M),M))
            assert (phase-rhs).denominator==1
    return q1,M


assert lift(11,4,6,5,range(30))[0]==1
assert lift(9*25*13,2,6,5*13*17,range(160))[0]==27*5*13
assert lift(27*5*169,4,2,5*13,range(160))[0]==27*5*13
assert lift(25*13,8,2,5*13,range(160))[0]==5*13
assert gcd(6,5)==1 and gcd(10,5)!=1
for d in (1,5,65,1105,3145):
    for u,f in product([p for p in range(1,d+1) if d%p==0],repeat=2):
        u1=gcd(u,f)
        for r in (*range(-60,0),*range(1,61),u//u1,2*(u//u1)):
            if gcd(r,f)==1:
                h=(d//f)*r
                assert d//gcd(d,h)==f
                assert F(gcd(h,u*u),u)==F(gcd(r,u//u1),u1)
# Sharp resonance example. The shared overhead is not uniformly one.
assert F(gcd(65**2,65**2),65)==65
# At s=9*5^2*13, exact shared primes are present at different depths.
assert lift(9*25*13,2,6,65,[0,1,1754,1755])==(1755,5133375)
print("exact shared 3/5/13 CRT, lifted residues, and square-prime resonance verified")


def representations(m):
    result=[]
    for x in range(1,isqrt(m)+1,2):
        y=isqrt(m-x*x)
        if y%2==0 and x*x+y*y==m:
            result.extend((sx*x,sy*y) for sx,sy in product((1,-1),repeat=2))
    return tuple(dict.fromkeys(result))


for m,phase in ((9066116881,73),(33499106461,181)):
    assert m%216==phase and m*(m+24)%5==0
    chosen=[]
    for (u,v),(x,y) in product(representations(m),representations(m+24)):
        a,b,c,e=(x+u)//2,(y+v)//2,(v-y)//2,(x-u)//2
        if a%2==0:
            continue
        assert b%2==c%2==e%2==0 and a*e-b*c==6
        g=gcd(a,b)
        if a>0 and (a//g)%5==0:
            s,t=a//g,b//g
            assert norm(g,s,t,c,e)==m+12 and t%5
            assert 73+108*((g*t+c)//2%2)==phase
            chosen.append((g,s,t,c,e))
    assert chosen
    print("actual shared-5 witness",m,phase,min(chosen))


s,t,n,h,q=21601,4,6,38961,108
A=s*s+t*t
X=F(293*A,4)
Z=X-12+F(36,A)
c,e=(-17*s-3)//2,-34
assert s*e-t*c==n and s%q==1
m=norm(1,s,t,c,e)-12
assert m==34179236461 and m%216==181
assert (s-e)**2+(t+c)**2==m and (s+e)**2+(t-c)**2==m+24
assert X/3<Z<X and 0<(m-Z)**3<X*X
assert F(h,q)**7>X
def radius2(Y):
    return (Y+12-A)/A-F(n*n,A*A)
F0=F(17,2)
assert radius2(Z)==F0**2 and (F0*h/q)%1==F(3,8)
window_H_bounds=[A*((F0+turn*q/h)**2-F0**2) for turn in (F(7,16),F(9,16))]
assert 0<window_H_bounds[0]**3 < X*X < window_H_bounds[1]**3
# Upper sine is between 13/16 and 15/16 of a turn, lower sine is positive.
cs=[c for c in range(0,q,2) if norm(1,s,t,c,((n+t*c)*pow(s,-1,27))%27)%27==4]
assert len(cs)==4 and {c%27 for c in cs}=={4,17}
assert all((h*c*pow(s,-1,q)*4 + q*((t+c)//2)*2)%(4*q)==0 for c in cs)
c_base=-n*pow(t,-1,s)%s
xi=F(n*t,s*A)
angle=(F(h,q)*(F(c_base,s)-c_base+xi))%1
assert c_base==(s-3)//2 and F(1,12)<angle<F(1,6)
print("negative real paired native mode at phase 181 verified, above the f=1 chamber")

