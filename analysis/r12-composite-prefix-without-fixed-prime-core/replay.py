from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X,J,B,Z,H = 2**29,432,220,2**18,29
ps = (11,19,23,31,59,83)
m,D = prod(ps),J//4
assert X<m<=2*X and max(ps)**2<X and (H-1)**6<X<=H**6

def count(a,d,l,r):
    return (r-a)//d-(l-a)//d

def crt(a,d,b,e):
    return a+d*((b-a)*pow(d,-1,e)%e)

def two(u):
    return any(isqrt(u-a*a)**2==u-a*a for a in range(isqrt(u//2)+1))

def divs(P):
    return [prod(p for p,b in zip(P,row) if b)
            for row in product((0,1),repeat=len(P))]

def placements(P):
    ds=divs(P)
    return [(u,v) for u in ds for v in ds if lcm(u,v)==prod(P)]

def sumq(xs):
    a=list(xs)
    while len(a)>1:
        a=[a[i]+a[i+1] for i in range(0,len(a)-1,2)]+(
           a[-1:] if len(a)%2 else [])
    return a[0] if a else F(0)

isp=bytearray(b"\1")*(Z+1)
isp[:2]=b"\0\0"
for p in range(2,isqrt(Z)+1):
    if isp[p]:
        isp[p*p:Z+1:p]=b"\0"* ((Z-p*p)//p+1)
assert all(isp[p] and p%4==3 for p in ps)

N=count(B,J,X,2*X)
for A,E,s,t,Q,n in [
    (3,5,3+5,3**5+5**5,649,616171756),
    (7,13,7+1,7**5+1,1121,846259708),
]:
    h=(t-s)//4
    assert (B-s)%16==(B-t)%16==4 and t<X and gcd(m,J*h)==1
    M=m//Q
    ap=[p for p in ps if M%p==0]
    x=1
    for p in ap:
        x*=p
        if x>=H:
            break
    y=M//x
    xs=tuple(p for p in ap if x%p==0)
    ys=tuple(p for p in ap if y%p==0)
    qs=tuple(p for p in ps if Q%p==0)
    assert len(xs)==len(ys)==len(qs)==2
    assert x//max(xs)<H and max(xs)<min(ys) and M>=Q>=H and y>=H

    v0=((B-s)//4)*pow(M,-1,D)%D
    k=(h*pow(M,-1,Q)-v0)*pow(D,-1,Q)%Q
    root=s+4*M*(v0+D*k)
    raw=crt(crt(B,J,s,M),J*M,t,Q)
    rev=crt(crt(B,J,t,M),J*M,s,Q)
    assert X<n<=2*X and (n-root)%(J*m)==(n-raw)%(J*m)==0
    assert count(raw,J*m,X,2*X)==count(root,J*m,n-1,n)==1
    assert count(root,J*m,n,2*X)==0
    f=[count(s+4*M*(v0+D*j),J*m,X,2*X) for j in range(Q)]
    assert f[k]==1
    stats=[]
    for d in qs:
        j=Q//d
        assert j*k%Q==j*((h*pow(M,-1,d)-v0)*pow(D,-1,d)%d)
        gap=max(abs(F(d*sum(f[b::d])-sum(f),Q)) for b in range(d))
        assert gap<=F(d,Q)
        stats.append((d,str(gap)))

    good=[p for p in range(7,Z+1,4) if isp[p] and gcd(p,J*h)==1]
    def visit(i,b,v):
        yield b,v
        for j in range(i,len(good)):
            p=good[j]
            if p*b>Z:
                break
            yield from visit(j+1,p*b,v*F(2,p-2))
    g=list(visit(0,1,F(1)))
    V=sumq(w for _,w in g)
    ds=divs(ps)
    lam={d:prod(F(-p,p-2) for p in ps if d%p==0)
          *sumq(w for b,w in g if b<=Z//d and gcd(b,d)==1)/V for d in ds}
    direct={(d,e) for d in ds for e in ds if lcm(d,e)==m and max(d,e)<=Z}
    grouped={(a*b*c,d*e*f) for (a,d),(b,e),(c,f) in
             product(placements(xs),placements(ys),placements(qs))
             if max(a*b*c,d*e*f)<=Z}
    assert direct==grouped
    W=sum(lam[d]*lam[e] for d,e in direct)
    yes=next(z for z in range(B+J*((X-B)//J+1),2*X+1,J)
             if two(z-s) and two(z-t))
    print(A,E,x,y,Q,n,yes,count(rev,J*m,X,2*X),
          sum(f),stats,(two(n-s),two(n-t)))
    print(len(direct),sum(lam[d]*lam[e]<0 for d,e in direct),
          W*10**9//1,(W*(1-F(N,m)))*10**9//1)

