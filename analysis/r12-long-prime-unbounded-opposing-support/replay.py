from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X,J,B,Z = 2**25,432,220,14000
p,rs = 13151,(11,19,23)
R = prod(rs)
m,D = p*R,J//4
assert X<m<=2*X and Z//2<p<=Z and R<=Z and p*p>2*X

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def count(a,d,l,r):
    return (r-a)//d-(l-a)//d

def crt(a,d,b,e):
    return a+d*((b-a)*pow(d,-1,e)%e)

def two(u):
    return any(isqrt(u-a*a)**2==u-a*a for a in range(isqrt(u//2)+1))

N = count(B,J,X,2*X)
for A,E,s,t,a,n in [
    (3,5,3+5,3**3+5**3,11,37611868),
    (7,13,7+1,7**5+1,19,48974332),
]:
    Q,h = R//a,(t-s)//4
    assert t<X and (B-s)%16==(B-t)%16==4
    assert all(prime(z) and z%4==3 for z in (p,)+rs) and gcd(m,J*h)==1
    v0 = ((B-s)//4)*pow(p*a,-1,D)%D
    k = (h*pow(p*a,-1,Q)-v0)*pow(D,-1,Q)%Q
    root = s+4*p*a*(v0+D*k)
    raw = crt(crt(B,J,s,p*a),J*p*a,t,Q)
    assert X<n<=2*X and (n-root)%(J*m)==(n-raw)%(J*m)==0
    assert count(root,J*m,X,2*X)==count(raw,J*m,n-1,n)==1
    assert count(raw,J*m,n,2*X)==0
    assert (n-s)%p==0 and (n-s)%(p*p)!=0 and not two(n-s)

    yes = next(z for z in range(B+J*((X-B)//J+1),2*X+1,J)
               if two(z-s) and two(z-t))
    off = 4+J*((X-4)//J+1)
    assert not two(off-s) and not two(off-t)

    f = [(2*X-s-4*p*a*(v0+D*j))//(J*m)
         -(X-s-4*p*a*(v0+D*j))//(J*m) for j in range(Q)]
    assert f[k]==1
    mass = sum(f)
    stats = []
    for d in rs:
        if Q%d:
            continue
        j = Q//d
        assert j*k%Q==j*((h*pow(p*a,-1,d)-v0)*pow(D,-1,d)%d)
        gaps = [F(d*sum(f[b::d])-mass,Q) for b in range(d)]
        assert max(map(abs,gaps))<=F(d,Q)
        stats.append((d,str(max(map(abs,gaps)))))

    good = [z for z in range(7,Z+1,4) if prime(z) and gcd(z,J*h)==1]
    def enum(i,d,w):
        yield d,w
        for j in range(i,len(good)):
            z = good[j]
            if z*d>Z:
                break
            yield from enum(j+1,z*d,w*F(2,z-2))
    g = list(enum(0,1,F(1)))
    V = sum(w for _,w in g)
    ps = (p,)+rs
    ds = [prod(z for z,b in zip(ps,row) if b)
          for row in product((0,1),repeat=4)]
    lam = {d:prod(F(-z,z-2) for z in ps if d%z==0)*sum(
           w for u,w in g if u<=Z//d and gcd(u,d)==1)/V
           for d in ds if d<=Z}
    pairs = [(d,e) for d in lam for e in lam if lcm(d,e)==m]
    assert sorted(pairs)==[(R,p),(p,R)]
    W = sum(lam[d]*lam[e] for d,e in pairs)
    assert W>0
    print(A,E,s,t,a,Q,n,yes,"arc",mass,"proper",stats)
    print("weight/mixed/pure",
          *(w*10**9//1 for w in (W,W*(1-F(N,m)),-W*F(N,m))))

